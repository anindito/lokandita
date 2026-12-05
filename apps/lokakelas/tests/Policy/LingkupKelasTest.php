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

    /**
     * K3 — setiap rute materi, berkas dan versi, dengan id milik kelas atau mata kuliah LAIN
     * (SPEC-LOKAKELAS.md §3, §11): mahasiswa atau pengajar kelas A yang meminta materi, berkas
     * atau versi kelas B mendapat "tidak ditemukan" — jawaban yang SAMA dengan id yang tidak ada —
     * lewat alamat kelasnya sendiri maupun alamat kelas lain, dan tidak ada yang berubah.
     */
    public function testMateriBerkasDanVersiKelasLainDijawabSamaDenganYangTidakAda(): void
    {
        $d = $this->duniaBerisi();
        $x = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $y = "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}";
        $a = "/kelas/{$d['kelasXA']}";
        $b = "/kelas/{$d['kelasXB']}";
        $c = "/kelas/{$d['kelasYA']}";
        // Semuanya TERBIT: yang diuji di sini lingkup, bukan status.
        $ampuX = $this->sebagai($d['pengampuX']);
        $ampuY = $this->sebagai($d['pengampuY']);
        $milik = [
            'kelas XB (berkas)'  => [$b, $this->buatMateri($ampuX, $b, 'BERKAS', ['judul' => 'Rahasia berkas XB'], ['xb.pdf', self::pdf('BOCOR-ISI-XB')], true)],
            'kelas XB (tautan)'  => [$b, $this->buatMateri($ampuX, $b, 'TAUTAN', ['judul' => 'Rahasia tautan XB', 'tautan' => 'https://contoh.test/BOCOR-ISI-XB'], null, true)],
            'kelas XB (teks)'    => [$b, $this->buatMateri($ampuX, $b, 'TEKS', ['judul' => 'Rahasia teks XB', 'teks' => 'BOCOR-ISI-XB'], null, true)],
            'kelas YA (berkas)'  => [$c, $this->buatMateri($ampuY, $c, 'BERKAS', ['judul' => 'Rahasia berkas YA'], ['ya.pdf', self::pdf('BOCOR-ISI-YA')], true)],
            'matkul Y (berkas)'  => [$c, $this->buatMateri($ampuY, $y, 'BERKAS', ['judul' => 'Rahasia berkas Y'], ['y.pdf', self::pdf('BOCOR-ISI-Y')], true)],
        ];
        $sendiri = $this->buatMateri($ampuX, $a, 'BERKAS', ['judul' => 'Berkas XA'], ['xa.pdf', self::pdf('ISI-XA')], true);
        $this->unggah($ampuX, "{$b}/materi/{$milik['kelas XB (berkas)'][1]}/versi", [], 'xb2.pdf', self::pdf('BOCOR-ISI-XB versi 2'));
        $tidakAda = 99999999;

        // Semua rute ber-id materi, untuk alamat dasar dan id yang diberikan.
        $rute = static fn (string $dasar, int $id): array => [
            ['GET', "{$dasar}/materi/{$id}", []],
            ['GET', "{$dasar}/materi/{$id}/berkas", []],
            ['GET', "{$dasar}/materi/{$id}/buka", []],
            ['GET', "{$dasar}/materi/{$id}/jejak", []],
            ['GET', "{$dasar}/materi/{$id}/versi/1/berkas", []],
            ['GET', "{$dasar}/materi/{$id}/versi/2/berkas", []],
            ['POST', "{$dasar}/materi/{$id}", ['judul' => 'Curian', 'pertemuan' => '', 'teks' => 'Curian', 'tautan' => 'https://curian.test/']],
            ['POST', "{$dasar}/materi/{$id}/status", ['tindakan' => 'arsipkan']],
            ['POST', "{$dasar}/materi/{$id}/versi", []],
        ];
        $bocor = ['BOCOR-ISI', 'Rahasia berkas', 'Rahasia tautan', 'Rahasia teks', 'xb.pdf', 'ya.pdf', 'Mahasiswa Budi', 'Mahasiswa Yudi', 'UJY201'];

        $pelaku = [
            'pengajar A' => [$this->sebagai($d['pengajarA']), false],
            'mahasiswa A' => [$this->sebagai($d['mhsA']), true],
            'dosen luar' => [$this->sebagai($d['dosenLuar']), false],
        ];
        $sebelum = $this->sidik();
        foreach ($pelaku as $siapa => [$http, $mahasiswa]) {
            // Acuan: id yang tidak ada, lewat kelas sendiri (untuk dosen luar: kelas XA pun bukan miliknya).
            $r = $http->get("{$a}/materi/{$tidakAda}");
            $this->assertSame(404, $r->status, $siapa);
            $acuan = self::inti($r->body, "{$a}/materi/{$tidakAda}");
            $this->assertGreaterThan(100, strlen($acuan));

            foreach ($milik as $apa => [$dasarAsli, $id]) {
                // Lewat alamat kelasnya SENDIRI dengan id milik orang lain, lewat alamat kelas
                // pemiliknya, dan lewat alamat mata kuliah X dan Y.
                foreach ([$a, $dasarAsli, $x, $y] as $dasar) {
                    foreach ($rute($dasar, $id) as [$metode, $jalur, $isian]) {
                        $r = $this->minta($http, $metode, $jalur, $isian);
                        // Rute khusus staf dijawab 403 oleh filter bagi mahasiswa, apa pun id-nya;
                        // semua yang lain 404. Tidak pernah 200, 303 atau isi berkas.
                        // /buka dan /jejak hanya ada di bawah /kelas: di bawah /mata-kuliah keduanya bukan rute (404).
                        $bukanRute = str_starts_with($jalur, '/mata-kuliah/') && (str_ends_with($jalur, '/buka') || str_ends_with($jalur, '/jejak'));
                        $harap     = ! $bukanRute && $mahasiswa && ($metode === 'POST' || str_contains($jalur, '/versi/') || str_ends_with($jalur, '/jejak') || str_starts_with($jalur, '/mata-kuliah/')) ? 403 : 404;
                        $this->assertSame($harap, $r->status, "{$siapa}, {$apa}: {$metode} {$jalur}");
                        $this->assertNull($r->header('Location'), "{$siapa}: {$jalur}");
                        $this->assertNull($r->header('Content-Disposition'), "{$siapa}: {$jalur}");
                        foreach ($bocor as $kata) {
                            $this->assertStringNotContainsString($kata, $r->body, "{$siapa}, {$apa}: {$metode} {$jalur} membocorkan {$kata}");
                        }
                        if ($harap === 404 && $metode === 'GET' && $jalur === "{$dasar}/materi/{$id}") {
                            $this->assertSame($acuan, self::inti($r->body, $jalur), "{$siapa}, {$apa}: 'bukan hak Anda' dijawab berbeda dari 'tidak ada'");
                        }
                    }
                }
            }
            // Halaman kelasnya sendiri tidak memuat satu pun dari materi itu.
            if ($siapa !== 'dosen luar') {
                $r = $http->get($a);
                $this->assertSame(200, $r->status);
                $this->assertStringContainsString('Berkas XA', $r->body);
                foreach ($bocor as $kata) {
                    if ($kata !== 'Mahasiswa Budi' && $kata !== 'Mahasiswa Yudi') {
                        $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: halaman kelas membocorkan {$kata}");
                    }
                }
            }
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas mengubah data (termasuk jejak akses dan log audit)');
        $this->assertSame('0', $this->db->query('SELECT COUNT(*) AS n FROM akses_materi')->fetch_assoc()['n']);

        // Pengajar B dan mahasiswa B, sebaliknya, pada materi kelas XA.
        foreach ([$this->sebagai($d['pengajarB']), $this->sebagai($d['mhsB'])] as $http) {
            foreach (["{$b}/materi/{$sendiri}", "{$b}/materi/{$sendiri}/berkas", "{$a}/materi/{$sendiri}", "{$a}/materi/{$sendiri}/berkas"] as $jalur) {
                $r = $http->get($jalur);
                $this->assertSame(404, $r->status, $jalur);
                $this->assertStringNotContainsString('ISI-XA', $r->body);
            }
        }
        // Pemiliknya sendiri tetap mendapatkannya.
        $this->assertStringContainsString('ISI-XA', $this->sebagai($d['mhsA'])->get("{$a}/materi/{$sendiri}/berkas")->body);
        $this->assertStringContainsString('BOCOR-ISI-XB versi 2', $this->sebagai($d['mhsB'])->get("{$b}/materi/{$milik['kelas XB (berkas)'][1]}/berkas")->body);
        $this->assertStringContainsString('BOCOR-ISI-XB', $this->sebagai($d['pengajarB'])->get("{$b}/materi/{$milik['kelas XB (berkas)'][1]}/versi/1/berkas")->body);
        // Mahasiswa yang dipindah ke XB: pada permintaan berikutnya materi XA tertutup, materi XB terbuka.
        $this->roster->query("UPDATE enrollments SET class_id = {$d['kelasXB']} WHERE user_id = '{$d['mhsA']['id']}'");
        $ani = $this->sebagai($d['mhsA']);
        $this->assertSame(404, $ani->get("{$a}/materi/{$sendiri}/berkas")->status);
        $this->assertSame(404, $ani->get("{$b}/materi/{$sendiri}/berkas")->status);
        $this->assertSame(200, $ani->get("{$b}/materi/{$milik['kelas XB (berkas)'][1]}/berkas")->status);
    }

    /**
     * K4 — tugas, kiriman, berkas kiriman, berkas umpan balik, nilai, perpanjangan dan ekspor
     * milik kelas lain dijawab sama dengan yang tidak ada, lewat alamat mana pun; dan untuk tugas
     * mata kuliah yang SAMA, mahasiswa kelas lain tidak terjangkau lewat kelas sendiri.
     */
    public function testTugasKirimanNilaiDanEksporKelasLainTidakTerjangkau(): void
    {
        $d = $this->duniaBerisi();
        $x = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $y = "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}";
        $a = "/kelas/{$d['kelasXA']}";
        $b = "/kelas/{$d['kelasXB']}";
        $c = "/kelas/{$d['kelasYA']}";
        $ampuX = $this->sebagai($d['pengampuX']);
        $ampuY = $this->sebagai($d['pengampuY']);
        // Tugas dengan kiriman berberkas, nilai, berkas umpan balik dan nilai yang sudah dirilis.
        $lengkap = function (Http $ampu, string $dasar, string $kelasUrl, int $kelasId, array $mhs, string $tanda): int {
            $id = $this->buatTugas($ampu, $dasar, ['judul' => "Rahasia tugas {$tanda}"], true);
            $this->bukaTugas($id, $kelasId);
            $this->assertSame(303, $this->unggahBanyak($this->sebagai($mhs), "{$kelasUrl}/tugas/{$id}/kiriman", ['teks' => "BOCOR-TEKS-{$tanda}", 'tautan' => "https://contoh.test/BOCOR-TAUTAN-{$tanda}"], [["jawaban-{$tanda}.pdf", self::pdf("BOCOR-KIRIMAN-{$tanda}")]])->status);
            $this->assertSame(303, $this->unggah($ampu, "{$kelasUrl}/tugas/{$id}/mahasiswa/{$mhs['id']}/nilai", ['skor' => '77', 'umpan_balik' => "BOCOR-UMPAN-{$tanda}"], "koreksi-{$tanda}.pdf", self::pdf("BOCOR-KOREKSI-{$tanda}"))->status);
            $this->assertSame(303, $this->kirim($ampu, "{$kelasUrl}/tugas/{$id}/rilis", ['tindakan' => 'rilis'])->status);

            return $id;
        };
        $milik = [
            'tugas kelas XB' => [$b, $lengkap($ampuX, $b, $b, $d['kelasXB'], $d['mhsB'], 'XB'), $d['mhsB']['id']],
            'tugas kelas YA' => [$c, $lengkap($ampuY, $c, $c, $d['kelasYA'], $d['mhsY'], 'YA'), $d['mhsY']['id']],
            'tugas matkul Y' => [$c, $lengkap($ampuY, $y, $c, $d['kelasYA'], $d['mhsY'], 'Y'), $d['mhsY']['id']],
        ];
        // Tugas mata kuliah X, terbuka bagi XA dan XB; yang mengirim baru Budi (XB).
        $bersama = $lengkap($ampuX, $x, $b, $d['kelasXB'], $d['mhsB'], 'XSAMA');
        $this->bukaTugas($bersama, $d['kelasXA']);
        $tidakAda = 99999999;
        [$t, $j]  = self::wib('+3 day');

        $rute = static fn (string $dasar, int $id, string $u): array => [
            ['GET', "{$dasar}/tugas/{$id}", []],
            ['POST', "{$dasar}/tugas/{$id}", ['judul' => 'Curian'] + self::TUGAS],
            ['POST', "{$dasar}/tugas/{$id}/status", ['tindakan' => 'arsipkan']],
            ['POST', "{$dasar}/tugas/{$id}/waktu", []],
            ['POST', "{$dasar}/tugas/{$id}/rilis", ['tindakan' => 'tarik']],
            ['POST', "{$dasar}/tugas/{$id}/csv", []],
            ['POST', "{$dasar}/tugas/{$id}/zip", []],
            ['GET', "{$dasar}/tugas/{$id}/mahasiswa/{$u}", []],
            ['POST', "{$dasar}/tugas/{$id}/mahasiswa/{$u}/nilai", ['skor' => '1', 'umpan_balik' => 'Curian']],
            ['POST', "{$dasar}/tugas/{$id}/mahasiswa/{$u}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Curian']],
            ['GET', "{$dasar}/tugas/{$id}/mahasiswa/{$u}/kiriman/1/berkas/1", []],
            ['GET', "{$dasar}/tugas/{$id}/mahasiswa/{$u}/umpan-balik", []],
            ['POST', "{$dasar}/tugas/{$id}/kiriman", ['teks' => 'Curian']],
            ['GET', "{$dasar}/tugas/{$id}/kiriman/1/berkas/1", []],
            ['GET', "{$dasar}/tugas/{$id}/umpan-balik", []],
        ];
        $bocor  = ['BOCOR-', 'Rahasia tugas', 'jawaban-', 'koreksi-', 'Mahasiswa Budi', 'Mahasiswa Yudi', 'UJY201'];
        $pelaku = [
            'pengajar A'  => [$this->sebagai($d['pengajarA']), false],
            'mahasiswa A' => [$this->sebagai($d['mhsA']), true],
            'dosen luar'  => [$this->sebagai($d['dosenLuar']), false],
        ];
        $sebelum = $this->sidik();
        foreach ($pelaku as $siapa => [$http, $mahasiswa]) {
            $r = $http->get("{$a}/tugas/{$tidakAda}");
            $this->assertSame(404, $r->status, $siapa);
            $acuan = self::inti($r->body, "{$a}/tugas/{$tidakAda}");
            $this->assertGreaterThan(100, strlen($acuan));

            foreach ($milik as $apa => [$dasarAsli, $id, $u]) {
                foreach ([$a, $dasarAsli, $x, $y] as $dasar) {
                    foreach ($rute($dasar, $id, $u) as [$metode, $jalur, $isian]) {
                        $r        = $this->minta($http, $metode, $jalur, $isian);
                        $ekor     = substr($jalur, strlen("{$dasar}/tugas/{$id}"));
                        $diMatkul = str_starts_with($jalur, '/mata-kuliah/');
                        // Di bawah /mata-kuliah hanya tugasnya sendiri dan statusnya yang merupakan rute.
                        $bukanRute = $diMatkul && ! in_array($ekor, ['', '/status'], true);
                        $khususMhs = in_array($ekor, ['/kiriman', '/kiriman/1/berkas/1', '/umpan-balik'], true);
                        if ($bukanRute) {
                            $harap = [404];
                        } elseif ($mahasiswa) {
                            // Rute staf dijawab 403 oleh filter bagi mahasiswa, apa pun id-nya.
                            $harap = $khususMhs || ($metode === 'GET' && $ekor === '' && ! $diMatkul) ? [404] : [403];
                        } else {
                            // Rute khusus mahasiswa dijawab 403 oleh filter bagi staf. Mengubah tugas di mata kuliah yang
                            // terlihat tetapi bukan ampuannya: 403 atau 404 — keduanya penolakan tanpa isi.
                            $harap = $khususMhs ? [403] : ($diMatkul && $metode === 'POST' ? [403, 404] : [404]);
                        }
                        $this->assertContains($r->status, $harap, "{$siapa}, {$apa}: {$metode} {$jalur}");
                        $this->assertNull($r->header('Location'), "{$siapa}: {$jalur}");
                        $this->assertNull($r->header('Content-Disposition'), "{$siapa}: {$jalur}");
                        foreach ($bocor as $kata) {
                            $this->assertStringNotContainsString($kata, $r->body, "{$siapa}, {$apa}: {$metode} {$jalur} membocorkan {$kata}");
                        }
                        if ($r->status === 404 && $metode === 'GET' && $ekor === '' && ! $diMatkul) {
                            $this->assertSame($acuan, self::inti($r->body, $jalur), "{$siapa}, {$apa}: 'bukan hak Anda' dijawab berbeda dari 'tidak ada'");
                        }
                    }
                }
            }
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas mengubah data');

        // Tugas mata kuliah yang SAMA, mahasiswa kelas LAIN: pengajar A lewat kelasnya sendiri tidak
        // menjangkau Budi (XB) — halaman, nilai, perpanjangan, berkas kiriman, berkas umpan balik.
        $ajarA = $this->sebagai($d['pengajarA']);
        $ani   = $this->sebagai($d['mhsA']);
        $budi  = (string) $d['mhsB']['id'];
        $this->assertSame(200, $ajarA->get("{$a}/tugas/{$bersama}")->status);
        foreach ($rute($a, $bersama, $budi) as [$metode, $jalur, $isian]) {
            if (! str_contains($jalur, '/mahasiswa/')) {
                continue;
            }
            $r = $this->minta($ajarA, $metode, $jalur, $isian);
            $this->assertSame(404, $r->status, "pengajar A: {$metode} {$jalur}");
            $this->assertStringNotContainsString('BOCOR-', $r->body);
            $this->assertNull($r->header('Content-Disposition'));
        }
        // Pengajar A dengan alamat kelas XB dan mahasiswa XB: kelas itu bukan lingkupnya.
        $this->assertSame(404, $ajarA->get("{$b}/tugas/{$bersama}/mahasiswa/{$budi}/kiriman/1/berkas/1")->status);
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas pada tugas bersama mengubah data');
        // Halaman, CSV dan ZIP kelas XA untuk tugas itu tidak memuat apa pun milik Budi.
        $this->assertStringNotContainsString('Mahasiswa Budi', $ajarA->get("{$a}/tugas/{$bersama}")->body);
        $csv = $this->kirim($ajarA, "{$a}/tugas/{$bersama}/csv");
        $this->assertSame(200, $csv->status);
        $this->assertStringContainsString('Mahasiswa Ani', $csv->body);
        $this->assertStringNotContainsString('Mahasiswa Budi', $csv->body);
        $this->assertStringNotContainsString('BOCOR-', $csv->body);
        $this->assertStringNotContainsString('BOCOR-', $this->kirim($ajarA, "{$a}/tugas/csv")->body);
        $zip = $this->kirim($ajarA, "{$a}/tugas/{$bersama}/zip");
        $this->assertSame(303, $zip->status, 'ZIP kelas XA kosong: belum ada kiriman dari XA');
        $this->assertStringNotContainsString('BOCOR-', $zip->body);
        // Ani (XA) belum mengirim: nomor versi dan berkas "1" tidak pernah menunjuk kiriman Budi; nilai Budi bukan nilainya.
        $this->assertSame(404, $ani->get("{$a}/tugas/{$bersama}/kiriman/1/berkas/1")->status);
        $this->assertSame(404, $ani->get("{$a}/tugas/{$bersama}/umpan-balik")->status);
        $r = $ani->get("{$a}/tugas/{$bersama}");
        $this->assertSame(200, $r->status);
        $this->assertStringNotContainsString('BOCOR-', $r->body);
        $this->assertStringNotContainsString('data-nilai-saya', $r->body);
        // Sesudah Ani mengirim, alamat yang sama memberi berkasnya SENDIRI; ZIP XA memuat miliknya saja.
        $this->assertSame(303, $this->unggahBanyak($ani, "{$a}/tugas/{$bersama}/kiriman", [], [['ani.pdf', self::pdf('ISI-KIRIMAN-ANI')]])->status);
        $r = $ani->get("{$a}/tugas/{$bersama}/kiriman/1/berkas/1");
        $this->assertStringContainsString('ISI-KIRIMAN-ANI', $r->body);
        $this->assertStringNotContainsString('BOCOR-', $r->body);
        $zip = $this->kirim($ajarA, "{$a}/tugas/{$bersama}/zip");
        $this->assertSame(200, $zip->status);
        $this->assertStringContainsString('ISI-KIRIMAN-ANI', $zip->body);
        $this->assertStringNotContainsString('BOCOR-', $zip->body);
        // Pemiliknya sendiri tetap mendapat miliknya.
        $this->assertStringContainsString('BOCOR-KIRIMAN-XSAMA', $this->sebagai($d['mhsB'])->get("{$b}/tugas/{$bersama}/kiriman/1/berkas/1")->body);
        $this->assertStringContainsString('BOCOR-KOREKSI-XSAMA', $this->sebagai($d['mhsB'])->get("{$b}/tugas/{$bersama}/umpan-balik")->body);
        $this->assertStringContainsString('BOCOR-KIRIMAN-XSAMA', $this->sebagai($d['pengajarB'])->get("{$b}/tugas/{$bersama}/mahasiswa/{$budi}/kiriman/1/berkas/1")->body);

        // Mahasiswa yang dipindah ke XB: pada permintaan berikutnya tugas XA tertutup baginya,
        // sedangkan pengajar A masih melihat kirimannya (ditandai bukan lagi mahasiswa kelas ini).
        $this->roster->query("UPDATE enrollments SET class_id = {$d['kelasXB']} WHERE user_id = '{$d['mhsA']['id']}'");
        $ani = $this->sebagai($d['mhsA']);
        $this->assertSame(404, $ani->get("{$a}/tugas/{$bersama}")->status);
        $this->assertSame(404, $ani->get("{$a}/tugas/{$bersama}/kiriman/1/berkas/1")->status);
        $r = $ajarA->get("{$a}/tugas/{$bersama}");
        $this->assertStringContainsString('Mahasiswa Ani', $r->body);
        $this->assertStringContainsString('data-mantan', $r->body);
        $this->assertStringContainsString('ISI-KIRIMAN-ANI', $ajarA->get("{$a}/tugas/{$bersama}/mahasiswa/{$d['mhsA']['id']}/kiriman/1/berkas/1")->body);
    }

    /**
     * K5 — pengumuman untuk satu kelas tidak terlihat oleh kelas lain mana pun: di alamatnya
     * (halaman, sunting, status, lampiran, pembaca), di daftar, di lencana, dan di hitungan
     * "X dari Y". Pengumuman kelas lain dijawab sama dengan pengumuman yang tidak ada.
     */
    public function testPengumumanKelasLainTidakTerlihatDiAlamatDaftarLencanaDanHitungan(): void
    {
        $d = $this->duniaBerisi();
        $x = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $y = "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}";
        $a = "/kelas/{$d['kelasXA']}";
        $b = "/kelas/{$d['kelasXB']}";
        $c = "/kelas/{$d['kelasYA']}";
        $ampuX = $this->sebagai($d['pengampuX']);
        $ampuY = $this->sebagai($d['pengampuY']);
        $buat  = fn (Http $ampu, string $dasar, string $tanda, string $pertemuan = ''): int => $this->buatPengumuman(
            $ampu,
            $dasar,
            ['judul' => "Rahasia pengumuman {$tanda}", 'isi' => "BOCOR-ISI-{$tanda}", 'pertemuan' => $pertemuan],
            true,
            ["berkasrahasia-{$tanda}.pdf", self::pdf("BOCOR-LAMPIRAN-{$tanda}")],
        );
        $milik = [
            'pengumuman kelas XB'     => [$b, $buat($ampuX, $b, 'XB')],
            'pengumuman pertemuan XB' => [$b, $buat($ampuX, $b, 'XBP', '3')],
            'pengumuman kelas YA'     => [$c, $buat($ampuY, $c, 'YA')],
            'pengumuman matkul Y'     => [$y, $buat($ampuY, $y, 'Y')],
        ];
        $tidakAda = 99999999;
        $rute     = static fn (string $dasar, int $id): array => [
            ['GET', "{$dasar}/pengumuman/{$id}", []],
            ['POST', "{$dasar}/pengumuman/{$id}", ['judul' => 'Curian', 'isi' => 'Curian', 'pertemuan' => '']],
            ['POST', "{$dasar}/pengumuman/{$id}/status", ['tindakan' => 'arsipkan']],
            ['POST', "{$dasar}/pengumuman/{$id}/lampiran", []],
            ['POST', "{$dasar}/pengumuman/{$id}/lampiran/1/lepas", []],
            ['GET', "{$dasar}/pengumuman/{$id}/lampiran/1", []],
            ['GET', "{$dasar}/pengumuman/{$id}/pembaca", []],
        ];
        $bocor  = ['BOCOR-', 'Rahasia pengumuman', 'berkasrahasia-', 'Mahasiswa Budi', 'Mahasiswa Yudi', 'UJY201'];
        $pelaku = [
            'pengajar A'  => [$this->sebagai($d['pengajarA']), false],
            'mahasiswa A' => [$this->sebagai($d['mhsA']), true],
            'dosen luar'  => [$this->sebagai($d['dosenLuar']), false],
        ];
        $sebelum = $this->sidik();
        foreach ($pelaku as $siapa => [$http, $mahasiswa]) {
            $r = $http->get("{$a}/pengumuman/{$tidakAda}");
            $this->assertSame(404, $r->status, $siapa);
            $acuan = self::inti($r->body, "{$a}/pengumuman/{$tidakAda}");
            $this->assertGreaterThan(100, strlen($acuan));

            foreach ($milik as $apa => [$dasarAsli, $id]) {
                foreach (array_unique([$a, $dasarAsli, $x, $y]) as $dasar) {
                    foreach ($rute($dasar, $id) as [$metode, $jalur, $isian]) {
                        $r        = $this->minta($http, $metode, $jalur, $isian);
                        $ekor     = substr($jalur, strlen("{$dasar}/pengumuman/{$id}"));
                        $diMatkul = str_starts_with($jalur, '/mata-kuliah/');
                        // Rute yang juga untuk mahasiswa: pengumuman kelas dan lampirannya.
                        $untukMhs = ! $diMatkul && $metode === 'GET' && in_array($ekor, ['', '/lampiran/1'], true);
                        if ($diMatkul && $ekor === '/pembaca') {
                            $harap = 404; // bukan rute
                        } elseif ($mahasiswa) {
                            $harap = $untukMhs ? 404 : 403; // rute staf: 403 oleh filter, apa pun id-nya
                        } else {
                            $harap = 404;
                        }
                        $this->assertSame($harap, $r->status, "{$siapa}, {$apa}: {$metode} {$jalur}");
                        $this->assertNull($r->header('Location'), "{$siapa}: {$jalur}");
                        $this->assertNull($r->header('Content-Disposition'), "{$siapa}: {$jalur}");
                        foreach ($bocor as $kata) {
                            $this->assertStringNotContainsString($kata, $r->body, "{$siapa}, {$apa}: {$metode} {$jalur} membocorkan {$kata}");
                        }
                        if ($r->status === 404 && $metode === 'GET' && $ekor === '' && ! $diMatkul) {
                            $this->assertSame($acuan, self::inti($r->body, $jalur), "{$siapa}, {$apa}: 'bukan hak Anda' dijawab berbeda dari 'tidak ada'");
                        }
                    }
                }
            }
            // Daftar, beranda, halaman kelas dan ekspor data sendiri: tidak satu pun memuat milik kelas lain.
            foreach (["{$a}/pengumuman", '/beranda', $a, '/data-saya'] as $jalur) {
                $r = $http->get($jalur);
                foreach ($bocor as $kata) {
                    $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: {$jalur} membocorkan {$kata}");
                }
                $this->assertStringNotContainsString('data-lencana-pengumuman', $r->body, "{$siapa}: {$jalur} menampilkan lencana untuk pengumuman kelas lain");
                $this->assertStringNotContainsString('data-lencana-kelas-pengumuman', $r->body, "{$siapa}: {$jalur}");
            }
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas mengubah data — termasuk catatan baca');
        // Ekspor data sendiri (menulis satu baris audit data.diekspor, karena itu sesudah sidik).
        foreach ($pelaku as $siapa => [$http]) {
            $r = $this->kirim($http, '/data-saya/unduh');
            $this->assertSame(200, $r->status, $siapa);
            foreach ($bocor as $kata) {
                $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: ekspor membocorkan {$kata}");
            }
        }
        $this->assertSame(0, (int) $this->db->query('SELECT COUNT(*) AS n FROM pengumuman_baca')->fetch_assoc()['n']);

        // Lencana: Budi (XB) punya dua pengumuman kelasnya; Ani (XA) tidak punya apa pun.
        $ani  = $this->sebagai($d['mhsA']);
        $budi = $this->sebagai($d['mhsB']);
        $this->assertStringContainsString('data-lencana-pengumuman="2"', $budi->get('/beranda')->body);
        $this->assertStringContainsString('data-pengumuman-kosong', $ani->get("{$a}/pengumuman")->body);

        // Satu pengumuman mata kuliah X sampai ke XA dan XB — tetapi hitungan pembacanya per kelas.
        $umum = $this->buatPengumuman($ampuX, $x, ['judul' => 'Umum X', 'isi' => 'Untuk semua kelas X.'], true);
        $this->assertStringContainsString('data-lencana-pengumuman="1"', $ani->get('/beranda')->body);
        $this->assertStringContainsString('data-lencana-pengumuman="3"', $budi->get('/beranda')->body);
        $this->assertSame(200, $budi->get("{$b}/pengumuman/{$umum}")->status);
        $this->assertSame(404, $budi->get("{$a}/pengumuman/{$umum}")->status, 'pengumuman bersama lewat alamat kelas lain');
        $this->assertSame(404, $this->sebagai($d['mhsY'])->get("{$c}/pengumuman/{$umum}")->status, 'pengumuman mata kuliah X dari kelas mata kuliah Y');
        $this->assertStringContainsString('data-lencana-pengumuman="2"', $budi->get('/beranda')->body, 'Budi sudah membaca satu');
        $this->assertStringContainsString('data-lencana-pengumuman="1"', $ani->get('/beranda')->body, 'bacaan Budi tidak mengurangi lencana Ani');

        $ajarA = $this->sebagai($d['pengajarA']);
        $r     = $ajarA->get("{$a}/pengumuman/{$umum}/pembaca");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('0 dari 1 mahasiswa', $r->body, 'bacaan Budi (XB) tidak terhitung di kelas XA');
        $this->assertStringContainsString('Mahasiswa Ani', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Budi', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Mundur', $r->body, 'yang tidak aktif tidak dihitung');
        $r = $ajarA->get("{$a}/pengumuman");
        $this->assertStringContainsString('0 dari 1 mahasiswa', $r->body);
        $this->assertStringNotContainsString('Rahasia pengumuman', $r->body);
        // Halaman mata kuliah bagi pengajar A: hanya hitungan kelasnya sendiri, tanpa kelas XB.
        $r = $ajarA->get("{$x}/pengumuman/{$umum}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-pembaca-kelas="' . $d['kelasXA'] . '"', $r->body);
        $this->assertStringNotContainsString('data-pembaca-kelas="' . $d['kelasXB'] . '"', $r->body);
        $this->assertStringContainsString('data-hanya-baca', $r->body);
        $this->assertSame(404, $ajarA->get("{$b}/pengumuman/{$umum}/pembaca")->status);
        $this->assertSame(403, $this->kirim($ajarA, "{$x}/pengumuman/{$umum}", ['judul' => 'Curian', 'isi' => 'Curian'])->status, 'pengajar tidak mengubah pengumuman mata kuliah');
        $this->assertSame(403, $this->kirim($ajarA, "{$a}/pengumuman/{$umum}/status", ['tindakan' => 'arsipkan'])->status, 'juga tidak lewat alamat kelasnya');
        $this->assertSame(403, $this->kirim($ajarA, "{$x}/pengumuman", ['judul' => 'Curian', 'isi' => 'Curian'])->status);
        // Pengampu melihat kedua kelasnya, masing-masing dengan hitungannya sendiri.
        $r = $ampuX->get("{$b}/pengumuman/{$umum}/pembaca");
        $this->assertStringContainsString('1 dari 1 mahasiswa', $r->body);
        $this->assertStringContainsString('Mahasiswa Budi', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Ani', $r->body);

        // Mahasiswa yang dipindah: pengumuman kelas lamanya hilang baginya pada permintaan berikutnya,
        // pengumuman kelas barunya belum dibaca, dan catatan bacanya yang lama tetap ada.
        $xb = $milik['pengumuman kelas XB'][1];
        $this->assertSame(200, $budi->get("{$b}/pengumuman/{$xb}")->status);
        $this->assertSame(200, $budi->get("{$b}/pengumuman/{$xb}/lampiran/1")->status);
        $kelasA = $this->buatPengumuman($ampuX, $a, ['judul' => 'Khusus XA', 'isi' => 'Hanya XA.'], true);
        $this->roster->query("UPDATE enrollments SET class_id = {$d['kelasXA']} WHERE user_id = '{$d['mhsB']['id']}'");
        $this->assertSame(404, $budi->get("{$b}/pengumuman/{$xb}")->status);
        $this->assertSame(404, $budi->get("{$b}/pengumuman/{$xb}/lampiran/1")->status);
        $this->assertSame(404, $budi->get("{$b}/pengumuman")->status);
        $this->assertSame(404, $budi->get("{$a}/pengumuman/{$xb}")->status, 'pengumuman kelas lama lewat alamat kelas baru');
        $r = $budi->get('/beranda');
        $this->assertStringContainsString('data-lencana-pengumuman="1"', $r->body, 'hanya "Khusus XA": pengumuman mata kuliah sudah dibacanya, milik XB tidak dihitung');
        $this->assertStringNotContainsString('Rahasia pengumuman', $budi->get("{$a}/pengumuman")->body);
        $this->assertSame(200, $budi->get("{$a}/pengumuman/{$kelasA}")->status);
        $this->assertStringNotContainsString('data-lencana-pengumuman', $budi->get('/beranda')->body);
        $this->assertSame(1, (int) $this->db->query("SELECT COUNT(*) AS n FROM pengumuman_baca WHERE pengumuman_id = {$xb} AND user_id = '{$d['mhsB']['id']}'")->fetch_assoc()['n'], 'catatan baca lama tidak dihapus');
        // Di kelas lamanya ia tidak lagi dihitung; di kelas barunya ia dihitung.
        $this->assertStringContainsString('0 dari 0 mahasiswa', $ampuX->get("{$b}/pengumuman/{$xb}/pembaca")->body);
        $this->assertStringContainsString('1 dari 2 mahasiswa', $ampuX->get("{$a}/pengumuman/{$kelasA}/pembaca")->body);
    }

    /**
     * K4b: set, kelompok, kiriman kelompok dan nilai kelas lain tidak terjangkau lewat alamat mana
     * pun — dijawab sama dengan id yang tidak ada — dan tidak ada yang berubah.
     */
    public function testKelompokKelasLainDijawabSepertiTidakAdaDiSetiapRute(): void
    {
        $d = $this->duniaBerisi();
        $a = "/kelas/{$d['kelasXA']}";
        $b = "/kelas/{$d['kelasXB']}";
        $c = "/kelas/{$d['kelasYA']}";
        $ampuX = $this->sebagai($d['pengampuX']);
        $ampuY = $this->sebagai($d['pengampuY']);

        // Kelas XB dan YA: set "Rahasia set …" dengan satu kelompok berisi mahasiswanya, dan tugas
        // kelompok dengan kiriman berberkas serta nilai berberkas umpan balik.
        $milik = [];
        foreach (['XB' => [$ampuX, $b, $d['kelasXB'], $d['mhsB']], 'YA' => [$ampuY, $c, $d['kelasYA'], $d['mhsY']]] as $tanda => [$ampu, $dasar, $kelas, $mhs]) {
            $set = $this->buatSet($ampu, $kelas, "Rahasia set {$tanda}");
            $this->assertSame(303, $this->kirim($ampu, "{$dasar}/kelompok/{$set}/grup", ['jumlah' => '1'])->status);
            $grup = (int) $this->db->query("SELECT id FROM kelompok WHERE set_id = {$set}")->fetch_assoc()['id'];
            $this->assertSame(303, $this->kirim($ampu, "{$dasar}/kelompok/{$set}/grup/{$grup}", ['nama' => "Rahasia tim {$tanda}"])->status);
            $this->assertSame(303, $this->kirim($ampu, "{$dasar}/kelompok/{$set}/anggota", ['user' => (string) $mhs['id'], 'grup' => (string) $grup])->status);
            [$t, $j] = self::wib('+2 day');
            $this->assertSame(303, $this->kirim($ampu, "{$dasar}/kelompok/{$set}/pendaftaran", ['tindakan' => 'buka', 'tanggal' => $t, 'jam' => $j])->status);
            $tugas = $this->buatTugas($ampu, $dasar, ['judul' => "Rahasia tugas kelompok {$tanda}", 'mode' => 'KELOMPOK'], true);
            $this->bukaTugas($tugas, $kelas, '-1 day', '+1 day', null, $set);
            $this->assertSame(303, $this->unggahBanyak($this->sebagai($mhs), "{$dasar}/tugas/{$tugas}/kiriman", ['teks' => "BOCOR-KIRIMAN-{$tanda}"], [["berkasrahasia-{$tanda}.pdf", self::pdf("BOCOR-BERKAS-{$tanda}")]])->status);
            $this->assertSame(303, $this->unggah($ampu, "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/nilai", ['skor' => '77', 'umpan_balik' => "BOCOR-UMPAN-{$tanda}"], "umpanrahasia-{$tanda}.pdf", self::pdf("BOCOR-UMPAN-BERKAS-{$tanda}"))->status);
            $milik[$tanda] = [$dasar, $set, $grup, $tugas];
        }
        // Kelas XA sendiri: satu set dengan satu kelompok, dan satu tugas kelompok yang memakainya.
        $ajarA = $this->sebagai($d['pengajarA']);
        $setA  = $this->buatSet($ajarA, $d['kelasXA'], 'Set A');
        $this->assertSame(303, $this->kirim($ajarA, "{$a}/kelompok/{$setA}/grup", ['jumlah' => '1'])->status);
        $grupA  = (int) $this->db->query("SELECT id FROM kelompok WHERE set_id = {$setA}")->fetch_assoc()['id'];
        $tugasA = $this->buatTugas($ajarA, $a, ['judul' => 'Tugas kelompok A', 'mode' => 'KELOMPOK'], true);
        $this->bukaTugas($tugasA, $d['kelasXA'], '-1 day', '+1 day', null, $setA);
        [$tp, $jp] = self::wib('+2 day');

        $ruteSet = static fn (string $dasar, int $set, int $grup, string $user): array => [
            ['GET', "{$dasar}/kelompok/{$set}", [], true],
            ['POST', "{$dasar}/kelompok/{$set}", ['nama' => 'Curian'], false],
            ['POST', "{$dasar}/kelompok/{$set}/pendaftaran", ['tindakan' => 'tutup'], false],
            ['POST', "{$dasar}/kelompok/{$set}/grup", ['jumlah' => '1'], false],
            ['POST', "{$dasar}/kelompok/{$set}/acak", ['cara' => 'baru', 'ukuran' => '2'], false],
            ['POST', "{$dasar}/kelompok/{$set}/anggota", ['user' => $user, 'grup' => (string) $grup], false],
            ['POST', "{$dasar}/kelompok/{$set}/grup/{$grup}", ['nama' => 'Curian'], false],
            ['POST', "{$dasar}/kelompok/{$set}/grup/{$grup}/ketua", ['user' => $user], false],
            ['POST', "{$dasar}/kelompok/{$set}/buat", ['nama' => 'Curian'], true],
            ['POST', "{$dasar}/kelompok/{$set}/gabung", ['grup' => (string) $grup], true],
            ['POST', "{$dasar}/kelompok/{$set}/keluar", [], true],
            ['POST', "{$dasar}/kelompok/{$set}/ketua", ['user' => $user], true],
        ];
        $ruteTugas = static fn (string $dasar, int $tugas, int $grup, string $user): array => [
            ['GET', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}", [], false],
            ['POST', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/nilai", ['skor' => '1', 'umpan_balik' => 'Curian'], false],
            ['POST', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/penyesuaian", ['user' => $user, 'skor' => '1', 'alasan' => 'Curian'], false],
            ['POST', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/perpanjangan", ['tanggal' => $tp, 'jam' => $jp, 'alasan' => 'Curian'], false],
            ['GET', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/kiriman/1/berkas/1", [], false],
            ['GET', "{$dasar}/tugas/{$tugas}/kelompok/{$grup}/umpan-balik", [], false],
            ['GET', "{$dasar}/tugas/{$tugas}/kiriman/1/berkas/1", [], true],
            ['GET', "{$dasar}/tugas/{$tugas}/umpan-balik", [], true],
        ];
        $bocor  = ['BOCOR-', 'Rahasia set', 'Rahasia tim', 'Rahasia tugas kelompok', 'berkasrahasia-', 'umpanrahasia-', 'Mahasiswa Budi', 'Mahasiswa Yudi'];
        $pelaku = [
            'pengajar A'  => [$this->sebagai($d['pengajarA']), false],
            'mahasiswa A' => [$this->sebagai($d['mhsA']), true],
            'dosen luar'  => [$this->sebagai($d['dosenLuar']), false],
        ];
        $tidakAda = 99999999;
        $sebelum  = $this->sidik();
        foreach ($pelaku as $siapa => [$http, $mahasiswa]) {
            $r = $http->get("{$a}/kelompok/{$tidakAda}");
            $this->assertSame(404, $r->status, $siapa);
            $acuan = self::inti($r->body, "{$a}/kelompok/{$tidakAda}");
            $this->assertGreaterThan(100, strlen($acuan));

            foreach ($milik as $tanda => [$dasarAsli, $set, $grup, $tugas]) {
                $korban = (string) ($tanda === 'XB' ? $d['mhsB']['id'] : $d['mhsY']['id']);
                $daftar = array_merge(
                    // id set dan kelompok kelas lain di bawah kelas sendiri, dan di bawah kelas pemiliknya;
                    $ruteSet($a, $set, $grup, $korban),
                    $ruteSet($dasarAsli, $set, $grup, $korban),
                    // kelompok kelas lain di dalam set SENDIRI;
                    $ruteSet($a, $setA, $grup, $korban),
                    // tugas kelas lain; tugas sendiri dengan kelompok kelas lain; dan di bawah kelas pemiliknya.
                    $ruteTugas($a, $tugas, $grup, $korban),
                    $ruteTugas($a, $tugasA, $grup, $korban),
                    $ruteTugas($dasarAsli, $tugas, $grup, $korban),
                );
                foreach ($daftar as [$metode, $jalur, $isian, $untukMhs]) {
                    // Di dalam set sendiri, rute yang tidak menyebut kelompok asing memang sah: dilewati.
                    $setSendiri = str_starts_with($jalur, "{$a}/kelompok/{$setA}");
                    if ($setSendiri && ! str_contains($jalur, "/grup/{$grup}") && ! str_ends_with($jalur, '/anggota') && ! str_ends_with($jalur, '/gabung')) {
                        continue;
                    }
                    if ($mahasiswa) {
                        $harap = $untukMhs ? 404 : 403;                 // rute staf: 403 oleh filter, apa pun id-nya
                    } else {
                        $harap = $untukMhs && $metode !== 'GET' ? 403 : 404; // rute mahasiswa-saja: 403 oleh filter
                        if ($untukMhs && str_contains($jalur, '/tugas/')) {
                            $harap = 403;
                        }
                    }
                    // Mahasiswa A di set sendiri yang tertutup: bergabung ke kelompok asing ditolak 403 (terkunci) sebelum id-nya dilihat.
                    if ($mahasiswa && $setSendiri && str_ends_with($jalur, '/gabung')) {
                        $harap = 403;
                    }
                    $r = $this->minta($http, $metode, $jalur, $isian);
                    $this->assertSame($harap, $r->status, "{$siapa}, {$tanda}: {$metode} {$jalur}");
                    $this->assertNull($r->header('Location'), "{$siapa}: {$jalur}");
                    $this->assertNull($r->header('Content-Disposition'), "{$siapa}: {$jalur}");
                    foreach ($bocor as $kata) {
                        $this->assertStringNotContainsString($kata, $r->body, "{$siapa}, {$tanda}: {$metode} {$jalur} membocorkan {$kata}");
                    }
                    if ($r->status === 404 && $metode === 'GET' && str_ends_with($jalur, "/kelompok/{$set}")) {
                        $this->assertSame($acuan, self::inti($r->body, $jalur), "{$siapa}, {$tanda}: 'bukan hak Anda' dijawab berbeda dari 'tidak ada'");
                    }
                }
            }
            // Daftar set, halaman kelas, tugas sendiri dan beranda: tidak memuat milik kelas lain.
            foreach (["{$a}/kelompok", "{$a}/kelompok/{$setA}", "{$a}/tugas/{$tugasA}", $a, '/beranda'] as $jalur) {
                $r = $http->get($jalur);
                foreach ($bocor as $kata) {
                    $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: {$jalur} membocorkan {$kata}");
                }
            }
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas mengubah data kelompok');
    }

    /**
     * K6 — presensi kelas lain (lembar, baris, riwayat, rekap, ekspor) dijawab seperti yang tidak
     * ada di SETIAP rute, bagi pengajar kelas lain, mahasiswa kelas lain dan dosen tanpa kelas;
     * begitu pula id mahasiswa kelas lain di bawah kelas sendiri. Tidak ada yang bocor dan tidak
     * ada yang berubah.
     */
    public function testPresensiKelasLainDijawabSepertiTidakAdaDiSetiapRute(): void
    {
        $d     = $this->duniaBerisi();
        $a     = "/kelas/{$d['kelasXA']}";
        $ampuX = $this->sebagai($d['pengampuX']);
        $ampuY = $this->sebagai($d['pengampuY']);
        $hari  = self::wib('now')[0];

        // Kelas XB dan YA: lembar pertemuan 2 dengan status dan keterangan mahasiswanya.
        $milik = ['XB' => [$ampuX, $d['kelasXB'], (string) $d['mhsB']['id']], 'YA' => [$ampuY, $d['kelasYA'], (string) $d['mhsY']['id']]];
        foreach ($milik as $tanda => [$ampu, $kelas, $korban]) {
            $this->bukaLembar($ampu, $kelas, 2);
            $this->assertSame(303, $this->isiPresensi($ampu, $kelas, 2, $korban, 'IZIN', "BOCOR-KET-{$tanda}")->status);
            $this->assertSame(303, $this->isiPresensi($ampu, $kelas, 2, $korban, 'ALPA', "BOCOR-KOREKSI-{$tanda}")->status);
        }
        // Kelas XA sendiri: lembar pertemuan 2 dibuka pengajarnya.
        $ajarA = $this->sebagai($d['pengajarA']);
        $this->bukaLembar($ajarA, $d['kelasXA'], 2);
        $this->assertSame(303, $this->isiPresensi($ajarA, $d['kelasXA'], 2, (string) $d['mhsA']['id'], 'HADIR')->status);

        // [metode, jalur, isian, terbuka bagi mahasiswa kelasnya]
        $rute = static fn (string $dasar, string $korban): array => [
            ['GET', "{$dasar}/presensi", [], true],
            ['GET', "{$dasar}/presensi/2", [], false],
            ['POST', "{$dasar}/presensi/2", ['tanggal' => $hari], false],
            ['POST', "{$dasar}/presensi/3", ['tanggal' => $hari], false],
            ['POST', "{$dasar}/presensi/2/semua-hadir", [], false],
            ['POST', "{$dasar}/presensi/2/mahasiswa/{$korban}", ['status' => 'HADIR', 'keterangan' => 'Curian'], false],
            ['POST', "{$dasar}/presensi/2/tanggal", ['tanggal' => $hari], false],
            ['GET', "{$dasar}/presensi/2/riwayat", [], false],
            ['GET', "{$dasar}/presensi/mahasiswa/{$korban}", [], false],
            ['POST', "{$dasar}/presensi/csv", [], false],
        ];
        $bocor  = ['BOCOR-', 'Mahasiswa Budi', 'Mahasiswa Yudi', 'Curian'];
        $pelaku = [
            'pengajar A'  => [$this->sebagai($d['pengajarA']), false],
            'mahasiswa A' => [$this->sebagai($d['mhsA']), true],
            'dosen luar'  => [$this->sebagai($d['dosenLuar']), false],
        ];
        $tidakAda = 99999999;
        $sebelum  = $this->sidik();
        foreach ($pelaku as $siapa => [$http, $mahasiswa]) {
            $r = $http->get("/kelas/{$tidakAda}/presensi");
            $this->assertSame(404, $r->status, $siapa);
            $acuan = self::inti($r->body, "/kelas/{$tidakAda}/presensi");
            $this->assertGreaterThan(100, strlen($acuan));

            foreach ($milik as $tanda => [, $kelas, $korban]) {
                foreach ($rute("/kelas/{$kelas}", $korban) as [$metode, $jalur, $isian, $untukMhs]) {
                    // Mahasiswa pada rute staf: 403 oleh filter, apa pun id-nya. Selain itu: 404.
                    $harap = $mahasiswa && ! $untukMhs ? 403 : 404;
                    $r     = $this->minta($http, $metode, $jalur, $isian);
                    $this->assertSame($harap, $r->status, "{$siapa}, {$tanda}: {$metode} {$jalur}");
                    $this->assertNull($r->header('Location'), "{$siapa}: {$jalur}");
                    $this->assertNull($r->header('Content-Disposition'), "{$siapa}: {$jalur}");
                    foreach ($bocor as $kata) {
                        $this->assertStringNotContainsString($kata, $r->body, "{$siapa}, {$tanda}: {$metode} {$jalur} membocorkan {$kata}");
                    }
                    if ($r->status === 404 && $metode === 'GET') {
                        $this->assertSame($acuan, self::inti($r->body, $jalur), "{$siapa}, {$tanda}: 'bukan hak Anda' dijawab berbeda dari 'tidak ada'");
                    }
                }
                // id mahasiswa kelas lain di bawah kelas SENDIRI: bukan mahasiswa kelas ini.
                foreach ([['POST', "{$a}/presensi/2/mahasiswa/{$korban}", ['status' => 'HADIR']], ['GET', "{$a}/presensi/mahasiswa/{$korban}", []]] as [$metode, $jalur, $isian]) {
                    $r = $this->minta($http, $metode, $jalur, $isian);
                    $this->assertSame($mahasiswa ? 403 : 404, $r->status, "{$siapa}, {$tanda}: {$metode} {$jalur}");
                    foreach ($bocor as $kata) {
                        $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: {$jalur} membocorkan {$kata}");
                    }
                }
            }
            // Ambang mata kuliah Y: bukan mata kuliah mereka.
            $r = $this->kirim($http, "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}/ambang", ['ambang' => '50']);
            $this->assertSame($mahasiswa ? 403 : 404, $r->status, "{$siapa}: ambang mata kuliah Y");
            // Halaman sendiri dan beranda tidak memuat milik kelas lain.
            foreach (["{$a}/presensi", $a, '/beranda', '/data-saya'] as $jalur) {
                $r = $http->get($jalur);
                foreach ($bocor as $kata) {
                    $this->assertStringNotContainsString($kata, $r->body, "{$siapa}: {$jalur} membocorkan {$kata}");
                }
            }
        }
        $this->assertSame($sebelum, $this->sidik(), 'permintaan lintas kelas mengubah data presensi');

        // Pengajar B pada kelas XA: sama. Pengajar A pada ambang mata kuliahnya sendiri: terlihat, tidak boleh (403).
        $ajarB = $this->sebagai($d['pengajarB']);
        $this->assertSame(404, $ajarB->get("{$a}/presensi/2")->status);
        $this->assertSame(404, $this->isiPresensi($ajarB, $d['kelasXA'], 2, (string) $d['mhsA']['id'], 'ALPA')->status);
        $this->assertSame(403, $this->kirim($ajarA, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}/ambang", ['ambang' => '50'])->status);
        $this->assertSame($sebelum, $this->sidik());
        // Yang berhak tetap sampai: pengajar A pada kelasnya, pengampu X pada kedua kelasnya.
        $this->assertSame(200, $ajarA->get("{$a}/presensi/2")->status);
        $r = $ampuX->get("/kelas/{$d['kelasXB']}/presensi/2/riwayat");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('BOCOR-KOREKSI-XB', $r->body);
    }
}
