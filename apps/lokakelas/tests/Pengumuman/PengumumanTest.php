<?php

declare(strict_types=1);

namespace Tests\Pengumuman;

use Lokandita\Auth\Testing\Http;
use Tests\Support\KelasCase;

/**
 * Pengumuman (SPEC-LOKAKELAS.md §9; KONTRAK.md §28) lewat HTTP sungguhan: sasaran (semua kelas,
 * satu kelas, satu pertemuan), draf / terbit / terjadwal / arsip, sematan, lampiran, sunting
 * dengan teks lama di log audit, catatan "dibaca", lencana, dan ekspor data sendiri.
 *
 * Kasus lintas kelas ada di Tests\Policy\LingkupKelasTest; hak tiap rute di MatriksAksesTest.
 */
final class PengumumanTest extends KelasCase
{
    /** @var array<string, mixed> */
    private array $d;

    private Http $ampu;

    private Http $ani;

    private string $mt;

    private string $ka;

    private function siap(): void
    {
        $this->d = $this->dunia();
        $this->isiLangsung($this->d['matkulX'], $this->d['tahun'], 'Topik');
        $this->ampu = $this->sebagai($this->d['pengampuX']);
        $this->ani  = $this->sebagai($this->d['mhsA']);
        $this->mt   = "/mata-kuliah/{$this->d['matkulX']}/{$this->d['tahun']}";
        $this->ka   = "/kelas/{$this->d['kelasXA']}";
    }

    private function hitung(string $tabel, string $syarat = '1=1'): int
    {
        return (int) $this->db->query("SELECT COUNT(*) AS n FROM {$tabel} WHERE {$syarat}")->fetch_assoc()['n'];
    }

    /** Semua cara mahasiswa bisa mendapat sebuah pengumuman; semuanya harus tertutup. */
    private function assertTersembunyi(int $id, string $judul, string $apa): void
    {
        foreach ([$this->ka, "{$this->ka}/pengumuman", '/beranda'] as $jalur) {
            $r = $this->ani->get($jalur);
            $this->assertSame(200, $r->status);
            $this->assertStringNotContainsString($judul, $r->body, "{$apa}: tampil di {$jalur}");
            $this->assertStringNotContainsString("/pengumuman/{$id}", $r->body, "{$apa}: tertaut di {$jalur}");
            $this->assertStringNotContainsString('data-lencana-pengumuman', $r->body, "{$apa}: terhitung di lencana {$jalur}");
            $this->assertStringNotContainsString('data-lencana-kelas-pengumuman', $r->body, "{$apa}: terhitung di kartu kelas");
        }
        foreach (['', '/lampiran/1'] as $akhir) {
            $r = $this->ani->get("{$this->ka}/pengumuman/{$id}{$akhir}");
            $this->assertSame(404, $r->status, "{$apa}: {$akhir}");
            $this->assertStringNotContainsString($judul, $r->body);
            $this->assertStringNotContainsString('ISI-RAHASIA', $r->body);
            $this->assertNull($r->header('Content-Disposition'));
        }
        $this->assertSame(0, $this->hitung('pengumuman_baca'), "{$apa}: tercatat dibaca");
    }

    public function testDrafTerjadwalDanArsipTidakPernahSampaiKeMahasiswaDanTerjadwalMunculSendiri(): void
    {
        $this->siap();
        $ids = [
            'matkul'    => [$this->mt, $this->buatPengumuman($this->ampu, $this->mt, ['judul' => 'Judul Sembunyi Matkul', 'isi' => 'ISI-RAHASIA'], false, ['a.pdf', self::pdf('ISI-RAHASIA')])],
            'kelas'     => [$this->ka, $this->buatPengumuman($this->sebagai($this->d['pengajarA']), $this->ka, ['judul' => 'Judul Sembunyi Kelas', 'isi' => 'ISI-RAHASIA'], false, ['a.pdf', self::pdf('ISI-RAHASIA')])],
            'pertemuan' => [$this->ka, $this->buatPengumuman($this->ampu, $this->ka, ['judul' => 'Judul Sembunyi Pertemuan', 'isi' => 'ISI-RAHASIA', 'pertemuan' => '4'], false, ['a.pdf', self::pdf('ISI-RAHASIA')])],
        ];
        $judul = ['matkul' => 'Judul Sembunyi Matkul', 'kelas' => 'Judul Sembunyi Kelas', 'pertemuan' => 'Judul Sembunyi Pertemuan'];
        $this->assertSame(3, $this->hitung('pengumuman', "status = 'DRAF'"), 'pengumuman baru selalu draf');

        foreach ($ids as $k => [, $id]) {
            $this->assertTersembunyi($id, $judul[$k], "draf {$k}");
        }
        // Terjadwal satu jam lagi: masih tertutup, dan staf melihatnya sebagai "Terjadwal".
        [$t, $j] = self::wib('+1 hour');
        foreach ($ids as $k => [$dasar, $id]) {
            $this->assertSame(303, $this->kirim($this->ampu, "{$dasar}/pengumuman/{$id}/status", ['tindakan' => 'jadwalkan', 'tanggal' => $t, 'jam' => $j])->status);
            $this->assertStringContainsString('data-status="TERJADWAL"', $this->ampu->get("{$dasar}/pengumuman/{$id}")->body);
            $this->assertTersembunyi($id, $judul[$k], "terjadwal {$k}");
        }
        $this->assertCount(3, $this->audit('pengumuman.dijadwalkan'));
        // Waktu lampau ditolak; yang sudah tampil tidak bisa dijadwalkan.
        [$tl, $jl] = self::wib('-1 hour');
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'jadwalkan', 'tanggal' => $tl, 'jam' => $jl])->status);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'jadwalkan', 'tanggal' => 'besok', 'jam' => ''])->status);

        // Waktunya tiba — tanpa ada yang bertindak: hanya jamnya yang lewat (ditulis langsung ke
        // lokakelas_test, karena tes tidak bisa menunggu satu jam).
        $sidikAudit = $this->hitung('log_audit');
        $this->db->query("UPDATE pengumuman SET terbit_pada = UTC_TIMESTAMP() - INTERVAL 1 SECOND WHERE status = 'TERBIT'");
        $r = $this->ani->get('/beranda');
        $this->assertStringContainsString('data-lencana-pengumuman="3"', $r->body);
        $this->assertStringContainsString('data-lencana-kelas-pengumuman="3"', $r->body);
        $r = $this->ani->get("{$this->ka}/pengumuman");
        foreach ($judul as $j2) {
            $this->assertStringContainsString($j2, $r->body);
        }
        $this->assertStringNotContainsString('ISI-RAHASIA', $r->body, 'daftar hanya memuat judul');
        // Pengumuman pertemuan 4 tampil di bawah pertemuan itu pada halaman kelas.
        $r = $this->ani->get($this->ka);
        $this->assertSame(1, preg_match('#data-pengumuman-pertemuan.*?</ul>#s', $r->body, $m));
        $this->assertStringContainsString('Judul Sembunyi Pertemuan', $m[0]);
        $this->assertStringNotContainsString('Judul Sembunyi Kelas', $m[0]);
        $this->assertStringContainsString('data-belum-dibaca-kelas="3"', $r->body);
        $this->assertSame($sidikAudit, $this->hitung('log_audit'), 'terbit terjadwal tidak butuh tindakan apa pun');
        $this->assertSame(0, $this->hitung('pengumuman_baca'), 'melihat daftar belum berarti membaca');

        // Ditarik ke draf dan diarsipkan: tertutup lagi. Catatan baca yang sudah ada tidak dihapus.
        $this->assertSame(200, $this->ani->get("{$this->ka}/pengumuman/{$ids['kelas'][1]}")->status);
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$ids['kelas'][1]}/status", ['tindakan' => 'tarik'])->status);
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'arsipkan'])->status);
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$ids['pertemuan'][1]}/status", ['tindakan' => 'arsipkan'])->status);
        $this->assertSame(1, $this->hitung('pengumuman_baca'));
        $this->db->query('DELETE FROM pengumuman_baca');
        foreach ($ids as $k => [, $id]) {
            $this->assertTersembunyi($id, $judul[$k], "ditarik/arsip {$k}");
        }
        // Arsip bukan penghapusan: barisnya tetap ada, staf tetap melihatnya, dan bisa dipulihkan sebagai draf.
        $this->assertSame(3, $this->hitung('pengumuman'));
        $this->assertStringContainsString('data-status="ARSIP"', $this->ampu->get("{$this->mt}/pengumuman/{$ids['matkul'][1]}")->body);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'terbitkan'])->status, 'arsip tidak langsung terbit');
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'pulihkan'])->status);
        $this->assertSame(1, $this->hitung('pengumuman', "id = {$ids['matkul'][1]} AND status = 'DRAF'"));
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$ids['matkul'][1]}/status", ['tindakan' => 'hapus'])->status, 'tidak ada tindakan hapus');
    }

    public function testDibacaDicatatSaatDibukaMahasiswaDanLencanaBerkurang(): void
    {
        $this->siap();
        $satu = $this->buatPengumuman($this->ampu, $this->ka, ['judul' => 'Kuis dipindah', 'isi' => "Kuis pindah ke **Kamis**.\n\n<script>alert(1)</script>"], true, ['jadwal.pdf', self::pdf('jadwal')]);
        $dua  = $this->buatPengumuman($this->ampu, $this->mt, ['judul' => 'Libur bersama', 'isi' => 'Tidak ada kuliah.'], true);
        $tiga = $this->buatPengumuman($this->ampu, $this->ka, ['judul' => 'Bawa laptop', 'isi' => 'Pertemuan 2.', 'pertemuan' => '2'], true, ['daftar.pdf', self::pdf('daftar')]);

        // Staf membuka: tidak dicatat, dan staf tidak punya lencana.
        foreach ([$this->ampu, $this->sebagai($this->d['pengajarA']), $this->sebagai($this->d['superadmin'])] as $staf) {
            $this->assertSame(200, $staf->get("{$this->ka}/pengumuman/{$satu}")->status);
            $this->assertSame(200, $staf->get("{$this->ka}/pengumuman/{$satu}/lampiran/1")->status);
            $this->assertStringNotContainsString('data-lencana-pengumuman', $staf->get('/beranda')->body);
        }
        $this->assertSame(0, $this->hitung('pengumuman_baca'));
        $this->assertStringContainsString('0 dari 1 mahasiswa', $this->ampu->get("{$this->ka}/pengumuman")->body);

        // Mahasiswa: lencana 3 di navigasi LokaKelas dan di kartu kelasnya. Halaman /data-saya adalah
        // halaman paket bersama tanpa navigasi LokaKelas, jadi tanpa lencana (DECISIONS.md).
        foreach (['/beranda', $this->ka, "{$this->ka}/pengumuman"] as $jalur) {
            $this->assertStringContainsString('data-lencana-pengumuman="3"', $this->ani->get($jalur)->body, $jalur);
        }
        $this->assertStringNotContainsString('data-lencana-pengumuman', $this->ani->get('/data-saya')->body);
        $r = $this->ani->get("{$this->ka}/pengumuman");
        $this->assertSame(3, substr_count($r->body, 'data-belum-dibaca'));

        // Membuka halamannya = membaca; halaman itu sendiri sudah menampilkan lencana yang berkurang.
        $r = $this->ani->get("{$this->ka}/pengumuman/{$satu}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('<strong>Kamis</strong>', $r->body);
        $this->assertStringNotContainsString('<script>alert(1)</script>', $r->body, 'HTML di dalam teks tidak pernah dijalankan');
        $this->assertStringContainsString('&lt;script&gt;', $r->body);
        $this->assertStringContainsString('jadwal.pdf', $r->body);
        $this->assertStringContainsString('data-lencana-pengumuman="2"', $r->body);
        $baris = $this->db->query("SELECT * FROM pengumuman_baca WHERE pengumuman_id = {$satu}")->fetch_all(MYSQLI_ASSOC);
        $this->assertCount(1, $baris);
        $this->assertSame((string) $this->d['mhsA']['id'], $baris[0]['user_id']);
        $this->assertSame((string) $this->d['kelasXA'], (string) $baris[0]['class_id']);
        // Waktu baca PERTAMA yang disimpan: membuka lagi tidak mengubahnya dan tidak menambah baris.
        $this->db->query("UPDATE pengumuman_baca SET dibaca_pada = '2026-01-02 03:04:05' WHERE pengumuman_id = {$satu}");
        $this->assertSame(200, $this->ani->get("{$this->ka}/pengumuman/{$satu}")->status);
        $this->assertSame(200, $this->ani->get("{$this->ka}/pengumuman/{$satu}/lampiran/1")->status);
        $this->assertSame(1, $this->hitung('pengumuman_baca', "pengumuman_id = {$satu} AND dibaca_pada = '2026-01-02 03:04:05'"));

        // Membuka lampiran saja juga dicatat sebagai membaca.
        $r = $this->ani->get("{$this->ka}/pengumuman/{$tiga}/lampiran/1");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('daftar', $r->body);
        $this->assertStringContainsString('inline', (string) $r->header('Content-Disposition'), 'PDF dibuka di peramban');
        $this->assertSame('nosniff', $r->header('X-Content-Type-Options'));
        $this->assertSame(1, $this->hitung('pengumuman_baca', "pengumuman_id = {$tiga}"));
        $r = $this->ani->get('/beranda');
        $this->assertStringContainsString('data-lencana-pengumuman="1"', $r->body);
        $this->assertStringContainsString('data-lencana-kelas-pengumuman="1"', $r->body);

        // Staf melihat berapa yang sudah membaca, dan siapa yang belum.
        $r = $this->ampu->get("{$this->ka}/pengumuman");
        $this->assertSame(2, substr_count($r->body, '1 dari 1 mahasiswa'));
        $this->assertSame(1, substr_count($r->body, '0 dari 1 mahasiswa'));
        $r = $this->ampu->get("{$this->ka}/pengumuman/{$dua}/pembaca");
        $this->assertSame(1, preg_match('#data-pembaca-belum.*?</table>#s', $r->body, $m));
        $this->assertStringContainsString('Mahasiswa Ani', $m[0]);
        $r = $this->ampu->get("{$this->ka}/pengumuman/{$satu}/pembaca");
        $this->assertSame(1, preg_match('#data-pembaca-sudah.*?</table>#s', $r->body, $m));
        $this->assertStringContainsString('Mahasiswa Ani', $m[0]);
        $this->assertStringNotContainsString('data-pembaca-belum', $r->body);
        // Halaman mata kuliah: hitungan per kelas untuk pengumuman semua kelas.
        $r = $this->ampu->get("{$this->mt}/pengumuman/{$dua}");
        $this->assertStringContainsString('data-pembaca-kelas="' . $this->d['kelasXA'] . '"', $r->body);
        $this->assertStringContainsString('data-pembaca-kelas="' . $this->d['kelasXB'] . '"', $r->body);

        // Yang terakhir dibaca: lencana hilang sama sekali. Membaca tidak menulis log audit.
        $this->assertSame(200, $this->ani->get("{$this->ka}/pengumuman/{$dua}")->status);
        foreach (['/beranda', $this->ka, "{$this->ka}/pengumuman"] as $jalur) {
            $r = $this->ani->get($jalur);
            $this->assertStringNotContainsString('data-lencana-pengumuman', $r->body, $jalur);
            $this->assertStringNotContainsString('data-belum-dibaca', $r->body, $jalur);
        }
        $this->assertSame(0, $this->hitung('log_audit', "pelaku_id = '{$this->d['mhsA']['id']}'"));

        // Ekspor data sendiri: mahasiswa — yang dibukanya; pengampu — yang ditulisnya, dengan isinya.
        $j = $this->kirim($this->ani, '/data-saya/unduh')->json();
        $this->assertCount(3, $j['pengumuman_dibaca']);
        $this->assertSame(['UJX101'], array_values(array_unique(array_column($j['pengumuman_dibaca'], 'mata_kuliah'))));
        $this->assertSame([], $j['pengumuman_dibuat']);
        $j = $this->kirim($this->ampu, '/data-saya/unduh')->json();
        $this->assertSame([], $j['pengumuman_dibaca']);
        $this->assertCount(3, $j['pengumuman_dibuat']);
        $this->assertSame(['pertemuan', 'mata_kuliah', 'kelas'], array_column($j['pengumuman_dibuat'], 'sasaran'));
        $this->assertSame('Pertemuan 2.', $j['pengumuman_dibuat'][0]['isi']);
        $this->assertSame(2, $j['pengumuman_dibuat'][0]['pertemuan']);
    }

    public function testSuntingMenyimpanTeksLamaDiAuditDanTidakMembuatnyaBelumDibaca(): void
    {
        $this->siap();
        $id = $this->buatPengumuman($this->ampu, $this->ka, ['judul' => 'Judul awal', 'isi' => 'Teks awal.']);
        $al = "{$this->ka}/pengumuman/{$id}";

        // Sunting selagi draf: tersimpan di audit, tetapi bukan "diubah" bagi mahasiswa.
        $this->assertSame(303, $this->kirim($this->ampu, $al, ['judul' => 'Judul kedua', 'isi' => 'Teks kedua.', 'pertemuan' => ''])->status);
        $audit = $this->audit('pengumuman.diubah');
        $this->assertCount(1, $audit);
        $this->assertSame('Judul awal', $audit[0]['sebelum']['judul']);
        $this->assertSame('Teks awal.', $audit[0]['sebelum']['isi']);
        $this->assertSame('Teks kedua.', $audit[0]['sesudah']['isi']);
        $this->assertFalse($audit[0]['sesudah']['sudah_tampil']);
        $this->assertSame(1, $this->hitung('pengumuman', "id = {$id} AND disunting_pada IS NULL"));

        $this->assertSame(303, $this->kirim($this->ampu, "{$al}/status", ['tindakan' => 'terbitkan'])->status);
        $r = $this->ani->get($al);
        $this->assertStringContainsString('Teks kedua.', $r->body);
        $this->assertStringNotContainsString('data-diubah', $r->body);
        $this->assertStringNotContainsString('Teks awal.', $r->body);

        // Sunting sesudah tampil: teks lama di audit, tanda "Diubah" bagi mahasiswa, tetap terbaca.
        $r = $this->kirim($this->ampu, $al, ['judul' => 'Judul ketiga', 'isi' => 'Teks ketiga.', 'pertemuan' => '5']);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith('?pesan=disimpan', (string) $r->header('Location'));
        $audit = $this->audit('pengumuman.diubah');
        $this->assertCount(2, $audit);
        $this->assertSame('Judul kedua', $audit[1]['sebelum']['judul']);
        $this->assertSame('Teks kedua.', $audit[1]['sebelum']['isi']);
        $this->assertTrue($audit[1]['sesudah']['sudah_tampil']);
        $this->assertSame((string) $this->d['pengampuX']['id'], $audit[1]['pelaku_id']);
        $this->assertSame((string) $this->d['kelasXA'], (string) $audit[1]['class_id']);
        $r = $this->ani->get($al);
        $this->assertStringContainsString('Teks ketiga.', $r->body);
        $this->assertStringContainsString('data-diubah', $r->body);
        $this->assertStringNotContainsString('Teks kedua.', $r->body, 'teks lama tidak tampil bagi mahasiswa');
        $this->assertStringNotContainsString('data-lencana-pengumuman', $this->ani->get('/beranda')->body, 'sunting tidak membuatnya belum dibaca');
        $this->assertSame(1, $this->hitung('pengumuman_baca'));
        // Pengumumannya sekarang menunjuk pertemuan 5.
        $this->assertSame(1, preg_match('#data-pengumuman-pertemuan.*?</ul>#s', $this->ani->get($this->ka)->body, $m));
        $this->assertStringContainsString('Judul ketiga', $m[0]);
        // Teks lama hanya ada di log audit, yang hanya dibuka superadmin.
        $this->assertStringNotContainsString('Teks kedua.', $this->ampu->get($al)->body);
        $this->assertSame(403, $this->ampu->get('/audit')->status);
        $this->assertStringContainsString('pengumuman.diubah', $this->sebagai($this->d['superadmin'])->get('/audit')->body);

        // Tanpa perubahan: tidak ada baris audit baru.
        $r = $this->kirim($this->ampu, $al, ['judul' => 'Judul ketiga', 'isi' => 'Teks ketiga.', 'pertemuan' => '5']);
        $this->assertStringEndsWith('?pesan=sama', (string) $r->header('Location'));
        $this->assertCount(2, $this->audit('pengumuman.diubah'));

        // Isian yang ditolak tidak mengubah apa pun.
        $sidik = $this->sidik();
        foreach ([
            ['judul' => '', 'isi' => 'x', 'pertemuan' => ''],
            ['judul' => str_repeat('j', 191), 'isi' => 'x', 'pertemuan' => ''],
            ['judul' => 'x', 'isi' => "  \n ", 'pertemuan' => ''],
            ['judul' => 'x', 'isi' => str_repeat('i', 20001), 'pertemuan' => ''],
            ['judul' => 'x', 'isi' => 'x', 'pertemuan' => '17'],
        ] as $isian) {
            $this->assertSame(422, $this->kirim($this->ampu, $al, $isian)->status, json_encode(array_map('strlen', $isian)));
            $this->assertSame(422, $this->kirim($this->ampu, "{$this->ka}/pengumuman", $isian)->status);
        }
        // Pengumuman untuk semua kelas tidak bisa menunjuk satu pertemuan, dan tingkatnya tetap.
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman", ['judul' => 'x', 'isi' => 'x', 'pertemuan' => '2'])->status);
        $this->assertSame($sidik, $this->sidik());
        $this->assertSame(404, $this->ampu->get("{$this->mt}/pengumuman/{$id}")->status, 'pengumuman kelas tidak ada di alamat mata kuliah');
    }

    public function testSiapaYangMenulisDanMengubahMenurutTingkatnya(): void
    {
        $this->siap();
        $ajar = $this->sebagai($this->d['pengajarA']);
        $umum = $this->buatPengumuman($this->ampu, $this->mt, ['judul' => 'Dari pengampu'], true);
        $kls  = $this->buatPengumuman($ajar, $this->ka, ['judul' => 'Dari pengajar'], true);
        $this->assertSame((string) $this->d['pengajarA']['id'], $this->audit('pengumuman.dibuat')[1]['pelaku_id']);

        // Pengajar: menulis untuk kelasnya; pengumuman mata kuliah hanya dibacanya.
        $sidik = $this->sidik();
        $this->assertSame(403, $ajar->get("{$this->mt}/pengumuman/baru")->status);
        $this->assertSame(403, $this->kirim($ajar, "{$this->mt}/pengumuman", ['judul' => 'x', 'isi' => 'x'])->status);
        foreach (["{$this->mt}/pengumuman/{$umum}", "{$this->ka}/pengumuman/{$umum}"] as $al) {
            $this->assertSame(200, $ajar->get($al)->status);
            $this->assertStringContainsString('data-hanya-baca', $ajar->get($al)->body);
            $this->assertSame(403, $this->kirim($ajar, $al, ['judul' => 'x', 'isi' => 'x'])->status);
            $this->assertSame(403, $this->kirim($ajar, "{$al}/status", ['tindakan' => 'sematkan'])->status);
            $this->assertSame(403, $this->unggah($ajar, "{$al}/lampiran", [], 'a.pdf', self::pdf())->status);
            $this->assertSame(403, $this->kirim($ajar, "{$al}/lampiran/1/lepas")->status);
        }
        $this->assertSame($sidik, $this->sidik(), 'penolakan mengubah data');
        // Pengampu dan superadmin mengubah pengumuman kelas buatan pengajar.
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kls}/status", ['tindakan' => 'sematkan'])->status);
        $this->assertSame(303, $this->kirim($this->sebagai($this->d['superadmin']), "{$this->ka}/pengumuman/{$kls}", ['judul' => 'Dari pengajar', 'isi' => 'Dirapikan admin.', 'pertemuan' => ''])->status);

        // Kelas yang diarsipkan dan tahun yang tidak aktif: hanya dibaca.
        $arsip = "/kelas/{$this->d['kelasXArsip']}";
        $this->assertSame(200, $this->ampu->get("{$arsip}/pengumuman")->status);
        $this->assertStringNotContainsString('data-tambah-pengumuman', $this->ampu->get("{$arsip}/pengumuman")->body);
        $this->assertSame(403, $this->ampu->get("{$arsip}/pengumuman/baru")->status);
        $this->assertSame(403, $this->kirim($this->ampu, "{$arsip}/pengumuman", ['judul' => 'x', 'isi' => 'x'])->status);
        $this->isiLangsung($this->d['matkulX'], $this->d['tahunLama'], 'Lama');
        $lama = "/mata-kuliah/{$this->d['matkulX']}/{$this->d['tahunLama']}";
        $this->assertSame(200, $this->ampu->get("{$lama}/pengumuman")->status);
        $this->assertSame(403, $this->kirim($this->ampu, "{$lama}/pengumuman", ['judul' => 'x', 'isi' => 'x'])->status);
        $this->assertSame(403, $this->kirim($this->ampu, "/kelas/{$this->d['kelasXLama']}/pengumuman", ['judul' => 'x', 'isi' => 'x'])->status);
        // Mata kuliah yang belum disiapkan belum bisa diberi pengumuman.
        $y = "/mata-kuliah/{$this->d['matkulY']}/{$this->d['tahun']}";
        $ampuY = $this->sebagai($this->d['pengampuY']);
        $this->assertStringContainsString('data-belum-disiapkan', $ampuY->get("{$y}/pengumuman")->body);
        $this->assertSame(422, $this->kirim($ampuY, "{$y}/pengumuman", ['judul' => 'x', 'isi' => 'x'])->status);
        $this->assertSame(2, $this->hitung('pengumuman'));
    }

    public function testSematanPalingBanyakTigaPerKelasDanTigaPerMataKuliahDanArsipMelepasnya(): void
    {
        $this->siap();
        $kelas = $matkul = [];
        for ($i = 1; $i <= 4; $i++) {
            $kelas[$i]  = $this->buatPengumuman($this->ampu, $this->ka, ['judul' => "Kelas ke-{$i}"], true);
            $matkul[$i] = $this->buatPengumuman($this->ampu, $this->mt, ['judul' => "Matkul ke-{$i}"], true);
        }
        // Urutan tanpa sematan: yang terbaru lebih dulu.
        $urut = function (): array {
            preg_match_all('/data-pengumuman-id="(\d+)"/', $this->ani->get("{$this->ka}/pengumuman")->body, $m);

            return array_map('intval', $m[1]);
        };
        $this->assertSame($matkul[4], $urut()[0]);

        foreach ([1, 2, 3] as $i) {
            $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[$i]}/status", ['tindakan' => 'sematkan'])->status);
            $this->assertSame(303, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$matkul[$i]}/status", ['tindakan' => 'sematkan'])->status);
        }
        // Yang keempat ditolak di tiap sasaran — batas kelas dan batas mata kuliah dihitung terpisah.
        $r = $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[4]}/status", ['tindakan' => 'sematkan']);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('Sudah ada 3 pengumuman yang disematkan', $r->body);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$matkul[4]}/status", ['tindakan' => 'sematkan'])->status);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[1]}/status", ['tindakan' => 'sematkan'])->status, 'sudah disematkan');
        $this->assertSame(6, $this->hitung('pengumuman', 'disematkan = 1'));
        $this->assertCount(6, $this->audit('pengumuman.disematkan'));
        // Keenam yang disematkan tampil sebelum dua yang tidak.
        $this->assertEqualsCanonicalizing([$kelas[4], $matkul[4]], array_slice($urut(), 6));
        $this->assertSame(6, substr_count($this->ani->get("{$this->ka}/pengumuman")->body, 'data-disematkan'));

        // Mengarsipkan melepas sematan, dan tempatnya bisa dipakai yang lain.
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[1]}/status", ['tindakan' => 'arsipkan'])->status);
        $this->assertSame(1, $this->hitung('pengumuman', "id = {$kelas[1]} AND disematkan = 0 AND status = 'ARSIP'"));
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[4]}/status", ['tindakan' => 'sematkan'])->status);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->ka}/pengumuman/{$kelas[1]}/status", ['tindakan' => 'sematkan'])->status, 'arsip tidak bisa disematkan');
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$matkul[1]}/status", ['tindakan' => 'lepas_semat'])->status);
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$matkul[1]}/status", ['tindakan' => 'lepas_semat'])->status);
        $this->assertCount(1, $this->audit('pengumuman.semat_dilepas'));

        // Draf dan terjadwal boleh disematkan; sematannya tidak membuatnya terlihat.
        $draf = $this->buatPengumuman($this->ampu, $this->mt, ['judul' => 'Draf tersemat']);
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->mt}/pengumuman/{$draf}/status", ['tindakan' => 'sematkan'])->status);
        $this->assertNotContains($draf, $urut());
    }

    public function testLampiranPalingBanyakLimaDilepasTanpaDihapusDanJenisnyaDiperiksa(): void
    {
        $this->siap();
        $id = $this->buatPengumuman($this->ampu, $this->ka, ['judul' => 'Berlampiran'], true, ['satu.pdf', self::pdf('LAMPIRAN-1')]);
        $al = "{$this->ka}/pengumuman/{$id}";
        foreach ([2 => ['dua.zip', self::zip()], 3 => ['tiga.png', self::gambar('png')], 4 => ['empat.docx', self::zip([], 'docx')], 5 => ['lima.pdf', self::pdf('LAMPIRAN-5')]] as $n => [$nama, $isi]) {
            $r = $this->unggah($this->ampu, "{$al}/lampiran", [], $nama, $isi);
            $this->assertSame(303, $r->status, $nama . ': ' . substr(strip_tags($r->body), 0, 200));
            $this->assertSame(1, $this->hitung('pengumuman_lampiran', "pengumuman_id = {$id} AND nomor = {$n}"));
        }
        $this->assertCount(5, $this->audit('pengumuman.lampiran_ditambah'));
        // Yang keenam ditolak, dan berkasnya tidak tertinggal sebagai baris dokumen.
        $dok = $this->hitung('dokumen');
        $r   = $this->unggah($this->ampu, "{$al}/lampiran", [], 'enam.pdf', self::pdf());
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('sudah punya 5 lampiran', $r->body);
        $this->assertStringNotContainsString('data-form-lampiran', $this->ampu->get($al)->body);
        // Jenis yang tidak diizinkan dan isi yang tidak cocok dengan namanya ditolak.
        $this->assertSame(303, $this->kirim($this->ampu, "{$al}/lampiran/5/lepas")->status);
        $this->assertSame(422, $this->unggah($this->ampu, "{$al}/lampiran", [], 'skrip.html', '<script>alert(1)</script>')->status);
        $this->assertSame(422, $this->unggah($this->ampu, "{$al}/lampiran", [], 'palsu.pdf', 'bukan pdf')->status);
        $this->assertSame(422, $this->kirim($this->ampu, "{$al}/lampiran")->status, 'tanpa berkas');
        $this->assertSame($dok, $this->hitung('dokumen'));

        // Mahasiswa: empat yang terpasang; nomor 5 yang dilepas tidak ada lagi baginya.
        $r = $this->ani->get($al);
        foreach (['satu.pdf', 'dua.zip', 'tiga.png', 'empat.docx'] as $nama) {
            $this->assertStringContainsString($nama, $r->body);
        }
        $this->assertStringNotContainsString('lima.pdf', $r->body);
        $this->assertSame(404, $this->ani->get("{$al}/lampiran/5")->status);
        $this->assertSame(404, $this->ani->get("{$al}/lampiran/6")->status);
        $r = $this->ani->get("{$al}/lampiran/2");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('attachment', (string) $r->header('Content-Disposition'), 'ZIP diunduh, tidak dibuka di peramban');
        $this->assertStringContainsString('inline', (string) $this->ani->get("{$al}/lampiran/3")->header('Content-Disposition'));
        // Dilepas ≠ dihapus: barisnya dan berkasnya tetap ada, staf tetap membukanya, auditnya tercatat.
        $this->assertSame(5, $this->hitung('pengumuman_lampiran', "pengumuman_id = {$id}"));
        $this->assertSame(1, $this->hitung('pengumuman_lampiran', "pengumuman_id = {$id} AND nomor = 5 AND dilepas_pada IS NOT NULL AND dilepas_oleh = '{$this->d['pengampuX']['id']}'"));
        $r = $this->ampu->get("{$al}/lampiran/5");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('LAMPIRAN-5', $r->body);
        $this->assertStringContainsString('data-dilepas', $this->ampu->get($al)->body);
        $this->assertCount(1, $this->audit('pengumuman.lampiran_dilepas'));
        $this->assertSame(404, $this->kirim($this->ampu, "{$al}/lampiran/5/lepas")->status, 'tidak bisa dilepas dua kali');
        $this->assertSame(404, $this->kirim($this->ampu, "{$al}/lampiran/9/lepas")->status);
        // Tempat yang kosong bisa diisi lagi; nomor tidak pernah dipakai ulang.
        $this->assertSame(303, $this->unggah($this->ampu, "{$al}/lampiran", [], 'pengganti.pdf', self::pdf('LAMPIRAN-6'))->status);
        $this->assertSame(1, $this->hitung('pengumuman_lampiran', "pengumuman_id = {$id} AND nomor = 6 AND dilepas_pada IS NULL"));
        $this->assertStringContainsString('LAMPIRAN-6', $this->ani->get("{$al}/lampiran/6")->body);
        // Tidak ada rute yang menerima id dokumen.
        $dokId = (int) $this->db->query('SELECT MAX(id) AS n FROM dokumen')->fetch_assoc()['n'];
        foreach (["/dokumen/{$dokId}", "/berkas/{$dokId}", "{$this->ka}/dokumen/{$dokId}"] as $jalur) {
            $this->assertSame(404, $this->ampu->get($jalur)->status, $jalur);
        }
    }

    public function testLencanaTugasDiDaftarKelasMahasiswa(): void
    {
        $this->siap();
        $kartu = fn (): string => $this->ani->get('/beranda')->body;
        $this->assertStringNotContainsString('data-lencana-kelas-tugas', $kartu());

        $terbuka  = $this->buatTugas($this->ampu, $this->ka, ['judul' => 'Terbuka'], true);
        $draf     = $this->buatTugas($this->ampu, $this->ka, ['judul' => 'Draf']);
        $belum    = $this->buatTugas($this->ampu, $this->ka, ['judul' => 'Belum buka'], true);
        $lewat    = $this->buatTugas($this->ampu, $this->ka, ['judul' => 'Sudah lewat'], true);
        $telat    = $this->buatTugas($this->ampu, $this->mt, ['judul' => 'Masih menerima terlambat', 'terima_terlambat' => '1'], true);
        $kelasLain = $this->buatTugas($this->ampu, "/kelas/{$this->d['kelasXB']}", ['judul' => 'Milik XB'], true);
        $this->bukaTugas($terbuka, $this->d['kelasXA']);
        $this->bukaTugas($draf, $this->d['kelasXA']);
        $this->bukaTugas($belum, $this->d['kelasXA'], '+1 day', '+2 day');
        $this->bukaTugas($lewat, $this->d['kelasXA'], '-3 day', '-1 day');
        $this->bukaTugas($telat, $this->d['kelasXA'], '-3 day', '-1 day', '+1 day');
        $this->bukaTugas($kelasLain, $this->d['kelasXB']);

        // Terhitung: yang terbuka, dan yang lewat tenggat tetapi masih menerima kiriman terlambat.
        $this->assertStringContainsString('data-lencana-kelas-tugas="2"', $kartu());
        $this->assertStringNotContainsString('data-lencana-kelas-tugas', $this->ampu->get('/beranda')->body, 'staf tidak punya lencana tugas');
        // Perpanjangan untuk Ani membuka lagi tugas yang sudah lewat.
        [$t, $j] = self::wib('+2 day');
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/tugas/{$lewat}/mahasiswa/{$this->d['mhsA']['id']}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Sakit'])->status);
        $this->assertStringContainsString('data-lencana-kelas-tugas="3"', $kartu());
        // Sesudah dikirim, tugas itu tidak dihitung lagi.
        $this->assertSame(303, $this->kirim($this->ani, "{$this->ka}/tugas/{$terbuka}/kiriman", ['teks' => 'Jawaban'])->status);
        $this->assertStringContainsString('data-lencana-kelas-tugas="2"', $kartu());
        $this->assertSame(303, $this->kirim($this->ani, "{$this->ka}/tugas/{$telat}/kiriman", ['teks' => 'Jawaban'])->status);
        $this->assertSame(303, $this->kirim($this->ani, "{$this->ka}/tugas/{$lewat}/kiriman", ['teks' => 'Jawaban'])->status);
        $this->assertStringNotContainsString('data-lencana-kelas-tugas', $kartu());
        // Budi (XB) hanya menghitung tugas kelasnya dan tugas mata kuliah yang dibuka untuk kelasnya.
        $this->assertStringContainsString('data-lencana-kelas-tugas="1"', $this->sebagai($this->d['mhsB'])->get('/beranda')->body);
    }
}
