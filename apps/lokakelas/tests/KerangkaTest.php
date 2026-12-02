<?php

declare(strict_types=1);

namespace Tests;

use Tests\Support\KelasCase;

/**
 * Tahap K1: kerangka LokaKelas lewat HTTP sungguhan ke lokakelas-tes. Yang dibuktikan: ia
 * menjawab sebagai dirinya, tidak membuka apa pun selain yang disebut KONTRAK.md §4, dan tidak
 * pernah menjawab sebuah berkas dari volume berkas sebagai berkas statis (KONTRAK.md §9).
 */
final class KerangkaTest extends KelasCase
{
    public function testHealthzMenyebutAplikasiDanCommit(): void
    {
        $r = $this->tamu()->get('/healthz');
        $this->assertSame(200, $r->status);
        $this->assertSame(['app' => 'lokakelas', 'commit' => 'tes'], json_decode($r->body, true));
        $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'));
        // Header keamanan aplikasi dipasang filter `keamanan` pada setiap jawaban yang lewat rute.
        $this->assertStringContainsString("default-src 'self'", (string) $r->header('Content-Security-Policy'));
        $this->assertSame('nosniff', $r->header('X-Content-Type-Options'));
    }

    public function testRobotsMelarangSemuanya(): void
    {
        $r = $this->tamu()->get('/robots.txt');
        $this->assertSame(200, $r->status);
        $this->assertSame("User-agent: *\nDisallow: /\n", $r->body);
    }

    public function testPilihanBahasaDisimpanDanKembaliHanyaKeJalurLokal(): void
    {
        $r = $this->tamu()->get('/bahasa/ar?kembali=https://evil.example/');
        $this->assertContains($r->status, [302, 303]);
        $this->assertStringNotContainsString('evil.example', (string) $r->header('Location'));
        $r = $this->tamu()->get('/bahasa/xx');
        $this->assertContains($r->status, [302, 303]);
        $this->assertStringStartsWith('/', (string) parse_url((string) $r->header('Location'), PHP_URL_PATH));
    }

    public function testHalamanDepanPublikTidakDiindeksDanMenunjukKeBeranda(): void
    {
        $r = $this->tamu()->get('/');
        $this->assertSame(200, $r->status);
        $this->assertMatchesRegularExpression('/<meta name="robots" content="noindex, ?nofollow"/', $r->body);
        $this->assertStringContainsString('href="/beranda"', $r->body);
        $this->assertStringContainsString('LokaKelas', $r->body);
        $this->assertStringNotContainsString('rel="canonical"', $r->body);
    }

    /**
     * Ketiga bahasa ada sejak commit pertama: tidak ada kunci bahasa yang tampil mentah, dan
     * halaman berbahasa Arab berarah kanan-ke-kiri.
     */
    public function testHalamanDepanDalamTigaBahasa(): void
    {
        foreach (['id' => 'Ruang kelas mata kuliah', 'en' => 'The course classroom', 'ar' => 'قاعة المقررات'] as $kode => $kalimat) {
            $http = $this->tamu();
            $http->get('/bahasa/' . $kode);
            $r = $http->get('/');
            $this->assertSame(200, $r->status, $kode);
            $this->assertStringContainsString($kalimat, $r->body, $kode);
            $this->assertStringNotContainsString('Kelas.depan', $r->body, $kode);
            $this->assertStringContainsString('lang="' . $kode . '"', $r->body, $kode);
            if ($kode === 'ar') {
                $this->assertStringContainsString('dir="rtl"', $r->body);
            }
        }
    }

    public function testPembawaCookieSesiDibawaKeBeranda(): void
    {
        $http = $this->tamu();
        $http->cookies['lokandita_sid'] = str_repeat('a', 43);
        $r = $http->get('/');
        $this->assertContains($r->status, [302, 303]);
        $this->assertStringEndsWith('/beranda', (string) $r->header('Location'));
    }

    public function testBerandaTanpaSesiMengarahKeHalamanMasuk(): void
    {
        $r = $this->tamu()->get('/beranda');
        $this->assertContains($r->status, [302, 303, 307]);
        $this->assertSame(
            (string) getenv('AUTH_LOGIN_URL') . '?next=' . rawurlencode(rtrim((string) getenv('APP_URL'), '/') . '/beranda'),
            $r->header('Location')
        );
    }

    public function testBerandaMenyapaPenggunaYangMasuk(): void
    {
        foreach (['superadmin', 'dosen', 'mahasiswa'] as $peran) {
            $r = $this->sebagai($this->user($peran, 'Pengguna ' . ucfirst($peran)))->get('/beranda');
            $this->assertSame(200, $r->status, $peran);
            $this->assertStringContainsString('Pengguna ' . ucfirst($peran), $r->body, $peran);
            $this->assertDoesNotMatchRegularExpression('/\\bKelas\\.[A-Za-z]/', $r->body, $peran . ': kunci bahasa yang tidak diterjemahkan');
            $this->assertStringContainsString('noindex', $r->body, $peran);
            $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'), $peran);
        }
    }

    /**
     * Volume berkas bukan berkas statis (KONTRAK.md §9): tidak ada alamat yang menjawab isi
     * /srv/berkas, apa pun bentuk alamatnya, dengan atau tanpa sesi.
     */
    public function testTidakAdaAlamatYangMenjawabBerkasDariVolume(): void
    {
        $kunci  = str_repeat('0', 32);
        $alamat = [
            '/berkas/' . $kunci, '/berkas/00/' . $kunci, '/srv/berkas/00/' . $kunci, '/media/' . $kunci, '/media/00/' . $kunci,
            '/media/hero/' . $kunci . '-480.jpg', '/dokumen/' . $kunci, '/unduh/' . $kunci, '/berkas/', '/media/',
        ];
        $masuk = $this->sebagai($this->user('superadmin', 'Superadmin Uji'));
        foreach ($alamat as $jalur) {
            foreach (['tamu' => $this->tamu(), 'superadmin' => $masuk] as $siapa => $http) {
                $r = $http->get($jalur);
                $this->assertContains($r->status, [403, 404], "{$jalur} sebagai {$siapa}");
                $this->assertStringNotContainsString('berkas uji pemulihan', $r->body, "{$jalur} sebagai {$siapa}");
            }
        }
    }

    /**
     * Belum ada halaman lain: tidak ada rute daftar mata kuliah, tugas, presensi, unggah, SEB, atau
     * API internal, dan tidak ada rute materi atau dokumen di luar kelas atau mata kuliahnya.
     * (Kelas, mata kuliah per tahun dan log audit ada sejak K2; materi dan data saya sejak K3.)
     */
    public function testBelumAdaHalamanLain(): void
    {
        $masuk = $this->sebagai($this->user('superadmin', 'Superadmin Uji'));
        foreach (['/mata-kuliah', '/mata-kuliah/1', '/pertemuan/1', '/materi/1', '/materi/1/berkas', '/dokumen/1', '/berkas/1', '/tugas/1', '/presensi/1', '/unggah', '/seb', '/internal/session/touch'] as $jalur) {
            $this->assertSame(404, $masuk->get($jalur)->status, $jalur);
            $this->assertSame(404, $this->tamu()->get($jalur)->status, $jalur);
        }
    }
}
