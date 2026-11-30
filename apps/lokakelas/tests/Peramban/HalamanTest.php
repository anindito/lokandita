<?php

declare(strict_types=1);

namespace Tests\Peramban;

use Lokandita\Auth\Testing\Fixtures;
use Lokandita\Auth\Testing\Kepala;
use Lokandita\Auth\Testing\Peramban;
use Tests\Support\KelasCase;

/**
 * Halaman LokaKelas di peramban sungguhan (SPEC-LOKAKELAS.md §14): bahasa Arab (kanan-ke-kiri),
 * mode gelap, dan lebar ponsel.
 *
 * Yang DIUKUR hanya tata letak: arah halaman, tidak ada yang meluber ke samping, kepala halaman
 * tetap satu baris, tidak ada galat skrip dan tidak ada pelanggaran CSP. Yang TIDAK bisa diukur:
 * apakah teks Arabnya benar dan wajar, dan apakah warnanya enak dibaca — itu gerbang pemilik.
 * Dengan TANGKAPAN=<direktori> (infra/tes.sh) setiap halaman ditulis sebagai tangkapan layar.
 *
 * Tes ini GAGAL, tidak dilewati, bila peramban tidak ada.
 */
final class HalamanTest extends KelasCase
{
    private const ASAL = 'https://lokakelas.lokandita.com';

    /** bahasa, skema warna, lebar layar */
    private const RAGAM = [['id', 'light', 1280], ['ar', 'light', 1280], ['ar', 'dark', 1280], ['id', 'dark', 360], ['ar', 'dark', 390], ['en', 'light', 768]];

    /**
     * @param array<string, mixed>  $pengguna
     * @param array<string, string> $halaman nama berkas => jalur
     */
    private function lihat(array $pengguna, array $halaman): void
    {
        foreach (self::RAGAM as [$bahasa, $skema, $lebar]) {
            $this->idn->query("UPDATE users SET locale = '{$bahasa}' WHERE id = '{$pengguna['id']}'");
            $p = new Peramban(self::ASAL);
            $p->ukuran($lebar, 900);
            $p->perintah('Emulation.setEmulatedMedia', ['features' => [['name' => 'prefers-color-scheme', 'value' => $skema]]]);
            $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $pengguna['id']));
            foreach ($halaman as $nama => $jalur) {
                $apa = "{$nama} {$bahasa}/{$skema}/{$lebar}";
                $this->assertSame(200, $p->buka($jalur), $apa);
                $this->assertSame($bahasa === 'ar' ? 'rtl' : 'ltr', $p->js('document.documentElement.dir'), $apa);
                $this->assertSame($bahasa, $p->js('document.documentElement.lang'), $apa);
                $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), "{$apa}: halaman meluber ke samping");
                $this->assertSame([], $p->js('window.__csp'), "{$apa}: pelanggaran CSP");
                $this->assertSame([], $p->js('window.__galat'), "{$apa}: galat skrip");
                $this->assertDoesNotMatchRegularExpression('/\\bKelas\\.[A-Za-z]/', (string) $p->js('document.querySelector("main").innerText'), "{$apa}: kunci bahasa yang tidak diterjemahkan");
                Kepala::assertSatuBaris($p->js(Kepala::UKUR), $apa);
                $dir = (string) getenv('TANGKAPAN_DIR');
                if ($dir !== '') {
                    $tinggi = (int) min(6000, max(900, (int) $p->js('document.documentElement.scrollHeight')));
                    $p->ukuran($lebar, $tinggi);
                    file_put_contents("{$dir}/{$nama}-{$bahasa}-{$skema}-{$lebar}.png", $p->tangkap());
                    $p->ukuran($lebar, 900);
                }
            }
            unset($p);
        }
        $this->idn->query("UPDATE users SET locale = 'id' WHERE id = '{$pengguna['id']}'");
    }

    public function testHalamanStafDanMahasiswa(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Topik lama dengan judul yang cukup panjang untuk diuji pada layar sempit');
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);
        $this->kirim($ampu, "{$mt}/pertemuan/2", ['jenis' => 'BIASA', 'judul' => 'مقدمة في البرمجة']);
        $this->kirim($ampu, "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Laboratorium Komputer 2']);

        $this->lihat($d['pengampuX'], [
            'staf-beranda' => '/beranda',
            'staf-matkul'  => $mt,
            'staf-salin'   => "{$mt}/salin",
            'staf-kelas'   => "/kelas/{$d['kelasXA']}",
        ]);
        $this->lihat($d['superadmin'], ['admin-audit' => '/audit', 'admin-belum' => "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}"]);
        $this->lihat($d['mhsA'], ['mhs-beranda' => '/beranda', 'mhs-kelas' => "/kelas/{$d['kelasXA']}"]);
    }

    /**
     * Halaman mahasiswa di ponsel (SPEC-LOKAKELAS.md §14): pada 360 px tidak ada bagian halaman
     * yang harus digulir ke samping — juga tidak di dalam wadah tabel.
     */
    public function testHalamanKelasMahasiswaDiPonselTanpaGulirKeSamping(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik dengan judul yang panjang sekali supaya terlihat apakah ia melipat dengan baik');
        $this->kirim($this->sebagai($d['pengajarA']), "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Laboratorium Komputer Dasar Lantai 3']);
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['mhsA']['id']));
        foreach (['/beranda', "/kelas/{$d['kelasXA']}"] as $jalur) {
            $this->assertSame(200, $p->buka($jalur), $jalur);
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), $jalur);
            $this->assertSame(0, $p->js('[...document.querySelectorAll("main *")].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== "visible").length'), "{$jalur}: ada bagian yang harus digulir ke samping");
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), "{$jalur}: halaman mahasiswa tidak memakai tabel");
        }
        $this->assertSame(16, $p->js('document.querySelectorAll("[data-pertemuan-saya] > li").length'));
    }
}
