<?php

declare(strict_types=1);

namespace Tests\Struktur;

use Tests\Support\KelasCase;

/**
 * Pertemuan 1–16 per mata kuliah per tahun akademik dan jadwalnya per kelas
 * (SPEC-LOKAKELAS.md §5.1, §5.2), lewat HTTP sungguhan.
 */
final class PertemuanJadwalTest extends KelasCase
{
    public function testMulaiKosongMembuatEnamBelasPertemuanDenganJenisBawaan(): void
    {
        $d    = $this->dunia();
        $http = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";

        $r = $http->get($mt);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-belum-disiapkan', $r->body);
        $this->assertStringContainsString('data-mulai-kosong', $r->body);
        // Belum ada tahun sebelumnya yang berisi: tidak ada yang bisa disalin.
        $this->assertStringContainsString('data-tanpa-sumber', $r->body);
        $this->assertStringNotContainsString('data-ke-salin', $r->body);

        $r = $this->kirim($http, "{$mt}/siapkan");
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith("{$mt}?pesan=disiapkan", (string) $r->header('Location'));

        $baris = $this->db->query("SELECT nomor, jenis, judul, diubah_oleh FROM pertemuan WHERE course_id = {$d['matkulX']} AND academic_year_id = {$d['tahun']} ORDER BY nomor")->fetch_all(MYSQLI_ASSOC);
        $this->assertCount(16, $baris);
        foreach ($baris as $i => $b) {
            $this->assertSame((string) ($i + 1), (string) $b['nomor']);
            $this->assertSame($i + 1 === 8 ? 'UTS' : ($i + 1 === 16 ? 'UAS' : 'BIASA'), $b['jenis'], 'pertemuan ' . ($i + 1));
            $this->assertSame('', $b['judul']);
            $this->assertSame($d['pengampuX']['id'], $b['diubah_oleh']);
        }
        $audit = $this->audit('matkul.disiapkan');
        $this->assertCount(1, $audit);
        $this->assertSame($d['pengampuX']['id'], $audit[0]['pelaku_id']);
        $this->assertSame((string) $d['matkulX'], (string) $audit[0]['course_id']);
        $this->assertSame((string) $d['tahun'], (string) $audit[0]['academic_year_id']);
        $this->assertEquals(['cara' => 'kosong', 'pertemuan' => 16], $audit[0]['sesudah']);

        // Kedua kalinya: tidak ada yang berubah dan tidak ada baris audit baru.
        $sebelum = $this->sidik();
        $r       = $this->kirim($http, "{$mt}/siapkan");
        $this->assertStringEndsWith('?pesan=sudah', (string) $r->header('Location'));
        $this->assertSame($sebelum, $this->sidik());
        // Mata kuliah Y dan tahun lain tidak ikut dibuat.
        $this->assertSame('16', $this->db->query('SELECT COUNT(*) AS n FROM pertemuan')->fetch_assoc()['n']);
    }

    public function testPengampuMengubahJenisDanJudulDanSetiapPerubahanDiaudit(): void
    {
        $d    = $this->dunia();
        $http = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->kirim($http, "{$mt}/siapkan");

        $r = $this->kirim($http, "{$mt}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => '  Percabangan & <b>perulangan</b> مرحبا  ']);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith("{$mt}?pesan=disimpan#p-3", (string) $r->header('Location'));
        $r = $http->get($mt);
        // Tersimpan apa adanya (dipangkas), ditampilkan sebagai teks: HTML tidak dijalankan.
        $this->assertSame('Percabangan & <b>perulangan</b> مرحبا', self::nilai($r->body, 'judul-3'));
        $this->assertStringNotContainsString('<b>perulangan</b>', $r->body);

        $r = $this->kirim($http, "{$mt}/pertemuan/8", ['jenis' => 'BIASA', 'judul' => 'Bukan UTS']);
        $this->assertSame(303, $r->status);
        $audit = $this->audit('pertemuan.diubah');
        $this->assertCount(2, $audit);
        $this->assertEquals(['nomor' => 8, 'jenis' => 'UTS', 'judul' => ''], $audit[1]['sebelum']);
        $this->assertEquals(['nomor' => 8, 'jenis' => 'BIASA', 'judul' => 'Bukan UTS'], $audit[1]['sesudah']);

        // Isian yang sama: tidak ada perubahan, tidak ada baris audit.
        $sebelum = $this->sidik();
        $r       = $this->kirim($http, "{$mt}/pertemuan/8", ['jenis' => 'BIASA', 'judul' => 'Bukan UTS']);
        $this->assertStringContainsString('?pesan=sama', (string) $r->header('Location'));
        $this->assertSame($sebelum, $this->sidik());

        // Isian yang tidak sah ditolak dengan pesan, tanpa perubahan.
        foreach ([['jenis' => 'KUIS', 'judul' => 'x'], ['jenis' => 'UTS', 'judul' => str_repeat('a', 191)]] as $isian) {
            $r = $this->kirim($http, "{$mt}/pertemuan/8", $isian);
            $this->assertSame(422, $r->status);
            $this->assertStringContainsString('data-galat', $r->body);
        }
        // Nomor di luar 1–16: tidak ada.
        foreach ([0, 17, 99999] as $n) {
            $this->assertSame(404, $this->kirim($http, "{$mt}/pertemuan/{$n}", ['jenis' => 'UTS', 'judul' => 'x'])->status, "pertemuan {$n}");
        }
        $this->assertSame($sebelum, $this->sidik());
    }

    public function testJadwalPerKelasDisimpanUtcDitampilkanWibDanBerbedaTiapKelas(): void
    {
        $d    = $this->dunia();
        $ampu = $this->sebagai($d['pengampuX']);
        $this->kirim($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}/siapkan");
        $this->kirim($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => 'Percabangan']);

        // Sebelum mata kuliah Y disiapkan, kelasnya belum bisa dijadwalkan.
        $y = $this->sebagai($d['pengampuY']);
        $this->assertStringContainsString('data-belum-disiapkan', $y->get("/kelas/{$d['kelasYA']}")->body);
        $this->assertSame(404, $this->kirim($y, "/kelas/{$d['kelasYA']}/jadwal/3", ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => ''])->status);

        // Kelas A: Senin pagi; kelas B: Rabu, lewat tengah malam UTC (06:30 WIB = 23:30 UTC hari sebelumnya).
        $a = $this->sebagai($d['pengajarA']);
        $b = $this->sebagai($d['pengajarB']);
        $r = $this->kirim($a, "/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => ' Lab 2 ']);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith("/kelas/{$d['kelasXA']}?pesan=jadwal#p-3", (string) $r->header('Location'));
        $this->assertSame(303, $this->kirim($b, "/kelas/{$d['kelasXB']}/jadwal/3", ['tanggal' => '2026-12-09', 'mulai' => '06:30', 'selesai' => '08:10', 'ruang' => 'Ruang <i>B</i>'])->status);

        $baris = $this->db->query('SELECT j.class_id, j.mulai, j.selesai, j.ruang FROM jadwal_pertemuan j ORDER BY j.class_id')->fetch_all(MYSQLI_ASSOC);
        $this->assertSame([
            ['class_id' => (string) $d['kelasXA'], 'mulai' => '2026-12-07 01:00:00', 'selesai' => '2026-12-07 02:40:00', 'ruang' => 'Lab 2'],
            ['class_id' => (string) $d['kelasXB'], 'mulai' => '2026-12-08 23:30:00', 'selesai' => '2026-12-09 01:10:00', 'ruang' => 'Ruang <i>B</i>'],
        ], array_map(static fn (array $x): array => array_map('strval', $x), $baris));

        // Staf melihat isiannya kembali dalam WIB.
        $r = $a->get("/kelas/{$d['kelasXA']}");
        $this->assertSame('2026-12-07', self::nilai($r->body, 'tgl-3'));
        $this->assertSame('08:00', self::nilai($r->body, 'mulai-3'));
        $this->assertSame('09:40', self::nilai($r->body, 'selesai-3'));
        $this->assertSame('Lab 2', self::nilai($r->body, 'ruang-3'));
        $this->assertSame('', self::nilai($r->body, 'tgl-4'));

        // Mahasiswa tiap kelas melihat tanggal kelasnya sendiri, bukan tanggal kelas lain.
        $ani = $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}")->body;
        $this->assertStringContainsString('07-12-2026, 08:00–09:40 WIB', $ani);
        $this->assertStringContainsString('Lab 2', $ani);
        $this->assertStringContainsString('Percabangan', $ani);
        $this->assertStringNotContainsString('09-12-2026', $ani);
        $budi = $this->sebagai($d['mhsB'])->get("/kelas/{$d['kelasXB']}")->body;
        $this->assertStringContainsString('09-12-2026, 06:30–08:10 WIB', $budi);
        $this->assertStringContainsString('Ruang &lt;i&gt;B&lt;/i&gt;', $budi);
        $this->assertStringNotContainsString('<i>B</i>', $budi);
        $this->assertStringNotContainsString('07-12-2026', $budi);
        // Lima belas pertemuan lain belum dijadwalkan.
        $this->assertSame(15, substr_count($ani, 'data-belum-dijadwalkan'));

        $audit = $this->audit('jadwal.diubah');
        $this->assertCount(2, $audit);
        $this->assertNull($audit[0]['sebelum']);
        $this->assertEquals(['nomor' => 3, 'mulai' => '2026-12-07 01:00:00', 'selesai' => '2026-12-07 02:40:00', 'ruang' => 'Lab 2'], $audit[0]['sesudah']);
        $this->assertSame((string) $d['kelasXA'], (string) $audit[0]['class_id']);
        $this->assertSame($d['pengajarA']['id'], $audit[0]['pelaku_id']);

        // Mengubah lalu mengosongkan: barisnya tetap, nilai lama masuk audit.
        $this->kirim($a, "/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '2026-12-14', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Lab 2']);
        $this->kirim($a, "/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '', 'mulai' => '', 'selesai' => '', 'ruang' => '']);
        $audit = $this->audit('jadwal.diubah');
        $this->assertCount(4, $audit);
        $this->assertSame('2026-12-07 01:00:00', $audit[2]['sebelum']['mulai']);
        $this->assertEquals(['nomor' => 3, 'mulai' => null, 'selesai' => null, 'ruang' => ''], $audit[3]['sesudah']);
        $this->assertSame('2', $this->db->query('SELECT COUNT(*) AS n FROM jadwal_pertemuan')->fetch_assoc()['n']);
        $this->assertSame(16, substr_count($this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}")->body, 'data-belum-dijadwalkan'));
    }

    public function testIsianJadwalYangTidakSahDitolakTanpaPerubahan(): void
    {
        $d    = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $http    = $this->sebagai($d['pengajarA']);
        $sebelum = $this->sidik();
        $buruk   = [
            ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '09:00', 'ruang' => ''],   // selesai sebelum mulai
            ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '10:00', 'ruang' => ''],   // sama
            ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '', 'ruang' => ''],        // tidak lengkap
            ['tanggal' => '', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''],             // tanpa tanggal
            ['tanggal' => '2026-02-30', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''],   // tanggal tidak ada
            ['tanggal' => '07-12-2026', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''],   // bentuk salah
            ['tanggal' => '2026-12-07', 'mulai' => '25:00', 'selesai' => '26:00', 'ruang' => ''],   // jam tidak ada
            ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => str_repeat('r', 61)],
        ];
        foreach ($buruk as $i => $isian) {
            $r = $this->kirim($http, "/kelas/{$d['kelasXA']}/jadwal/3", $isian);
            $this->assertSame(422, $r->status, "isian {$i}");
            $this->assertStringContainsString('data-galat', $r->body, "isian {$i}");
        }
        foreach ([0, 17] as $n) {
            $this->assertSame(404, $this->kirim($http, "/kelas/{$d['kelasXA']}/jadwal/{$n}", ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''])->status);
        }
        // Tanpa token CSRF: ditolak.
        $this->assertSame(403, $http->post("/kelas/{$d['kelasXA']}/jadwal/3", ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''])->status);
        $this->assertSame($sebelum, $this->sidik());
    }

    /**
     * Tahun akademik yang tidak aktif dan kelas yang diarsipkan hanya bisa dibaca
     * (SPEC-LOKAKELAS.md §3): staf melihatnya, setiap perubahan dijawab 403. Tahun baru yang
     * belum diaktifkan berstatus sama dengan tahun lama, jadi juga belum bisa diisi.
     */
    public function testTahunTidakAktifDanKelasArsipHanyaBisaDibaca(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Sekarang');
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Dulu');
        $sebelum = $this->sidik();
        foreach ([$d['superadmin'], $d['pengampuX']] as $u) {
            $http = $this->sebagai($u);
            foreach ([$d['tahunLama'], $d['tahunDepan']] as $t) {
                $mt = "/mata-kuliah/{$d['matkulX']}/{$t}";
                $r  = $http->get($mt);
                $this->assertSame(200, $r->status);
                $this->assertStringContainsString('data-hanya-baca', $r->body);
                $this->assertStringNotContainsString('<form method="post"', $r->body);
                $this->assertSame(403, $this->kirim($http, "{$mt}/siapkan")->status);
                $this->assertSame(403, $this->kirim($http, "{$mt}/pertemuan/3", ['jenis' => 'UTS', 'judul' => 'x'])->status);
                $this->assertSame(403, $http->get("{$mt}/salin")->status);
                $this->assertSame(403, $this->kirim($http, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);
            }
            foreach ([$d['kelasXLama'], $d['kelasXArsip']] as $k) {
                $r = $http->get("/kelas/{$k}");
                $this->assertSame(200, $r->status);
                $this->assertStringContainsString('data-hanya-baca', $r->body);
                $this->assertStringNotContainsString('<form method="post"', $r->body);
                $this->assertSame(403, $this->kirim($http, "/kelas/{$k}/jadwal/3", ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => ''])->status);
            }
        }
        $this->assertStringContainsString('Dulu 3', $this->sebagai($d['pengampuX'])->get("/mata-kuliah/{$d['matkulX']}/{$d['tahunLama']}")->body);
        $this->assertSame($sebelum, $this->sidik());
    }

    public function testLogAuditHanyaUntukSuperadminDanHanyaDibaca(): void
    {
        $d    = $this->dunia();
        $ampu = $this->sebagai($d['pengampuX']);
        $this->kirim($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}/siapkan");
        $this->kirim($ampu, "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => 'R1']);

        $admin = $this->sebagai($d['superadmin']);
        $r     = $admin->get('/audit');
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-aksi="matkul.disiapkan"', $r->body);
        $this->assertStringContainsString('data-aksi="jadwal.diubah"', $r->body);
        $this->assertStringContainsString('Pengampu Xaverius', $r->body);
        $r = $admin->get('/audit?aksi=jadwal.diubah');
        $this->assertStringNotContainsString('data-aksi="matkul.disiapkan"', $r->body);
        $this->assertStringContainsString('data-aksi="jadwal.diubah"', $r->body);

        // Tidak ada cara mengubah atau menghapus baris audit lewat HTTP.
        $sebelum = $this->sidik();
        foreach (['/audit', '/audit/1', '/audit/1/hapus'] as $jalur) {
            $this->assertContains($this->kirim($admin, $jalur)->status, [404, 405], $jalur);
        }
        $this->assertSame($sebelum, $this->sidik());
    }

    /**
     * LokaKelas tidak menulis roster dan tidak menyalinnya: sesudah semua tindakan tahap ini,
     * keenam tabel roster tidak berubah dan skema lokakelas tidak memuat nama, kode atau
     * nomor induk dari roster dan direktori.
     */
    public function testRosterTidakDitulisDanTidakDisalin(): void
    {
        $d      = $this->dunia();
        $roster = $this->sidikRoster();
        $ampu   = $this->sebagai($d['pengampuX']);
        $mt     = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->kirim($ampu, "{$mt}/siapkan");
        $this->kirim($ampu, "{$mt}/pertemuan/1", ['jenis' => 'BIASA', 'judul' => 'Pengantar']);
        $this->kirim($ampu, "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '10:00', 'selesai' => '11:00', 'ruang' => 'R1']);
        $ampu->get("/kelas/{$d['kelasXA']}");
        $this->assertSame($roster, $this->sidikRoster());

        $isi = '';
        foreach (self::TABEL as $t) {
            $isi .= json_encode($this->db->query("SELECT * FROM {$t}")->fetch_all(MYSQLI_ASSOC), JSON_UNESCAPED_UNICODE);
        }
        foreach (['UJX101', 'Uji Kelas X', 'XA', 'Mahasiswa Ani', 'Pengampu Xaverius', $d['mhsA']['nomor_induk'], $d['pengampuX']['nomor_induk']] as $salinan) {
            $this->assertStringNotContainsString((string) $salinan, $isi, "skema lokakelas memuat salinan: {$salinan}");
        }
    }
}
