<?php

declare(strict_types=1);

namespace Tests\Struktur;

use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Menyalin isi mata kuliah dari tahun akademik sebelumnya (SPEC-LOKAKELAS.md §5.3).
 *
 * Roster produksi baru punya SATU tahun akademik, jadi di produksi salinan belum bisa dicoba.
 * Tes inilah buktinya: roster_test berisi beberapa tahun (ditulis sebagai auth_app), dan
 * salinan dijalankan lewat HTTP sungguhan terhadap MySQL sungguhan.
 */
final class SalinTest extends KelasCase
{
    /**
     * Sidik baris satu mata kuliah-tahun: untuk membuktikan sumber tidak berubah.
     */
    private function sidikMatkulTahun(int $matkul, int $tahun): string
    {
        return json_encode([
            $this->db->query("SELECT * FROM matkul_tahun WHERE course_id = {$matkul} AND academic_year_id = {$tahun}")->fetch_all(MYSQLI_ASSOC),
            $this->db->query("SELECT * FROM pertemuan WHERE course_id = {$matkul} AND academic_year_id = {$tahun} ORDER BY nomor")->fetch_all(MYSQLI_ASSOC),
            $this->db->query("SELECT j.* FROM jadwal_pertemuan j JOIN pertemuan p ON p.id = j.pertemuan_id WHERE p.course_id = {$matkul} AND p.academic_year_id = {$tahun} ORDER BY j.id")->fetch_all(MYSQLI_ASSOC),
        ]);
    }

    /**
     * @return list<array{0: string, 1: string, 2: string}> [nomor, jenis, judul]
     */
    private function isi(int $matkul, int $tahun): array
    {
        return array_map(
            static fn (array $b): array => [(string) $b['nomor'], (string) $b['jenis'], (string) $b['judul']],
            $this->db->query("SELECT nomor, jenis, judul FROM pertemuan WHERE course_id = {$matkul} AND academic_year_id = {$tahun} ORDER BY nomor")->fetch_all(MYSQLI_ASSOC),
        );
    }

    public function testSalinKeTahunBaruMenyalinPertemuanTanpaJadwalDanSumberTidakBerubah(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        // Sumbernya punya jadwal kelas: jadwal TIDAK ikut disalin.
        $p3 = $this->db->query("SELECT id FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahunLama']} AND nomor = 3")->fetch_assoc()['id'];
        $this->db->query("INSERT INTO jadwal_pertemuan (pertemuan_id, class_id, mulai, selesai, ruang, diubah_oleh, diubah_pada) VALUES ({$p3}, {$d['kelasXLama']}, '2026-03-02 01:00:00', '2026-03-02 02:40:00', 'Lab lama', 'tes', UTC_TIMESTAMP())");
        $sumber = $this->sidikMatkulTahun($d['matkulX'], $d['tahunLama']);
        $roster = $this->sidikRoster();

        $http = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $r    = $http->get($mt);
        $this->assertStringContainsString('data-belum-disiapkan', $r->body);
        $this->assertStringContainsString('data-ke-salin', $r->body);

        // Pratinjau: tidak mengubah apa pun, menampilkan isi tahun asal.
        $sebelum = $this->sidik();
        $r       = $http->get("{$mt}/salin");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('2025/2026 Genap', $r->body);
        $this->assertStringContainsString('Lama 3', $r->body);
        $this->assertStringContainsString('data-salin-jalankan', $r->body);
        $this->assertStringNotContainsString('data-salin-timpa', $r->body);
        $this->assertStringNotContainsString('Lab lama', $r->body);
        $this->assertSame($sebelum, $this->sidik());

        $r = $this->kirim($http, "{$mt}/salin", ['dari' => (string) $d['tahunLama']]);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith("{$mt}?pesan=disalin", (string) $r->header('Location'));

        // Nomor, jenis dan judul sama dengan sumber (yang jenisnya TIDAK bawaan: 7 UTS, 15 UAS).
        $this->assertSame($this->isi($d['matkulX'], $d['tahunLama']), $this->isi($d['matkulX'], $d['tahun']));
        $this->assertSame('UTS', $this->isi($d['matkulX'], $d['tahun'])[6][1]);
        $this->assertSame('BIASA', $this->isi($d['matkulX'], $d['tahun'])[7][1]);
        $mtBaris = $this->db->query("SELECT * FROM matkul_tahun WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahun']}")->fetch_assoc();
        $this->assertSame((string) $d['tahunLama'], (string) $mtBaris['asal_academic_year_id']);
        $this->assertSame($d['pengampuX']['id'], $mtBaris['disiapkan_oleh']);
        // Tidak ada jadwal yang ikut; sumber dan roster tidak berubah.
        $this->assertSame('1', $this->db->query('SELECT COUNT(*) AS n FROM jadwal_pertemuan')->fetch_assoc()['n']);
        $this->assertSame($sumber, $this->sidikMatkulTahun($d['matkulX'], $d['tahunLama']));
        $this->assertSame($roster, $this->sidikRoster());
        $this->assertStringContainsString('data-belum-dijadwalkan', $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}")->body);

        // Diaudit, dengan tahun asal dan isi yang disalin.
        $audit = $this->audit('matkul.disalin');
        $this->assertCount(1, $audit);
        $this->assertSame($d['pengampuX']['id'], $audit[0]['pelaku_id']);
        $this->assertNull($audit[0]['sebelum']);
        $this->assertSame($d['tahunLama'], $audit[0]['sesudah']['asal']);
        $this->assertCount(16, $audit[0]['sesudah']['pertemuan']);
        $this->assertEquals(['nomor' => 3, 'jenis' => 'BIASA', 'judul' => 'Lama 3'], $audit[0]['sesudah']['pertemuan'][2]);
        // Salinan adalah baris baru, bukan penunjuk: mengubah tujuan tidak mengubah sumber.
        $this->kirim($http, "{$mt}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => 'Baru 3']);
        $this->assertSame($sumber, $this->sidikMatkulTahun($d['matkulX'], $d['tahunLama']));
    }

    public function testSalinKeTujuanYangSudahDisiapkanMenimpaDanMencatatNilaiLama(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $http = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->kirim($http, "{$mt}/siapkan");
        $this->kirim($http, "{$mt}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => 'Ketikan sendiri']);
        $this->kirim($http, "/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Lab 2']);

        $r = $http->get("{$mt}/salin");
        $this->assertStringContainsString('data-salin-timpa', $r->body);
        $this->assertSame(303, $this->kirim($http, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);

        $this->assertSame($this->isi($d['matkulX'], $d['tahunLama']), $this->isi($d['matkulX'], $d['tahun']));
        $this->assertSame('32', $this->db->query('SELECT COUNT(*) AS n FROM pertemuan')->fetch_assoc()['n'], 'salinan tidak boleh menggandakan pertemuan');
        // Jadwal kelas tahun ini tetap pada pertemuan yang sama.
        $this->assertStringContainsString('07-12-2026, 08:00–09:40 WIB', $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}")->body);
        $audit = $this->audit('matkul.disalin');
        $this->assertCount(1, $audit);
        $this->assertNull($audit[0]['sebelum']['asal']);
        $this->assertEquals(['nomor' => 3, 'jenis' => 'BIASA', 'judul' => 'Ketikan sendiri'], $audit[0]['sebelum']['pertemuan'][2]);
        $this->assertEquals(['nomor' => 8, 'jenis' => 'UTS', 'judul' => ''], $audit[0]['sebelum']['pertemuan'][7]);
    }

    public function testSumberHarusTahunLebihAwalYangBerisiMataKuliahYangSama(): void
    {
        $d = $this->dunia();
        // Mata kuliah Y berisi di tahun lama; X TIDAK. Tahun depan berisi X, tetapi bukan "sebelumnya".
        $this->isiLangsung($d['matkulY'], $d['tahunLama'], 'Milik Y');
        $this->isiLangsung($d['matkulX'], $d['tahunDepan'], 'Tahun depan');
        $http = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";

        $r = $http->get("{$mt}/salin");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-tanpa-sumber', $r->body);
        $this->assertStringNotContainsString('Milik Y', $r->body);
        $this->assertStringNotContainsString('Tahun depan', $r->body);
        $this->assertStringNotContainsString('data-salin-jalankan', $r->body);

        $sebelum = $this->sidik();
        // Tahun lama (X kosong di sana), tahun depan, tahun itu sendiri, tahun yang tidak ada, bukan angka.
        foreach ([(string) $d['tahunLama'], (string) $d['tahunDepan'], (string) $d['tahun'], '99999999', 'abc', ''] as $dari) {
            $r = $this->kirim($http, "{$mt}/salin", ['dari' => $dari]);
            $this->assertSame(422, $r->status, "dari={$dari}");
            $this->assertStringNotContainsString('Milik Y', $r->body);
        }
        $this->assertSame($sebelum, $this->sidik());
        $this->assertSame([], $this->isi($d['matkulX'], $d['tahun']));
    }

    public function testBeberapaTahunSumberDanBawaannyaYangTerbaru(): void
    {
        $d = $this->dunia();
        $lebihLama = RosterFixtures::tahun($this->roster, ['label' => '2025/2026 Ganjil', 'status' => 'archived', 'starts_on' => '2025-08-01', 'ends_on' => '2026-01-31']);
        $this->isiLangsung($d['matkulX'], $lebihLama, 'Paling lama');
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $http = $this->sebagai($d['superadmin']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";

        $r = $http->get("{$mt}/salin");
        $this->assertStringContainsString('Lama 3', $r->body);
        $this->assertStringNotContainsString('Paling lama 3', $r->body);
        $r = $http->get("{$mt}/salin?dari={$lebihLama}");
        $this->assertStringContainsString('Paling lama 3', $r->body);
        // Pilihan yang tidak ditawarkan jatuh ke bawaan, bukan galat dan bukan isi tahun lain.
        $this->assertStringContainsString('Lama 3', $http->get("{$mt}/salin?dari=99999999")->body);

        $this->assertSame(303, $this->kirim($http, "{$mt}/salin", ['dari' => (string) $lebihLama])->status);
        $this->assertSame('Paling lama 5', $this->isi($d['matkulX'], $d['tahun'])[4][2]);
        $this->assertSame($d['superadmin']['id'], $this->audit('matkul.disalin')[0]['pelaku_id']);
    }

    public function testHanyaPengampuDanSuperadminYangMenyalin(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $this->isiLangsung($d['matkulY'], $d['tahunLama'], 'Milik Y');
        $mt      = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $sebelum = $this->sidik();
        // Pengajar kelasnya: 403. Pengampu mata kuliah lain dan dosen tanpa kelas: 404. Mahasiswa: 403.
        foreach (['pengajarA' => 403, 'pengajarB' => 403, 'pengampuY' => 404, 'dosenLuar' => 404, 'mhsA' => 403] as $siapa => $status) {
            $http = $this->sebagai($d[$siapa]);
            $this->assertSame($status, $http->get("{$mt}/salin")->status, "GET sebagai {$siapa}");
            $r = $this->kirim($http, "{$mt}/salin", ['dari' => (string) $d['tahunLama']]);
            $this->assertSame($status, $r->status, "POST sebagai {$siapa}");
            $this->assertStringNotContainsString('Lama 3', $r->body, $siapa);
        }
        $this->assertSame($sebelum, $this->sidik());
        // Pengampu Y tidak bisa menarik isi X ke mata kuliahnya: sumber selalu mata kuliah yang sama.
        $y = $this->sebagai($d['pengampuY']);
        $this->assertSame(303, $this->kirim($y, "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}/salin", ['dari' => (string) $d['tahunLama']])->status);
        $this->assertSame('Milik Y 3', $this->isi($d['matkulY'], $d['tahun'])[2][2]);
        $this->assertSame([], $this->isi($d['matkulX'], $d['tahun']));
    }
}
