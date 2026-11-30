<?php

declare(strict_types=1);

namespace Tests\Policy;

use Lokandita\Auth\Testing\Http;
use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Kasus LINTAS KELAS (IDOR) untuk setiap rute yang memuat id (SPEC-LOKAKELAS.md §3), dan gerbang
 * tahap K2: seorang pengajar hanya melihat kelasnya sendiri; id kelas lain di URL ditolak;
 * mahasiswa hanya melihat kelas tempat ia terdaftar.
 *
 * Yang ditolak karena di luar lingkup mendapat 404 yang SAMA dengan id yang tidak ada, dan
 * penolakan tidak mengubah satu baris pun — baik tabel LokaKelas maupun roster.
 */
final class LingkupKelasTest extends KelasCase
{
    /**
     * Setiap rute ber-id LokaKelas, untuk mata kuliah, tahun dan kelas yang diberikan.
     *
     * @return list<array{0: string, 1: string, 2: array<string, string>}> [metode, jalur, isian]
     */
    private function rute(int $matkul, int $tahun, int $kelas): array
    {
        $mt = "/mata-kuliah/{$matkul}/{$tahun}";

        return [
            ['GET', "/kelas/{$kelas}", []],
            ['POST', "/kelas/{$kelas}/jadwal/3", ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Curian']],
            ['GET', $mt, []],
            ['POST', "{$mt}/siapkan", []],
            ['GET', "{$mt}/salin", []],
            ['POST', "{$mt}/salin", ['dari' => '1']],
            ['POST', "{$mt}/pertemuan/3", ['jenis' => 'UTS', 'judul' => 'Curian']],
        ];
    }

    /**
     * @param array<string, string> $isian
     */
    private function minta(Http $http, string $metode, string $jalur, array $isian): Http
    {
        return $metode === 'POST' ? $this->kirim($http, $jalur, $isian) : $http->get($jalur);
    }

    /**
     * @return array<string, mixed> dunia() dengan X dan Y sudah disiapkan pada tahun aktif
     */
    private function duniaBerisi(): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Rahasia X');
        $this->isiLangsung($d['matkulY'], $d['tahun'], 'Rahasia Y');
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Rahasia Lama');

        return $d;
    }

    public function testPengajarDenganIdKelasLainDiUrlDitolakDiSetiapRute(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['pengajarA']);

        // Kelasnya sendiri terbuka.
        $r = $http->get('/kelas/' . $d['kelasXA']);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('Mahasiswa Ani', $r->body);

        $sebelum = $this->sidik();
        $roster  = $this->sidikRoster();
        // Kelas XB (mata kuliah sama, pengajar lain) dan kelas YA (mata kuliah lain).
        foreach ([$d['kelasXB'], $d['kelasYA']] as $kelasLain) {
            foreach (['GET', 'POST'] as $metode) {
                $jalur = $metode === 'GET' ? "/kelas/{$kelasLain}" : "/kelas/{$kelasLain}/jadwal/3";
                $r     = $this->minta($http, $metode, $jalur, ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Curian']);
                $this->assertSame(404, $r->status, "{$metode} {$jalur}");
                $this->assertStringContainsString('Halaman tidak ditemukan', $r->body, $jalur);
                foreach (['Mahasiswa Budi', 'Mahasiswa Yudi', 'Pengajar Bambang', 'XB', 'YA', 'Rahasia', $d['mhsB']['nomor_induk']] as $bocor) {
                    $this->assertStringNotContainsString((string) $bocor, $r->body, "{$metode} {$jalur} membocorkan {$bocor}");
                }
            }
        }
        // Mata kuliah Y: semua rute mata kuliah.
        foreach ($this->rute($d['matkulY'], $d['tahun'], $d['kelasYA']) as [$metode, $jalur, $isian]) {
            $r = $this->minta($http, $metode, $jalur, $isian);
            $this->assertSame(404, $r->status, "{$metode} {$jalur}");
            $this->assertStringNotContainsString('Rahasia', $r->body, $jalur);
            $this->assertStringNotContainsString('UJY201', $r->body, $jalur);
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan yang ditolak mengubah data LokaKelas');
        $this->assertSame($roster, $this->sidikRoster(), 'roster berubah');
    }

    public function testPengajarMelihatMataKuliahnyaTetapiTidakBolehMengubahIsinya(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['pengajarA']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";

        // Melihat: boleh, dan hanya kelasnya sendiri yang tampil.
        $r = $http->get($mt);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('Rahasia X 3', $r->body);
        $this->assertStringContainsString('/kelas/' . $d['kelasXA'] . '"', $r->body);
        $this->assertStringNotContainsString('/kelas/' . $d['kelasXB'] . '"', $r->body);
        $this->assertStringNotContainsString('Pengajar Bambang', $r->body);
        $this->assertStringNotContainsString('<form method="post"', $r->body, 'pengajar tidak mendapat form di halaman mata kuliah');

        // Mengubah isi tingkat mata kuliah: 403 (SPEC-LOKAKELAS.md §17 butir 3), tanpa perubahan.
        $sebelum = $this->sidik();
        foreach ([["{$mt}/siapkan", []], ["{$mt}/salin", ['dari' => (string) $d['tahunLama']]], ["{$mt}/pertemuan/3", ['jenis' => 'UTS', 'judul' => 'Curian']]] as [$jalur, $isian]) {
            $this->assertSame(403, $this->kirim($http, $jalur, $isian)->status, $jalur);
        }
        $this->assertSame(403, $http->get("{$mt}/salin")->status);
        $this->assertSame($sebelum, $this->sidik());

        // Jadwal kelasnya sendiri: boleh.
        $r = $this->kirim($http, "/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'R1']);
        $this->assertSame(303, $r->status);
    }

    public function testPengampuHanyaMataKuliahnyaSendiri(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['pengampuX']);

        // Semua kelas mata kuliahnya, tanpa menjadi pengajarnya.
        foreach ([$d['kelasXA'], $d['kelasXB'], $d['kelasXArsip'], $d['kelasXLama']] as $k) {
            $this->assertSame(200, $http->get("/kelas/{$k}")->status, "kelas {$k}");
        }
        $sebelum = $this->sidik();
        foreach ($this->rute($d['matkulY'], $d['tahun'], $d['kelasYA']) as [$metode, $jalur, $isian]) {
            $r = $this->minta($http, $metode, $jalur, $isian);
            $this->assertSame(404, $r->status, "{$metode} {$jalur}");
            $this->assertStringNotContainsString('Rahasia', $r->body, $jalur);
        }
        $this->assertSame($sebelum, $this->sidik());
    }

    public function testDosenTanpaKelasDanPengajarTahunLainTidakMelihatApaPun(): void
    {
        $d = $this->duniaBerisi();
        // Dosen yang tidak mengampu dan tidak mengajar apa pun.
        $luar = $this->sebagai($d['dosenLuar']);
        $r    = $luar->get('/beranda');
        $this->assertSame(200, $r->status);
        $this->assertStringNotContainsString('UJX101', $r->body);
        $this->assertStringNotContainsString('/kelas/', $r->body);
        foreach ($this->rute($d['matkulX'], $d['tahun'], $d['kelasXA']) as [$metode, $jalur, $isian]) {
            $this->assertSame(404, $this->minta($luar, $metode, $jalur, $isian)->status, "{$metode} {$jalur}");
        }
        // Pengajar B mengajar XB pada tahun aktif saja: mata kuliah X pada tahun LAMA bukan lingkupnya.
        $b = $this->sebagai($d['pengajarB']);
        $this->assertSame(200, $b->get("/mata-kuliah/{$d['matkulX']}/{$d['tahun']}")->status);
        $this->assertSame(404, $b->get("/mata-kuliah/{$d['matkulX']}/{$d['tahunLama']}")->status);
        $this->assertSame(404, $b->get("/kelas/{$d['kelasXLama']}")->status);
    }

    public function testTerlarangDanTidakAdaDijawabSama(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['pengajarA']);
        $mhs  = $this->sebagai($d['mhsA']);
        $uji  = [
            [$http, "/kelas/{$d['kelasXB']}", '/kelas/99999999'],
            [$http, "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}", "/mata-kuliah/99999999/{$d['tahun']}"],
            [$http, "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}", "/mata-kuliah/{$d['matkulX']}/99999999"],
            [$mhs, "/kelas/{$d['kelasXB']}", '/kelas/99999999'],
        ];
        foreach ($uji as [$klien, $terlarang, $tidakAda]) {
            // Http mengembalikan dirinya sendiri, jadi isi jawaban pertama disalin dulu.
            $r = $klien->get($terlarang);
            $this->assertSame(404, $r->status, $terlarang);
            $a = self::inti($r->body, $terlarang);
            $r = $klien->get($tidakAda);
            $this->assertSame(404, $r->status, $tidakAda);
            $this->assertGreaterThan(100, strlen($a));
            $this->assertSame(self::inti($r->body, $tidakAda), $a, "{$terlarang} dan {$tidakAda} dijawab berbeda");
        }
    }

    public function testMahasiswaHanyaMelihatKelasTempatIaTerdaftar(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['mhsA']);

        $r = $http->get('/beranda');
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('/kelas/' . $d['kelasXA'] . '"', $r->body);
        $this->assertStringContainsString('UJX101', $r->body);
        foreach ([$d['kelasXB'], $d['kelasYA'], $d['kelasXArsip'], $d['kelasXLama']] as $k) {
            $this->assertStringNotContainsString("/kelas/{$k}\"", $r->body);
        }
        $this->assertStringNotContainsString('UJY201', $r->body);
        $this->assertStringNotContainsString('/mata-kuliah/', $r->body);
        $this->assertStringNotContainsString('/audit', $r->body);

        // Kelasnya sendiri: pertemuan, pengajarnya; TIDAK ada daftar mahasiswa dan tidak ada form.
        $r = $http->get('/kelas/' . $d['kelasXA']);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('Rahasia X 3', $r->body);
        $this->assertStringContainsString('Pengajar Aminah', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Mundur', $r->body);
        $this->assertStringNotContainsString('data-mahasiswa', $r->body);
        $this->assertStringNotContainsString('<form method="post"', self::inti($r->body, ''));

        // Kelas yang bukan miliknya: kelas lain mata kuliah yang sama, mata kuliah lain, kelas arsip, tahun lama.
        $sebelum = $this->sidik();
        foreach ([$d['kelasXB'], $d['kelasYA'], $d['kelasXArsip'], $d['kelasXLama']] as $k) {
            $r = $http->get("/kelas/{$k}");
            $this->assertSame(404, $r->status, "kelas {$k}");
            foreach (['Mahasiswa Budi', 'Pengajar Bambang', 'Rahasia', 'XB', 'UJY201'] as $bocor) {
                $this->assertStringNotContainsString($bocor, $r->body, "kelas {$k} membocorkan {$bocor}");
            }
        }
        // Rute staf: 403 untuk mahasiswa, juga pada kelasnya sendiri.
        foreach (array_merge($this->rute($d['matkulX'], $d['tahun'], $d['kelasXA']), $this->rute($d['matkulY'], $d['tahun'], $d['kelasXB'])) as [$metode, $jalur, $isian]) {
            if ($metode === 'GET' && str_starts_with($jalur, '/kelas/')) {
                continue; // halaman kelas diuji di atas
            }
            $this->assertSame(403, $this->minta($http, $metode, $jalur, $isian)->status, "{$metode} {$jalur}");
        }
        $this->assertSame(403, $http->get('/audit')->status);
        $this->assertSame($sebelum, $this->sidik());
    }

    public function testMahasiswaYangTidakLagiBerhakTidakMelihatKelasnya(): void
    {
        $d = $this->duniaBerisi();
        // Mengundurkan diri; kelasnya diarsipkan; tahunnya sudah diarsipkan.
        foreach (['mhsMundur' => 'kelasXA', 'mhsArsip' => 'kelasXArsip', 'mhsLama' => 'kelasXLama'] as $siapa => $kelas) {
            $http = $this->sebagai($d[$siapa]);
            $this->assertSame(404, $http->get("/kelas/{$d[$kelas]}")->status, $siapa);
            $r = $http->get('/beranda');
            $this->assertSame(200, $r->status, $siapa);
            $this->assertStringContainsString('data-kelas-kosong', $r->body, $siapa);
            $this->assertStringNotContainsString('/kelas/', $r->body, $siapa);
        }
    }

    /**
     * Roster dibaca pada setiap permintaan (SPEC-LOKAKELAS.md §4): mahasiswa yang dipindah
     * langsung menjadi mahasiswa kelas barunya, dan yang keluar langsung kehilangan aksesnya.
     */
    public function testPindahKelasDanKeluarBerlakuPadaPermintaanBerikutnya(): void
    {
        $d    = $this->duniaBerisi();
        $http = $this->sebagai($d['mhsA']);
        $this->assertSame(200, $http->get("/kelas/{$d['kelasXA']}")->status);
        $this->assertSame(404, $http->get("/kelas/{$d['kelasXB']}")->status);

        $this->roster->query("UPDATE enrollments SET class_id = {$d['kelasXB']} WHERE user_id = '{$d['mhsA']['id']}'");
        $this->assertSame(404, $http->get("/kelas/{$d['kelasXA']}")->status);
        $this->assertSame(200, $http->get("/kelas/{$d['kelasXB']}")->status);

        $this->roster->query("UPDATE enrollments SET status = 'MENGUNDURKAN_DIRI' WHERE user_id = '{$d['mhsA']['id']}'");
        $this->assertSame(404, $http->get("/kelas/{$d['kelasXB']}")->status);

        // Pengajar yang dicabut dari kelasnya kehilangan kelas itu pada permintaan berikutnya.
        $a = $this->sebagai($d['pengajarA']);
        $this->assertSame(200, $a->get("/kelas/{$d['kelasXA']}")->status);
        $this->roster->query("DELETE FROM class_teachers WHERE class_id = {$d['kelasXA']}");
        $this->assertSame(404, $a->get("/kelas/{$d['kelasXA']}")->status);
    }

    public function testBerandaStafHanyaMemuatLingkupnya(): void
    {
        $d = $this->duniaBerisi();
        $r = $this->sebagai($d['pengajarA'])->get('/beranda');
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('/kelas/' . $d['kelasXA'] . '"', $r->body);
        foreach ([$d['kelasXB'], $d['kelasYA'], $d['kelasXLama']] as $k) {
            $this->assertStringNotContainsString("/kelas/{$k}\"", $r->body);
        }
        $this->assertStringNotContainsString('UJY201', $r->body);
        $this->assertStringNotContainsString('Pengajar Bambang', $r->body);
        $this->assertStringContainsString('Anda pengajar', $r->body);
        $this->assertStringContainsString('data-ringkas="kelas">1<', $r->body);
        $this->assertStringContainsString('data-ringkas="mahasiswa">1<', $r->body);
        $this->assertStringNotContainsString('href="/audit"', $r->body);

        $r = $this->sebagai($d['superadmin'])->get('/beranda');
        $this->assertStringContainsString('UJX101', $r->body);
        $this->assertStringContainsString('UJY201', $r->body);
        $this->assertStringContainsString('href="/audit"', $r->body);
    }

    /**
     * Kelas kosong boleh dihapus di Akun Lokandita walau LokaKelas menyimpan jadwal untuknya
     * (KONTRAK.md §18: pembaca tidak punya kunci asing). LokaKelas harus tetap berjalan.
     */
    public function testKelasYangHilangDariRosterTidakMerusakHalamanLain(): void
    {
        $d     = $this->duniaBerisi();
        $admin = $this->sebagai($d['superadmin']);
        $kosong = RosterFixtures::kelas($this->roster, $d['matkulX'], $d['tahun'], ['name' => 'XK-kosong']);
        $this->assertSame(303, $this->kirim($admin, "/kelas/{$kosong}/jadwal/2", ['tanggal' => '2026-12-02', 'mulai' => '10:00', 'selesai' => '11:40', 'ruang' => 'R9'])->status);
        $this->roster->query("DELETE FROM classes WHERE id = {$kosong}");

        $this->assertSame(404, $admin->get("/kelas/{$kosong}")->status);
        $this->assertSame(200, $admin->get('/beranda')->status);
        $this->assertSame(200, $admin->get("/mata-kuliah/{$d['matkulX']}/{$d['tahun']}")->status);
        $this->assertSame(200, $admin->get("/kelas/{$d['kelasXA']}")->status);
        // Barisnya tetap ada: tidak ada yang dihapus diam-diam.
        $this->assertSame('1', $this->db->query("SELECT COUNT(*) AS n FROM jadwal_pertemuan WHERE class_id = {$kosong}")->fetch_assoc()['n']);
    }
}
