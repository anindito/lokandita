<?php

declare(strict_types=1);

namespace Tests\Berkas;

use App\Libraries\Berkas\Penyimpanan;
use PHPUnit\Framework\TestCase;

/**
 * Penyimpanan berkas (SPEC-LOKAKELAS.md §11, KONTRAK.md §9 "File volume"), dengan berkas
 * sungguhan di /srv/berkas kontainer tes — direktori milik image itu sendiri: kontainer tes
 * tidak memasang volume produksi.
 */
final class PenyimpananTest extends TestCase
{
    private function sumber(string $isi): string
    {
        $f = tempnam(sys_get_temp_dir(), 'tes');
        file_put_contents($f, $isi);

        return $f;
    }

    public function testDirektoriBerkasAdaDanBukanVolumeProduksi(): void
    {
        $this->assertDirectoryExists(Penyimpanan::AKAR);
        $this->assertTrue(is_writable(Penyimpanan::AKAR));
        // Volume produksi akan tampil sebagai titik pasang tersendiri di /proc/mounts.
        $pasang = array_map(static fn (string $b): string => explode(' ', $b)[1] ?? '', file('/proc/mounts'));
        $this->assertNotContains(Penyimpanan::AKAR, $pasang, 'kontainer tes tidak boleh memasang volume berkas');
        $this->assertNotContains('/srv/media', $pasang);
    }

    public function testBerkasDisimpanDenganKunciAcakDanTercatatUkuranSertaSidiknya(): void
    {
        $isi   = random_bytes(70000);
        $gudang = new Penyimpanan();
        $a     = $gudang->simpan($this->sumber($isi));
        $b     = $gudang->simpan($this->sumber($isi));

        $this->assertMatchesRegularExpression('/^[0-9a-f]{32}$/', $a['kunci']);
        $this->assertNotSame($a['kunci'], $b['kunci'], 'isi yang sama tetap mendapat kunci yang berbeda');
        $this->assertSame(70000, $a['byte']);
        $this->assertSame(hash('sha256', $isi), $a['sha256']);

        $jalur = $gudang->jalur($a['kunci']);
        $this->assertSame(Penyimpanan::AKAR . '/' . substr($a['kunci'], 0, 2) . '/' . $a['kunci'], $jalur);
        $this->assertSame($isi, file_get_contents((string) $jalur));
        // Hanya-baca, tanpa hak jalan.
        $this->assertSame('0440', substr(sprintf('%o', fileperms((string) $jalur)), -4));
        // Tidak ada sisa berkas sementara.
        $this->assertSame([], glob(Penyimpanan::AKAR . '/.sementara/*'));
    }

    public function testKunciYangTidakSahTidakMenunjukBerkasApaPun(): void
    {
        $gudang = new Penyimpanan();
        foreach (['', '../../etc/passwd', '00/' . str_repeat('0', 32), str_repeat('g', 32), str_repeat('A', 32), str_repeat('0', 31), str_repeat('0', 33), str_repeat('0', 32) . '.php', "0000000000000000000000000000000\n"] as $kunci) {
            $this->assertNull($gudang->jalur($kunci), var_export($kunci, true));
        }
        $this->assertNull($gudang->jalur(str_repeat('f', 32)), 'kunci sah tanpa berkas');
    }

    public function testBerkasUjiDibuatSekaliDanTidakPernahDitimpa(): void
    {
        $gudang  = new Penyimpanan();
        $pertama = $gudang->pastikanBerkasUji();
        $kedua   = $gudang->pastikanBerkasUji();
        $this->assertSame(Penyimpanan::KUNCI_UJI, $pertama['kunci']);
        $this->assertFalse($kedua['baru'], 'pemanggilan kedua hanya memeriksa');
        $this->assertSame(hash('sha256', Penyimpanan::ISI_UJI), $kedua['sha256']);
        $this->assertSame(Penyimpanan::ISI_UJI, file_get_contents((string) $gudang->jalur(Penyimpanan::KUNCI_UJI)));
    }

    /**
     * Berkas ditulis sekali: kunci yang sudah dipakai tidak bisa ditulis lagi, dan isinya tetap.
     */
    public function testKunciYangSudahDipakaiTidakTertimpa(): void
    {
        $akar = sys_get_temp_dir() . '/gudang-' . bin2hex(random_bytes(4));
        mkdir($akar);
        $gudang = new Penyimpanan($akar);
        $gudang->pastikanBerkasUji();

        $taruh = new \ReflectionMethod($gudang, 'taruh');
        try {
            $taruh->invoke($gudang, $this->sumber('isi lain'), Penyimpanan::KUNCI_UJI);
            $this->fail('kunci yang sudah dipakai diterima');
        } catch (\RuntimeException $e) {
            $this->assertStringContainsString('sudah dipakai', $e->getMessage());
        }
        $this->assertSame(Penyimpanan::ISI_UJI, file_get_contents((string) $gudang->jalur(Penyimpanan::KUNCI_UJI)));
        $this->assertSame([], glob($akar . '/.sementara/*'));
    }

    public function testBerkasUjiYangIsinyaBerubahMenggagalkanPemeriksaan(): void
    {
        $akar = sys_get_temp_dir() . '/gudang-' . bin2hex(random_bytes(4));
        mkdir($akar);
        $gudang = new Penyimpanan($akar);
        $gudang->pastikanBerkasUji();
        $jalur = (string) $gudang->jalur(Penyimpanan::KUNCI_UJI);
        chmod($jalur, 0640);
        file_put_contents($jalur, 'rusak');

        $this->expectException(\RuntimeException::class);
        $gudang->pastikanBerkasUji();
    }

    public function testPerintahSparkMelaporkanBerkasUji(): void
    {
        exec('php ' . escapeshellarg(ROOTPATH . 'spark') . ' berkas:uji --no-header 2>&1', $keluaran, $kode);
        $this->assertSame(0, $kode, implode("\n", $keluaran));
        $this->assertMatchesRegularExpression(
            '/^berkas:uji (ADA|DIBUAT) kunci=0{32} byte=\d+ sha256=' . hash('sha256', Penyimpanan::ISI_UJI) . '$/m',
            implode("\n", $keluaran)
        );
    }
}
