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

    /**
     * K3 — materi tingkat mata kuliah ikut disalin (SPEC-LOKAKELAS.md §5.3): versi berkas yang
     * sekarang, bukan ARSIP, tiba sebagai DRAF, menunjuk DOKUMEN YANG SAMA (berkas tidak
     * digandakan). Tidak ikut: materi kelas, versi lama, jadwal terbit, jejak akses. Sesudah
     * tujuan berisi materi, salinan berikutnya ditolak.
     */
    public function testMateriTingkatMataKuliahIkutDisalinSebagaiDraf(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        // Dua berkas sungguhan di volume, diunggah lewat aplikasi (di mata kuliah Y, supaya tujuan X tetap kosong).
        $this->isiLangsung($d['matkulY'], $d['tahun'], 'Y');
        $ampuY = $this->sebagai($d['pengampuY']);
        $y     = "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}";
        $idY   = $this->buatMateri($ampuY, $y, 'BERKAS', [], ['lama-v1.pdf', self::pdf('ISI-VERSI-LAMA')]);
        $this->unggah($ampuY, "{$y}/materi/{$idY}/versi", [], 'lama-v2.pdf', self::pdf('ISI-VERSI-SEKARANG'));
        $dok = array_column($this->db->query("SELECT v.versi, v.dokumen_id FROM materi_versi v WHERE v.materi_id = {$idY}")->fetch_all(MYSQLI_ASSOC), 'dokumen_id', 'versi');

        // Isi tahun lama mata kuliah X, ditulis langsung (tahun yang tidak aktif tidak bisa ditulis lewat aplikasi).
        $kini = gmdate('Y-m-d H:i:s');
        $p3   = $this->db->query("SELECT id FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahunLama']} AND nomor = 3")->fetch_assoc()['id'];
        $buat = function (array $over) use ($d, $kini): int {
            \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'materi', $over + [
                'course_id' => $d['matkulX'], 'academic_year_id' => $d['tahunLama'], 'class_id' => null, 'pertemuan_id' => null, 'jenis' => 'TEKS', 'judul' => 'x',
                'status' => 'TERBIT', 'terbit_pada' => '2026-03-01 01:00:00', 'dibuat_oleh' => 'lama', 'dibuat_pada' => $kini, 'diubah_oleh' => 'lama', 'diubah_pada' => $kini,
            ]);

            return (int) $this->db->insert_id;
        };
        $berkas = $buat(['jenis' => 'BERKAS', 'judul' => 'Salindia lama', 'pertemuan_id' => $p3]);
        foreach ($dok as $versi => $dokumenId) {
            \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'materi_versi', ['materi_id' => $berkas, 'versi' => $versi, 'dokumen_id' => $dokumenId, 'dibuat_oleh' => 'lama', 'dibuat_pada' => $kini]);
        }
        $buat(['jenis' => 'TAUTAN', 'judul' => 'Tautan lama', 'tautan' => 'https://contoh.test/lama', 'status' => 'DRAF', 'terbit_pada' => null]);
        $buat(['jenis' => 'TEKS', 'judul' => 'Teks lama', 'teks' => '# Isi lama']);
        $buat(['jenis' => 'TEKS', 'judul' => 'Arsip lama', 'teks' => 'x', 'status' => 'ARSIP', 'terbit_pada' => null]);
        $buat(['jenis' => 'TEKS', 'judul' => 'Milik kelas lama', 'teks' => 'x', 'class_id' => $d['kelasXLama']]);
        \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'akses_materi', ['materi_id' => $berkas, 'user_id' => $d['mhsLama']['id'], 'class_id' => $d['kelasXLama'], 'pertama_dibuka' => $kini, 'terakhir_dibuka' => $kini]);
        $sumber = json_encode($this->db->query("SELECT * FROM materi WHERE academic_year_id = {$d['tahunLama']} ORDER BY id")->fetch_all(MYSQLI_ASSOC));

        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        // Pratinjau menyebut tiga materi yang akan disalin.
        $r = $ampu->get("{$mt}/salin?dari={$d['tahunLama']}");
        $this->assertStringContainsString('3 materi tingkat mata kuliah', $r->body);
        $this->assertStringContainsString('Salindia lama', $r->body);
        $this->assertStringNotContainsString('Arsip lama', $r->body);
        $this->assertStringNotContainsString('Milik kelas lama', $r->body);
        $dokumenSebelum = $this->db->query('SELECT COUNT(*) AS n, MAX(id) AS m FROM dokumen')->fetch_assoc();

        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);

        $salinan = $this->db->query("SELECT m.*, p.nomor FROM materi m LEFT JOIN pertemuan p ON p.id = m.pertemuan_id WHERE m.course_id = {$d['matkulX']} AND m.academic_year_id = {$d['tahun']} ORDER BY m.id")->fetch_all(MYSQLI_ASSOC);
        $this->assertSame(['Salindia lama', 'Tautan lama', 'Teks lama'], array_column($salinan, 'judul'));
        foreach ($salinan as $m) {
            $this->assertSame('DRAF', $m['status'], $m['judul']);
            $this->assertNull($m['terbit_pada'], 'jadwal terbit tidak ikut');
            $this->assertNull($m['class_id']);
            $this->assertSame($d['pengampuX']['id'], $m['dibuat_oleh']);
        }
        $this->assertSame('3', (string) $salinan[0]['nomor'], 'menempel ke pertemuan bernomor sama di tahun tujuan');
        $this->assertSame('https://contoh.test/lama', $salinan[1]['tautan']);
        $this->assertSame('# Isi lama', $salinan[2]['teks']);
        // Hanya versi sekarang, sebagai versi 1, menunjuk dokumen yang sama; tidak ada dokumen baru.
        $versi = $this->db->query("SELECT versi, dokumen_id FROM materi_versi WHERE materi_id = {$salinan[0]['id']}")->fetch_all(MYSQLI_ASSOC);
        $this->assertSame([['versi' => '1', 'dokumen_id' => (string) $dok[2]]], $versi);
        $this->assertSame($dokumenSebelum, $this->db->query('SELECT COUNT(*) AS n, MAX(id) AS m FROM dokumen')->fetch_assoc(), 'berkas digandakan');
        $this->assertSame('0', $this->db->query("SELECT COUNT(*) AS n FROM akses_materi WHERE materi_id = {$salinan[0]['id']}")->fetch_assoc()['n'], 'jejak akses ikut');
        // Sumbernya tidak berubah.
        $this->assertSame($sumber, json_encode($this->db->query("SELECT * FROM materi WHERE academic_year_id = {$d['tahunLama']} ORDER BY id")->fetch_all(MYSQLI_ASSOC)));

        // Berkasnya terbuka lewat salinan (isi versi SEKARANG); mahasiswa belum melihat apa pun karena masih draf.
        $r = $ampu->get("{$mt}/materi/{$salinan[0]['id']}/berkas");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('ISI-VERSI-SEKARANG', $r->body);
        $mhs = $this->sebagai($d['mhsA']);
        $this->assertStringNotContainsString('Salindia lama', $mhs->get("/kelas/{$d['kelasXA']}")->body);
        $this->assertSame(404, $mhs->get("/kelas/{$d['kelasXA']}/materi/{$salinan[0]['id']}/berkas")->status);
        // Audit memuat materi yang disalin.
        $audit = $this->audit('matkul.disalin');
        $this->assertEquals([['judul' => 'Salindia lama', 'jenis' => 'BERKAS', 'pertemuan' => 3], ['judul' => 'Tautan lama', 'jenis' => 'TAUTAN', 'pertemuan' => null], ['judul' => 'Teks lama', 'jenis' => 'TEKS', 'pertemuan' => null]], end($audit)['sesudah']['materi']);

        // Tujuan sekarang berisi materi: salinan berikutnya ditolak dan tidak mengubah apa pun.
        $sebelum = $this->sidik();
        $r       = $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']]);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('sudah berisi materi', $r->body);
        $this->assertSame($sebelum, $this->sidik());
        $this->assertStringContainsString('data-salin-berisi', $ampu->get("{$mt}/salin")->body);
        $this->assertStringNotContainsString('data-ke-salin', $ampu->get($mt)->body);
    }

    /**
     * K4 — tugas tingkat mata kuliah ikut disalin (SPEC-LOKAKELAS.md §5.3): yang bukan ARSIP, tiba
     * sebagai DRAF tanpa waktu untuk kelas mana pun. Tidak ikut: tugas kelas, tenggat, kiriman,
     * nilai, perpanjangan. Sesudah tujuan berisi tugas, salinan berikutnya ditolak.
     */
    public function testTugasTingkatMataKuliahIkutDisalinSebagaiDrafTanpaTenggat(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $kini = gmdate('Y-m-d H:i:s');
        $p3   = $this->db->query("SELECT id FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahunLama']} AND nomor = 3")->fetch_assoc()['id'];
        $buat = function (array $over) use ($d, $kini): int {
            \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'tugas', $over + [
                'course_id' => $d['matkulX'], 'academic_year_id' => $d['tahunLama'], 'class_id' => null, 'pertemuan_id' => null, 'judul' => 'x', 'petunjuk' => 'Petunjuk lama',
                'bentuk' => 'KEDUANYA', 'tipe_boleh' => 'pdf,zip', 'maks_berkas' => 2, 'skor_maks' => 80, 'terima_terlambat' => 1, 'status' => 'TERBIT',
                'dibuat_oleh' => 'lama', 'dibuat_pada' => $kini, 'diubah_oleh' => 'lama', 'diubah_pada' => $kini,
            ]);

            return (int) $this->db->insert_id;
        };
        $terbit = $buat(['judul' => 'Tugas lama terbit', 'pertemuan_id' => $p3]);
        $buat(['judul' => 'Tugas lama draf', 'status' => 'DRAF', 'bentuk' => 'TEKS', 'tipe_boleh' => '']);
        $buat(['judul' => 'Tugas lama arsip', 'status' => 'ARSIP']);
        $buat(['judul' => 'Tugas kelas lama', 'class_id' => $d['kelasXLama']]);
        // Tugas lama itu punya tenggat, rilis, perpanjangan, kiriman dan nilai di kelasnya.
        $this->db->query("INSERT INTO tugas_kelas (tugas_id, class_id, buka_pada, tenggat, batas_akhir, dirilis_pada, dirilis_oleh, diubah_oleh, diubah_pada) VALUES ({$terbit}, {$d['kelasXLama']}, '2026-03-01 00:00:00', '2026-03-08 00:00:00', '2026-03-09 00:00:00', '{$kini}', 'lama', 'lama', '{$kini}')");
        $this->db->query("INSERT INTO perpanjangan (tugas_id, class_id, user_id, tenggat, alasan, dibuat_oleh, dibuat_pada) VALUES ({$terbit}, {$d['kelasXLama']}, '{$d['mhsLama']['id']}', '2026-03-10 00:00:00', 'Sakit', 'lama', '{$kini}')");
        $this->db->query("INSERT INTO kiriman (tugas_id, class_id, user_id, versi, teks, terlambat, tenggat_berlaku, dikirim_pada) VALUES ({$terbit}, {$d['kelasXLama']}, '{$d['mhsLama']['id']}', 1, 'Jawaban lama', 0, '2026-03-08 00:00:00', '2026-03-07 00:00:00')");
        $this->db->query("INSERT INTO nilai (tugas_id, user_id, class_id, skor, umpan_balik, versi_dinilai, dinilai_oleh, dinilai_pada) VALUES ({$terbit}, '{$d['mhsLama']['id']}', {$d['kelasXLama']}, 75, 'Umpan lama', 1, 'lama', '{$kini}')");
        $sumber = fn (): string => json_encode([
            $this->db->query("SELECT * FROM tugas WHERE academic_year_id = {$d['tahunLama']} ORDER BY id")->fetch_all(MYSQLI_ASSOC),
            $this->db->query("SELECT * FROM tugas_kelas WHERE tugas_id = {$terbit}")->fetch_all(MYSQLI_ASSOC),
        ]);
        $awal = $sumber();

        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $r    = $ampu->get("{$mt}/salin?dari={$d['tahunLama']}");
        $this->assertStringContainsString('2 tugas tingkat mata kuliah', $r->body);
        $this->assertStringContainsString('Tugas lama terbit', $r->body);
        $this->assertStringNotContainsString('Tugas lama arsip', $r->body);
        $this->assertStringNotContainsString('Tugas kelas lama', $r->body);

        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);

        $salinan = $this->db->query("SELECT g.*, p.nomor FROM tugas g LEFT JOIN pertemuan p ON p.id = g.pertemuan_id WHERE g.course_id = {$d['matkulX']} AND g.academic_year_id = {$d['tahun']} ORDER BY g.id")->fetch_all(MYSQLI_ASSOC);
        $this->assertSame(['Tugas lama terbit', 'Tugas lama draf'], array_column($salinan, 'judul'));
        foreach ($salinan as $g) {
            $this->assertSame('DRAF', $g['status'], $g['judul']);
            $this->assertNull($g['class_id']);
            $this->assertSame($d['pengampuX']['id'], $g['dibuat_oleh']);
            $this->assertSame('Petunjuk lama', $g['petunjuk']);
        }
        $this->assertSame(['3', 'KEDUANYA', 'pdf,zip', '2', '80', '1'], [(string) $salinan[0]['nomor'], $salinan[0]['bentuk'], $salinan[0]['tipe_boleh'], $salinan[0]['maks_berkas'], $salinan[0]['skor_maks'], $salinan[0]['terima_terlambat']]);
        $this->assertSame($p3 === $salinan[0]['pertemuan_id'], false, 'menempel ke pertemuan tahun TUJUAN, bukan tahun asal');
        // Tanpa waktu, rilis, perpanjangan, kiriman atau nilai.
        $baru = implode(',', array_column($salinan, 'id'));
        foreach (['tugas_kelas', 'perpanjangan', 'kiriman', 'nilai'] as $tabel) {
            $this->assertSame('0', $this->db->query("SELECT COUNT(*) AS n FROM {$tabel} WHERE tugas_id IN ({$baru})")->fetch_assoc()['n'], "{$tabel} ikut disalin");
        }
        $this->assertSame($awal, $sumber(), 'sumber berubah');
        // Mahasiswa tahun ini belum melihat apa pun; pengajar melihat draf tanpa waktu.
        $this->assertStringNotContainsString('Tugas lama', $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}")->body);
        $this->assertSame(404, $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}/tugas/{$salinan[0]['id']}")->status);
        $this->assertStringContainsString('Tugas lama terbit', $this->sebagai($d['pengajarA'])->get("/kelas/{$d['kelasXA']}")->body);
        // Audit memuat tugas yang disalin.
        $audit = $this->audit('matkul.disalin');
        $this->assertEquals([['judul' => 'Tugas lama terbit', 'bentuk' => 'KEDUANYA', 'pertemuan' => 3], ['judul' => 'Tugas lama draf', 'bentuk' => 'TEKS', 'pertemuan' => null]], end($audit)['sesudah']['tugas']);

        // Tujuan sekarang berisi tugas: salinan berikutnya ditolak dan tidak mengubah apa pun.
        $sebelum = $this->sidik();
        $r       = $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']]);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('sudah berisi materi atau tugas', $r->body);
        $this->assertSame($sebelum, $this->sidik());
    }

    /**
     * K5: pengumuman TIDAK ikut disalin (ia tentang satu semester), dan pengumuman yang sudah ada
     * di tahun tujuan tidak menghalangi salinan dan tidak berubah olehnya.
     */
    public function testPengumumanTidakDisalinDanTidakMenghalangiSalinan(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Baru');
        $kini = gmdate('Y-m-d H:i:s');
        foreach ([['Pengumuman lama matkul', null, 'TERBIT', 1], ['Pengumuman lama kelas', $d['kelasXLama'], 'TERBIT', 0], ['Pengumuman lama draf', null, 'DRAF', 0]] as [$judul, $kelas, $status, $semat]) {
            \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'pengumuman', [
                'course_id' => $d['matkulX'], 'academic_year_id' => $d['tahunLama'], 'class_id' => $kelas, 'judul' => $judul, 'isi' => 'Isi lama', 'status' => $status,
                'terbit_pada' => $status === 'TERBIT' ? $kini : null, 'disematkan' => $semat, 'dibuat_oleh' => 'lama', 'dibuat_pada' => $kini, 'diubah_oleh' => 'lama', 'diubah_pada' => $kini,
            ]);
        }
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k    = "/kelas/{$d['kelasXA']}";
        $umum = $this->buatPengumuman($ampu, $mt, ['judul' => 'Sudah ada di tujuan'], true, ['a.pdf', self::pdf()]);
        $temu = $this->buatPengumuman($ampu, $k, ['judul' => 'Untuk pertemuan 3', 'pertemuan' => '3'], true);
        $this->assertSame(200, $this->sebagai($d['mhsA'])->get("{$k}/pengumuman/{$umum}")->status);
        $isi = fn (): string => json_encode([
            $this->db->query('SELECT * FROM pengumuman ORDER BY id')->fetch_all(MYSQLI_ASSOC),
            $this->db->query('SELECT * FROM pengumuman_lampiran ORDER BY id')->fetch_all(MYSQLI_ASSOC),
            $this->db->query('SELECT * FROM pengumuman_baca')->fetch_all(MYSQLI_ASSOC),
        ]);
        $awal = $isi();

        $r = $ampu->get("{$mt}/salin?dari={$d['tahunLama']}");
        $this->assertSame(200, $r->status);
        $this->assertStringNotContainsString('Pengumuman lama', $r->body);
        $this->assertStringContainsString('pengumuman', $r->body, 'halaman salin menyebut bahwa pengumuman tidak disalin');
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status, 'pengumuman di tujuan tidak menghalangi salinan');

        $this->assertSame($awal, $isi(), 'salinan tidak menambah, mengubah atau menghapus satu pengumuman pun');
        $this->assertSame('Lama 3', $this->db->query("SELECT judul FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahun']} AND nomor = 3")->fetch_assoc()['judul']);
        // Pengumuman pertemuan 3 tetap menempel ke pertemuan 3 tahun tujuan.
        $r = $this->sebagai($d['mhsA'])->get($k);
        $this->assertSame(1, preg_match('#data-pengumuman-pertemuan.*?</ul>#s', $r->body, $m));
        $this->assertStringContainsString('Untuk pertemuan 3', $m[0]);
        $this->assertStringNotContainsString('Pengumuman lama', $this->sebagai($d['mhsA'])->get("{$k}/pengumuman")->body);
        $this->assertNotSame(0, $temu);
    }

    /**
     * K6: presensi dan ambang kehadiran TIDAK ikut disalin, dan presensi yang sudah ada di tahun
     * tujuan tidak menghalangi salinan dan tidak berubah olehnya.
     */
    public function testPresensiDanAmbangTidakDisalinDanTidakMenghalangiSalinan(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Baru');
        $kini = gmdate('Y-m-d H:i:s');
        // Tahun lama: ambang 80 dan satu lembar terisi, ditulis langsung (tahun itu tidak bisa ditulis lewat aplikasi).
        $this->db->query("UPDATE matkul_tahun SET ambang_presensi = 80 WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahunLama']}");
        $temu   = (int) $this->db->query("SELECT id FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahunLama']} AND nomor = 1")->fetch_assoc()['id'];
        \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'lembar_presensi', ['pertemuan_id' => $temu, 'course_id' => $d['matkulX'], 'academic_year_id' => $d['tahunLama'], 'class_id' => $d['kelasXLama'], 'tanggal' => '2026-03-02', 'dibuka_oleh' => 'lama', 'dibuka_pada' => $kini]);
        $lembar = (int) $this->db->insert_id;
        \Lokandita\Auth\Testing\Fixtures::insert($this->db, 'presensi', ['lembar_id' => $lembar, 'user_id' => (string) $d['mhsLama']['id'], 'status' => 'ALPA', 'keterangan' => 'catatan lama', 'diubah_oleh' => 'lama', 'diubah_pada' => $kini]);

        // Tahun tujuan: ambang 60 dan satu lembar terisi lewat aplikasi.
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => '60'])->status);
        $this->bukaLembar($ampu, $d['kelasXA'], 1);
        $this->assertSame(303, $this->isiPresensi($ampu, $d['kelasXA'], 1, (string) $d['mhsA']['id'], 'HADIR')->status);
        $isi = fn (): string => json_encode([
            $this->db->query('SELECT * FROM lembar_presensi ORDER BY id')->fetch_all(MYSQLI_ASSOC),
            $this->db->query('SELECT * FROM presensi ORDER BY id')->fetch_all(MYSQLI_ASSOC),
            $this->db->query('SELECT * FROM presensi_riwayat ORDER BY id')->fetch_all(MYSQLI_ASSOC),
            $this->db->query('SELECT course_id, academic_year_id, ambang_presensi FROM matkul_tahun ORDER BY course_id, academic_year_id')->fetch_all(MYSQLI_ASSOC),
        ]);
        $awal = $isi();

        $r = $ampu->get("{$mt}/salin?dari={$d['tahunLama']}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('presensi', $r->body, 'halaman salin menyebut bahwa presensi tidak disalin');
        $this->assertStringNotContainsString('catatan lama', $r->body);
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status, 'presensi di tujuan tidak menghalangi salinan');

        $this->assertSame($awal, $isi(), 'salinan tidak menambah, mengubah atau menghapus presensi maupun ambang');
        $this->assertSame('Lama 1', $this->db->query("SELECT judul FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahun']} AND nomor = 1")->fetch_assoc()['judul']);
        // Lembar tujuan tetap menempel ke pertemuan 1 tahun tujuan, dan rekapnya tidak memuat baris tahun lama.
        $r = $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}/presensi");
        $this->assertStringContainsString('data-jumlah="HADIR">1<', $r->body);
        $this->assertStringContainsString('data-jumlah="ALPA">0<', $r->body);
        $this->assertStringContainsString('60%', $r->body);
    }
}
