<?php

declare(strict_types=1);

namespace Tests\Presensi;

use Lokandita\Auth\Testing\Http;
use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Tahap K6 — presensi (SPEC-LOKAKELAS.md §10; KONTRAK.md §30), lewat HTTP sungguhan ke
 * lokakelas-tes dengan MySQL dan roster sungguhan.
 *
 * Yang TIDAK bisa dibuktikan di sini: bahwa seorang dosen mengisi satu pertemuan di ponsel
 * sungguhan dalam waktu singkat, dan bahwa Excel membuka CSV-nya dengan benar — gerbang pemilik.
 */
final class PresensiTest extends KelasCase
{
    /**
     * dunia() dengan mata kuliah X disiapkan di tahun aktif dan mahasiswa tambahan di kelas XA.
     *
     * @param list<string> $tambahan nama mahasiswa tambahan kelas XA
     *
     * @return array<string, mixed> ditambah 'a' (alamat kelas XA), 'p' (alamat presensinya), 'm' (mahasiswa tambahan)
     */
    private function duniaPresensi(array $tambahan = ['Mahasiswa Cici', 'Mahasiswa Dodi']): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $d['m'] = [];
        foreach ($tambahan as $nama) {
            $u        = $this->user('mahasiswa', $nama);
            $d['m'][] = $u;
            RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $u['id']);
        }
        $d['a'] = "/kelas/{$d['kelasXA']}";
        $d['p'] = "{$d['a']}/presensi";

        return $d;
    }

    private function jumlah(string $tabel, string $syarat = '1 = 1'): int
    {
        return (int) $this->db->query("SELECT COUNT(*) AS n FROM {$tabel} WHERE {$syarat}")->fetch_assoc()['n'];
    }

    /**
     * Status seorang mahasiswa pada lembar pertemuan $nomor kelas itu, langsung dari lokakelas_test.
     *
     * @return array{status: ?string, keterangan: string}|null null = tidak ada baris
     */
    private function statusBaris(int $kelasId, int $nomor, string $userId): ?array
    {
        return $this->db->query("SELECT pr.status, pr.keterangan FROM presensi pr JOIN lembar_presensi l ON l.id = pr.lembar_id JOIN pertemuan p ON p.id = l.pertemuan_id
            WHERE l.class_id = {$kelasId} AND p.nomor = {$nomor} AND pr.user_id = '{$userId}'")->fetch_assoc();
    }

    /**
     * Riwayat seorang mahasiswa di semua lembar, terlama lebih dulu.
     *
     * @return list<array<string, mixed>>
     */
    private function riwayat(string $userId): array
    {
        return $this->db->query("SELECT r.* FROM presensi_riwayat r JOIN presensi pr ON pr.id = r.presensi_id WHERE pr.user_id = '{$userId}' ORDER BY r.id")->fetch_all(MYSQLI_ASSOC);
    }

    /**
     * Mengirim beberapa POST pada saat yang sama; mengembalikan kode jawabannya menurut urutan masukan.
     *
     * @param list<array{0: array<string, mixed>, 1: string, 2: array<string, string>}> $permintaan [pengguna, jalur, isian]
     *
     * @return list<int>
     */
    private function serentak(array $permintaan): array
    {
        $multi = curl_multi_init();
        $h     = [];
        foreach ($permintaan as [$u, $jalur, $isian]) {
            $http = $this->sebagai($u);
            $csrf = $this->csrf($http);
            $kuki = [];
            foreach ($http->cookies as $n => $v) {
                $kuki[] = "{$n}={$v}";
            }
            $c = curl_init(rtrim((string) getenv('APP_TES_URL'), '/') . $jalur);
            curl_setopt_array($c, [
                CURLOPT_POST => true, CURLOPT_POSTFIELDS => http_build_query($isian + ['csrf' => $csrf]), CURLOPT_RETURNTRANSFER => true, CURLOPT_HEADER => true, CURLOPT_TIMEOUT => 20,
                CURLOPT_HTTPHEADER => ['X-Forwarded-Proto: https', 'X-Forwarded-For: ' . $http->ip, 'Cookie: ' . implode('; ', $kuki)],
            ]);
            curl_multi_add_handle($multi, $c);
            $h[] = $c;
        }
        do {
            curl_multi_exec($multi, $jalan);
            curl_multi_select($multi, 0.2);
        } while ($jalan > 0);

        return array_map(static fn ($c): int => (int) curl_getinfo($c, CURLINFO_RESPONSE_CODE), $h);
    }

    /**
     * Isi ekspor data sendiri; jeda 60 detik per pengguna dihapus dulu dari Redis DB 15.
     *
     * @param array<string, mixed> $pengguna
     *
     * @return array<string, mixed>
     */
    private function dataSaya(Http $http, array $pengguna): array
    {
        $r = new \Redis();
        $u = parse_url((string) getenv('REDIS_URL'));
        $r->connect((string) $u['host'], (int) ($u['port'] ?? 6379));
        if (($u['pass'] ?? '') !== '') {
            $r->auth($u['pass']);
        }
        $this->assertSame(15, (int) ltrim((string) $u['path'], '/'), 'tes hanya memakai Redis DB 15');
        $r->select(15);
        $r->del('ekspor:' . $pengguna['id']);
        $jawab = $this->kirim($http, '/data-saya/unduh');
        $this->assertSame(200, $jawab->status);

        return json_decode($jawab->body, true, 512, JSON_THROW_ON_ERROR);
    }

    /**
     * Gerbang K6: lembar dibuka, "Tandai semua Hadir", lalu yang tidak hadir diubah; setiap
     * perubahan tersimpan — siapa, kapan, dari apa ke apa.
     */
    public function testLembarDibukaDiisiDanSetiapPerubahanTercatat(): void
    {
        $d    = $this->duniaPresensi();
        $ajar = $this->sebagai($d['pengajarA']);
        [$ani, $cici, $dodi] = [(string) $d['mhsA']['id'], (string) $d['m'][0]['id'], (string) $d['m'][1]['id']];
        $l = "{$d['p']}/3";

        // Belum dibuka: halaman menawarkan membukanya; rute isi dijawab seperti yang tidak ada.
        $r = $ajar->get($l);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-lembar-belum', $r->body);
        $this->assertSame(404, $this->isiPresensi($ajar, $d['kelasXA'], 3, $ani, 'HADIR')->status);
        $this->assertSame(404, $this->kirim($ajar, "{$l}/semua-hadir")->status);
        $this->assertSame(404, $ajar->get("{$l}/riwayat")->status);

        // Tanggal di masa depan dan tanggal yang tidak sah ditolak; tidak ada lembar yang dibuat.
        foreach ([self::wib('+1 day')[0], '2026-02-31', 'kemarin', ''] as $salah) {
            $this->assertSame(422, $this->kirim($ajar, $l, ['tanggal' => $salah])->status, "tanggal '{$salah}'");
        }
        $this->assertSame(0, $this->jumlah('lembar_presensi'));

        // Dibuka: satu baris tanpa status untuk tiap mahasiswa AKTIF (bukan yang mengundurkan diri).
        $this->bukaLembar($ajar, $d['kelasXA'], 3);
        $this->assertSame(1, $this->jumlah('lembar_presensi'));
        $this->assertSame(3, $this->jumlah('presensi'));
        $this->assertSame(3, $this->jumlah('presensi', 'status IS NULL'));
        $this->assertNull($this->statusBaris($d['kelasXA'], 3, (string) $d['mhsMundur']['id']));
        $audit = $this->audit('presensi.dibuka');
        $this->assertCount(1, $audit);
        $this->assertEquals(['nomor' => 3, 'tanggal' => self::wib('now')[0], 'mahasiswa' => 3], $audit[0]['sesudah']);
        $this->assertSame((string) $d['pengajarA']['id'], $audit[0]['pelaku_id']);

        // Membuka lagi tidak mengubah apa pun.
        $sebelum = $this->sidik();
        $r       = $this->kirim($ajar, $l, ['tanggal' => self::wib('-1 day')[0]]);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith('?pesan=sudah', (string) $r->header('Location'));
        $this->assertSame($sebelum, $this->sidik());

        // Halaman lembar: ketiga mahasiswa, belum ada status, tanpa yang mengundurkan diri.
        $r = $ajar->get($l);
        $this->assertSame(3, substr_count($r->body, 'data-form-presensi'));
        $this->assertStringContainsString('Mahasiswa Cici', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Mundur', $r->body);
        $this->assertStringNotContainsString(' checked', $r->body);

        // Cici Alpa dengan keterangan — lalu "Tandai semua Hadir" hanya mengisi yang belum berstatus.
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 3, $cici, 'ALPA', "  tanpa   kabar \n")->status);
        $this->assertSame(['status' => 'ALPA', 'keterangan' => 'tanpa kabar'], $this->statusBaris($d['kelasXA'], 3, $cici));
        $r = $this->kirim($ajar, "{$l}/semua-hadir");
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith('?pesan=semua', (string) $r->header('Location'));
        $this->assertSame('HADIR', $this->statusBaris($d['kelasXA'], 3, $ani)['status']);
        $this->assertSame('HADIR', $this->statusBaris($d['kelasXA'], 3, $dodi)['status']);
        $this->assertSame('ALPA', $this->statusBaris($d['kelasXA'], 3, $cici)['status'], 'Tandai semua Hadir menimpa status yang sudah diisi');
        $audit = $this->audit('presensi.semuaHadir');
        $this->assertCount(1, $audit);
        $this->assertSame(2, $audit[0]['sesudah']['ditandai']);
        // Sekali lagi: tidak ada yang tersisa, tidak ada baris baru.
        $sebelum = $this->sidik();
        $this->assertStringEndsWith('?pesan=sama', (string) $this->kirim($ajar, "{$l}/semua-hadir")->header('Location'));
        $this->assertSame($sebelum, $this->sidik());
        // Pengisian pertama bukan koreksi: belum ada baris audit koreksi.
        $this->assertCount(0, $this->audit('presensi.dikoreksi'));

        // Koreksi: Dodi Hadir → Sakit. Keterangan untuk Sakit TIDAK disimpan (tanpa diagnosis).
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 3, $dodi, 'SAKIT', 'demam berdarah')->status);
        $this->assertSame(['status' => 'SAKIT', 'keterangan' => ''], $this->statusBaris($d['kelasXA'], 3, $dodi));
        $this->assertSame(0, $this->jumlah('presensi_riwayat', "keterangan_baru LIKE '%demam%' OR keterangan_lama LIKE '%demam%'"));
        $this->assertSame(0, $this->jumlah('log_audit', "sesudah LIKE '%demam%'"));
        $riwayat = $this->riwayat($dodi);
        $this->assertCount(2, $riwayat);
        $this->assertSame([null, 'HADIR'], [$riwayat[0]['status_lama'], $riwayat[0]['status_baru']]);
        $this->assertSame(['HADIR', 'SAKIT'], [$riwayat[1]['status_lama'], $riwayat[1]['status_baru']]);
        $this->assertSame((string) $d['pengajarA']['id'], $riwayat[1]['oleh']);
        $this->assertSame('0', (string) $riwayat[1]['setelah_batas']);
        $this->assertLessThan(60, abs(time() - (int) strtotime($riwayat[1]['pada'] . ' UTC')));
        $audit = $this->audit('presensi.dikoreksi');
        $this->assertCount(1, $audit);
        // assertEquals: MySQL menyimpan JSON dengan urutan kuncinya sendiri.
        $this->assertEquals(['nomor' => 3, 'user' => $dodi, 'status' => 'HADIR', 'keterangan' => ''], $audit[0]['sebelum']);
        $this->assertEquals(['nomor' => 3, 'user' => $dodi, 'status' => 'SAKIT', 'keterangan' => '', 'setelah_batas' => false], $audit[0]['sesudah']);

        // Hanya keterangan yang berubah: tercatat juga, dari apa ke apa.
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 3, $cici, 'ALPA', 'sudah dihubungi')->status);
        $riwayat = $this->riwayat($cici);
        $this->assertSame(['tanpa kabar', 'sudah dihubungi'], [$riwayat[1]['keterangan_lama'], $riwayat[1]['keterangan_baru']]);

        // Isi yang sama: tidak ada baris baru.
        $sebelum = $this->sidik();
        $r       = $this->isiPresensi($ajar, $d['kelasXA'], 3, $cici, 'ALPA', 'sudah dihubungi');
        $this->assertStringContainsString('?pesan=sama', (string) $r->header('Location'));
        $this->assertSame($sebelum, $this->sidik());

        // Yang ditolak tidak mengubah apa pun: status tak dikenal, keterangan terlalu panjang,
        // mahasiswa kelas lain, id yang tidak ada, nomor pertemuan yang tidak ada.
        $this->assertSame(422, $this->isiPresensi($ajar, $d['kelasXA'], 3, $ani, 'BOLOS')->status);
        $this->assertSame(422, $this->isiPresensi($ajar, $d['kelasXA'], 3, $ani, '')->status);
        $this->assertSame(422, $this->isiPresensi($ajar, $d['kelasXA'], 3, $ani, 'IZIN', str_repeat('k', 101))->status);
        $this->assertSame(404, $this->isiPresensi($ajar, $d['kelasXA'], 3, (string) $d['mhsB']['id'], 'HADIR')->status);
        $this->assertSame(404, $this->isiPresensi($ajar, $d['kelasXA'], 3, (string) $d['mhsMundur']['id'], 'HADIR')->status);
        $this->assertSame(404, $this->isiPresensi($ajar, $d['kelasXA'], 3, '00000000-0000-4000-8000-000000000000', 'HADIR')->status);
        $this->assertSame(404, $ajar->get("{$d['p']}/17")->status);
        $this->assertSame(404, $ajar->get("{$d['p']}/0")->status);
        $this->assertSame($sebelum, $this->sidik());

        // Jalur skrip (public/js/presensi.js): jawaban JSON, dan penolakannya juga JSON.
        $json = ['Accept' => 'application/json'];
        $r    = $ajar->post("{$l}/mahasiswa/{$ani}", ['status' => 'TERLAMBAT', 'keterangan' => 'macet', 'csrf' => $this->csrf($ajar)], $json);
        $this->assertSame(200, $r->status);
        $this->assertSame(['ok' => true, 'berubah' => true, 'status' => 'TERLAMBAT', 'keterangan' => 'macet'], json_decode($r->body, true));
        $this->assertSame(['status' => 'TERLAMBAT', 'keterangan' => 'macet'], $this->statusBaris($d['kelasXA'], 3, $ani));
        $r = $ajar->post("{$l}/mahasiswa/{$ani}", ['status' => 'BOLOS', 'csrf' => $this->csrf($ajar)], $json);
        $this->assertSame(422, $r->status);
        $this->assertFalse(json_decode($r->body, true)['ok']);

        // Halaman riwayat memuat setiap perubahan; halaman lembar menampilkan keadaan sekarang.
        $r = $ajar->get("{$l}/riwayat");
        $this->assertSame(200, $r->status);
        $this->assertSame($this->jumlah('presensi_riwayat'), substr_count($r->body, 'data-riwayat-baris'));
        $this->assertSame(6, $this->jumlah('presensi_riwayat'));
        $this->assertStringContainsString('Pengajar Aminah', $r->body);
        $r = $ajar->get($l);
        $this->assertStringContainsString('data-baris="' . $dodi . '" data-status-sekarang="SAKIT"', $r->body);
        $this->assertStringContainsString('value="sudah dihubungi"', html_entity_decode($r->body));

        // Tidak ada rute yang menghapus: DELETE pada lembar dan pada baris tidak dikenal.
        foreach ([$l, "{$l}/mahasiswa/{$ani}", "{$l}/riwayat"] as $jalur) {
            $this->assertContains($ajar->send('DELETE', $jalur, '', [])->status, [403, 404, 405], "DELETE {$jalur}");
        }
        $this->assertSame(3, $this->jumlah('presensi'));
        $this->assertSame(6, $this->jumlah('presensi_riwayat'));

        // Mata kuliah yang belum disiapkan tidak punya pertemuan: lembarnya tidak ada.
        $this->assertSame(404, $this->sebagai($d['pengampuY'])->get("/kelas/{$d['kelasYA']}/presensi/1")->status);
        $this->assertSame(200, $this->sebagai($d['pengampuY'])->get("/kelas/{$d['kelasYA']}/presensi")->status);
    }

    /**
     * Gerbang K6: koreksi sesudah jendela 7 hari hanya oleh pengampu (dan superadmin), dan tercatat.
     */
    public function testKoreksiSesudahBatasHanyaPengampuDanTercatat(): void
    {
        $d     = $this->duniaPresensi();
        $ajar  = $this->sebagai($d['pengajarA']);
        $ampu  = $this->sebagai($d['pengampuX']);
        $admin = $this->sebagai($d['superadmin']);
        $ani   = (string) $d['mhsA']['id'];
        $l     = "{$d['p']}/4";

        // Membuka lembar bertanggal 8 hari lalu: pengajar ditolak, 7 hari lalu masih boleh.
        $this->assertSame(422, $this->kirim($ajar, "{$d['p']}/5", ['tanggal' => self::wib('-8 day')[0]])->status);
        $this->assertSame(0, $this->jumlah('lembar_presensi'));
        $this->bukaLembar($ajar, $d['kelasXA'], 5, '-7 day');
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 5, $ani, 'HADIR')->status);
        // Pengampu boleh membuka lembar setua apa pun.
        $this->bukaLembar($ampu, $d['kelasXA'], 6, '-30 day');

        $this->bukaLembar($ajar, $d['kelasXA'], 4);
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 4, $ani, 'ALPA')->status);
        $this->assertStringContainsString('data-batas="dalam"', $ajar->get($l)->body);

        // Hari ke-7 sesudah tanggal lembar: pengajar masih boleh.
        $this->mundurkanLembar($d['kelasXA'], 4, 7);
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 4, $ani, 'IZIN', 'lomba')->status);

        // Hari ke-8: pengajar ditolak di setiap rute tulis, lewat form maupun skrip; tidak ada yang berubah.
        $this->mundurkanLembar($d['kelasXA'], 4, 8);
        $sebelum = $this->sidik();
        $r       = $this->isiPresensi($ajar, $d['kelasXA'], 4, $ani, 'HADIR');
        $this->assertSame(403, $r->status);
        $this->assertStringContainsString('batas koreksi', $r->body);
        $r = $ajar->post("{$l}/mahasiswa/{$ani}", ['status' => 'HADIR', 'csrf' => $this->csrf($ajar)], ['Accept' => 'application/json']);
        $this->assertSame(403, $r->status);
        $this->assertFalse(json_decode($r->body, true)['ok']);
        $this->assertSame(403, $this->kirim($ajar, "{$l}/semua-hadir")->status);
        $this->assertSame(403, $this->kirim($ajar, "{$l}/tanggal", ['tanggal' => self::wib('now')[0]])->status);
        $this->assertSame($sebelum, $this->sidik(), 'penolakan sesudah batas mengubah data');
        // Pengajar tetap bisa MEMBACA lembar dan riwayatnya; halamannya tidak menawarkan isian.
        $r = $ajar->get($l);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-batas="lewat"', $r->body);
        $this->assertStringNotContainsString('data-simpan', $r->body);
        $this->assertStringNotContainsString('data-semua-hadir', $r->body);
        $this->assertStringNotContainsString('data-form-tanggal', $r->body);
        $this->assertSame(200, $ajar->get("{$l}/riwayat")->status);

        // Pengampu mengoreksi: diterima, ditandai sesudah batas di riwayat dan di log audit.
        $this->assertSame(303, $this->isiPresensi($ampu, $d['kelasXA'], 4, $ani, 'HADIR')->status);
        $this->assertSame(['status' => 'HADIR', 'keterangan' => ''], $this->statusBaris($d['kelasXA'], 4, $ani));
        $riwayat = array_values(array_filter($this->riwayat($ani), static fn (array $r): bool => (int) $r['setelah_batas'] === 1));
        $this->assertCount(1, $riwayat);
        $this->assertSame(['IZIN', 'HADIR', 'lomba', '', (string) $d['pengampuX']['id']], [$riwayat[0]['status_lama'], $riwayat[0]['status_baru'], $riwayat[0]['keterangan_lama'], $riwayat[0]['keterangan_baru'], $riwayat[0]['oleh']]);
        $audit = $this->audit('presensi.dikoreksi');
        $akhir = end($audit);
        $this->assertTrue($akhir['sesudah']['setelah_batas']);
        $this->assertSame((string) $d['pengampuX']['id'], $akhir['pelaku_id']);
        $this->assertSame('IZIN', $akhir['sebelum']['status']);
        $this->assertStringContainsString('data-setelah-batas', $ampu->get("{$l}/riwayat")->body);
        // Superadmin juga.
        $this->assertSame(303, $this->isiPresensi($admin, $d['kelasXA'], 4, $ani, 'TERLAMBAT')->status);
        $this->assertSame(2, $this->jumlah('presensi_riwayat', 'setelah_batas = 1'));

        // Tanggal lembar: hanya pengampu dan superadmin; tidak boleh di masa depan; tercatat.
        $this->assertSame(422, $this->kirim($ampu, "{$l}/tanggal", ['tanggal' => self::wib('+1 day')[0]])->status);
        $r = $this->kirim($ampu, "{$l}/tanggal", ['tanggal' => self::wib('-2 day')[0]]);
        $this->assertSame(303, $r->status);
        $audit = $this->audit('presensi.tanggal');
        $this->assertCount(1, $audit);
        $this->assertSame([self::wib('-8 day')[0], self::wib('-2 day')[0]], [$audit[0]['sebelum']['tanggal'], $audit[0]['sesudah']['tanggal']]);
        // Dengan tanggal baru, pengajar kembali di dalam jendelanya.
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 4, $ani, 'HADIR')->status);
        $akhir = $this->riwayat($ani);
        $this->assertSame('0', (string) end($akhir)['setelah_batas']);

        // Kelas yang diarsipkan dan tahun yang tidak aktif: hanya dibaca, juga bagi pengampu.
        foreach ([$d['kelasXArsip'], $d['kelasXLama']] as $kelas) {
            $sebelum = $this->sidik();
            $this->assertSame(403, $this->kirim($ampu, "/kelas/{$kelas}/presensi/1", ['tanggal' => self::wib('now')[0]])->status);
            $this->assertSame(200, $ampu->get("/kelas/{$kelas}/presensi")->status);
            $this->assertSame($sebelum, $this->sidik());
        }
    }

    /**
     * Mahasiswa yang masuk sesudah lembar dibuka tampil tanpa status; yang pindah membawa barisnya
     * ke rekap kelas baru (dihitung satu kali per pertemuan); yang keluar kehilangan akses dan
     * barisnya tetap.
     */
    public function testMasukKemudianPindahKelasDanKeluar(): void
    {
        $d     = $this->duniaPresensi(['Mahasiswa Cici']);
        $ajarA = $this->sebagai($d['pengajarA']);
        $ajarB = $this->sebagai($d['pengajarB']);
        [$ani, $cici] = [(string) $d['mhsA']['id'], (string) $d['m'][0]['id']];
        $b = "/kelas/{$d['kelasXB']}/presensi";

        $this->bukaLembar($ajarA, $d['kelasXA'], 1, '-2 day');
        $this->bukaLembar($ajarA, $d['kelasXA'], 2, '-1 day');
        $this->assertSame(303, $this->kirim($ajarA, "{$d['p']}/1/semua-hadir")->status);
        $this->assertSame(303, $this->isiPresensi($ajarA, $d['kelasXA'], 2, $ani, 'HADIR')->status);
        $this->assertSame(303, $this->isiPresensi($ajarA, $d['kelasXA'], 2, $cici, 'IZIN', 'acara keluarga')->status);

        // Eko masuk kelas XA SESUDAH kedua lembar dibuka: tampil di lembar tanpa status dan tanpa
        // baris; GET tidak menulis apa pun; barisnya baru ada saat diisi.
        $eko = $this->user('mahasiswa', 'Mahasiswa Eko');
        RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $eko['id']);
        $sebelum = $this->sidik();
        $r       = $ajarA->get("{$d['p']}/1");
        $this->assertStringContainsString('Mahasiswa Eko', $r->body);
        $this->assertSame(1, substr_count($r->body, 'data-masuk-kemudian'));
        $this->assertSame($sebelum, $this->sidik(), 'membuka lembar (GET) menulis sesuatu');
        $this->assertNull($this->statusBaris($d['kelasXA'], 1, (string) $eko['id']));
        $this->assertSame(303, $this->isiPresensi($ajarA, $d['kelasXA'], 1, (string) $eko['id'], 'ALPA')->status);
        $this->assertSame('ALPA', $this->statusBaris($d['kelasXA'], 1, (string) $eko['id'])['status']);
        $this->assertSame(0, substr_count($ajarA->get("{$d['p']}/1")->body, 'data-masuk-kemudian'));
        // "Tandai semua Hadir" di lembar 2 juga mengisi Eko, yang belum punya baris di sana.
        $this->assertSame(303, $this->kirim($ajarA, "{$d['p']}/2/semua-hadir")->status);
        $this->assertSame('HADIR', $this->statusBaris($d['kelasXA'], 2, (string) $eko['id'])['status']);

        // Kelas XB membuka pertemuan 2 dan 3. Cici dipindah ke XB.
        $this->bukaLembar($ajarB, $d['kelasXB'], 2, '-1 day');
        $this->bukaLembar($ajarB, $d['kelasXB'], 3);
        $this->roster->query("UPDATE enrollments SET class_id = {$d['kelasXB']} WHERE user_id = '{$cici}'");

        // Pada permintaan berikutnya Cici mahasiswa XB: kelas lama tertutup, rekapnya memuat baris kelas lama.
        $http = $this->sebagai($d['m'][0]);
        $this->assertSame(404, $http->get($d['p'])->status);
        $r = $http->get($b);
        $this->assertSame(200, $r->status);
        $this->assertSame(2, substr_count($r->body, 'data-kelas-lain'));
        $this->assertStringContainsString('data-jumlah="HADIR">1<', $r->body);
        $this->assertStringContainsString('data-jumlah="IZIN">1<', $r->body);
        $this->assertStringContainsString('acara keluarga', $r->body);
        $this->assertStringContainsString('data-persen>6,25%<', $r->body);

        // Di lembar XB pertemuan 2 Cici tampil sebagai yang masuk kemudian. Begitu pengajar B
        // mengisinya, baris kelas BARU yang dihitung — pertemuan 2 tetap dihitung satu kali.
        $this->assertStringContainsString('Mahasiswa Cici', $ajarB->get("{$b}/2")->body);
        $this->assertSame(303, $this->isiPresensi($ajarB, $d['kelasXB'], 2, $cici, 'ALPA')->status);
        $r = $http->get($b);
        $this->assertSame(1, substr_count($r->body, 'data-kelas-lain'));
        $this->assertStringContainsString('data-jumlah="IZIN">0<', $r->body);
        $this->assertStringContainsString('data-jumlah="ALPA">1<', $r->body);
        $this->assertStringContainsString('data-jumlah="HADIR">1<', $r->body);
        // Baris kelas lama tidak berubah dan tidak hilang.
        $this->assertSame(['status' => 'IZIN', 'keterangan' => 'acara keluarga'], $this->statusBaris($d['kelasXA'], 2, $cici));

        // Pengajar B melihat rekap Cici (dengan baris kelas lama), tetapi lembar kelas XA tetap bukan haknya.
        $r = $ajarB->get("{$b}/mahasiswa/{$cici}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-kelas-lain', $r->body);
        $this->assertSame(404, $ajarB->get("{$d['p']}/2")->status);
        $this->assertSame(404, $ajarB->get("{$d['p']}/mahasiswa/{$cici}")->status);

        // Pengajar A masih melihat Cici di lembar dan rekap kelas lamanya, bertanda tidak lagi di kelas ini,
        // dan masih dapat mengoreksi barisnya di lembar itu.
        $r = $ajarA->get($d['p']);
        $this->assertStringContainsString('Mahasiswa Cici', $r->body);
        $this->assertSame(1, substr_count($r->body, 'data-tidak-aktif'));
        $this->assertSame(1, substr_count($ajarA->get("{$d['p']}/2")->body, 'data-tidak-aktif'));
        $this->assertSame(200, $ajarA->get("{$d['p']}/mahasiswa/{$cici}")->status);
        $this->assertSame(303, $this->isiPresensi($ajarA, $d['kelasXA'], 2, $cici, 'SAKIT')->status);
        // Tetapi tidak di lembar XA yang tidak pernah memuatnya sesudah ia pindah.
        $this->bukaLembar($ajarA, $d['kelasXA'], 3);
        $this->assertSame(404, $this->isiPresensi($ajarA, $d['kelasXA'], 3, $cici, 'HADIR')->status);
        $this->assertStringNotContainsString('Mahasiswa Cici', $ajarA->get("{$d['p']}/3")->body);

        // Ani keluar dari roster: aksesnya hilang pada permintaan berikutnya, barisnya tetap.
        $this->roster->query("UPDATE enrollments SET status = 'MENGUNDURKAN_DIRI' WHERE user_id = '{$ani}'");
        $this->assertSame(404, $this->sebagai($d['mhsA'])->get($d['p'])->status);
        $this->assertSame('HADIR', $this->statusBaris($d['kelasXA'], 1, $ani)['status']);
        $r = $ajarA->get($d['p']);
        $this->assertStringContainsString('Mahasiswa Ani', $r->body);
        $this->assertSame(2, substr_count($r->body, 'data-tidak-aktif'));
    }

    /**
     * Gerbang K6: rekap cocok dengan hitungan tangan. Persentase = (Hadir + Terlambat) / 16;
     * Izin dan Sakit menurunkannya (keputusan pemilik 2026-12-05). Ambang, tanda, CSV.
     */
    public function testRekapCocokDenganHitunganTanganAmbangDanCsv(): void
    {
        $d    = $this->duniaPresensi(['Mahasiswa Cici', '=SUM(A1:A9)']);
        $ajar = $this->sebagai($d['pengajarA']);
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        [$ani, $cici, $rumus] = [(string) $d['mhsA']['id'], (string) $d['m'][0]['id'], (string) $d['m'][1]['id']];

        // Enam pertemuan, ditulis tangan. Kolom: Ani, Cici, si rumus. '-' = dibiarkan belum diisi.
        $isi = [
            1 => ['HADIR', 'HADIR', 'ALPA'],
            2 => ['HADIR', 'TERLAMBAT', 'ALPA'],
            3 => ['HADIR', 'IZIN', '-'],
            4 => ['TERLAMBAT', 'SAKIT', 'HADIR'],
            5 => ['HADIR', 'ALPA', 'IZIN'],
            9 => ['HADIR', 'HADIR', '-'],
        ];
        foreach ($isi as $n => $baris) {
            $this->bukaLembar($ajar, $d['kelasXA'], $n);
            foreach ([$ani, $cici, $rumus] as $i => $u) {
                if ($baris[$i] !== '-') {
                    $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], $n, $u, $baris[$i])->status);
                }
            }
        }
        // Hitungan tangan dari tabel di atas:
        //   Ani   : Hadir 5, Terlambat 1                        → 6/16 = 37,5 %
        //   Cici  : Hadir 2, Terlambat 1, Izin 1, Sakit 1, Alpa 1 → 3/16 = 18,75 %
        //   rumus : Hadir 1, Izin 1, Alpa 2 (dua belum diisi)     → 1/16 = 6,25 %
        $harap = [
            $ani   => ['HADIR' => 5, 'TERLAMBAT' => 1, 'IZIN' => 0, 'SAKIT' => 0, 'ALPA' => 0, 'persen' => '37,5'],
            $cici  => ['HADIR' => 2, 'TERLAMBAT' => 1, 'IZIN' => 1, 'SAKIT' => 1, 'ALPA' => 1, 'persen' => '18,75'],
            $rumus => ['HADIR' => 1, 'TERLAMBAT' => 0, 'IZIN' => 1, 'SAKIT' => 0, 'ALPA' => 2, 'persen' => '6,25'],
        ];
        $barisRekap = static function (string $body, string $u): string {
            self::assertSame(1, preg_match('#<tr data-mhs="' . $u . '">(.*?)</tr>#s', $body, $m), "baris rekap {$u}");

            return $m[1];
        };
        $r = $ajar->get($d['p']);
        $this->assertSame(200, $r->status);
        foreach ($harap as $u => $h) {
            $baris = $barisRekap($r->body, $u);
            foreach (['HADIR', 'TERLAMBAT', 'IZIN', 'SAKIT', 'ALPA'] as $s) {
                $this->assertStringContainsString('data-jumlah="' . $s . '">' . $h[$s] . '<', $baris, "{$u} {$s}");
            }
            $this->assertStringContainsString('data-persen>' . $h['persen'] . '%<', $baris, $u);
        }
        // Daftar lembar: enam dibuka dengan hitungan isinya, sepuluh belum.
        $this->assertSame(10, substr_count($r->body, 'data-belum-dibuka'));
        $this->assertSame(6, substr_count($r->body, 'data-terisi'));
        // Tanpa ambang tidak ada tanda.
        $this->assertStringNotContainsString('data-di-bawah', $r->body);

        // Ambang: hanya pengampu dan superadmin; angka bulat 1–100 atau kosong.
        $sebelum = $this->sidik();
        $this->assertSame(403, $this->kirim($ajar, "{$mt}/ambang", ['ambang' => '10'])->status);
        foreach (['0', '101', '7.5', 'abc', '-3'] as $salah) {
            $this->assertSame(422, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => $salah])->status, "ambang '{$salah}'");
        }
        $this->assertSame($sebelum, $this->sidik());
        $this->assertStringNotContainsString('data-form-ambang', $ajar->get($mt)->body);
        $this->assertStringContainsString('data-form-ambang', $ampu->get($mt)->body);

        // Ambang 19 %: Cici (18,75 %) dan si rumus di bawah; Ani tidak. Perbandingannya tanpa pembulatan.
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => '19'])->status);
        $audit = $this->audit('presensi.ambang');
        $this->assertSame([['ambang' => null], ['ambang' => 19]], [$audit[0]['sebelum'], $audit[0]['sesudah']]);
        $r = $ajar->get($d['p']);
        $this->assertStringNotContainsString('data-di-bawah', $barisRekap($r->body, $ani));
        $this->assertStringContainsString('data-di-bawah', $barisRekap($r->body, $cici));
        $this->assertStringContainsString('data-di-bawah', $barisRekap($r->body, $rumus));
        // Ambang 18 %: Cici tidak lagi di bawah.
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => '18'])->status);
        $this->assertStringNotContainsString('data-di-bawah', $barisRekap($ajar->get($d['p'])->body, $cici));
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => '19'])->status);

        // Mahasiswa: rekapnya sendiri dengan tanda, tanpa nama atau angka mahasiswa lain.
        $r = $this->sebagai($d['m'][0])->get($d['p']);
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-persen>18,75%<', $r->body);
        $this->assertStringContainsString('data-di-bawah', $r->body);
        $this->assertStringContainsString('19%', $r->body);
        foreach (['Mahasiswa Ani', 'SUM(A1', '<table data-rekap', 'data-form-csv', 'data-terisi', '37,5'] as $kata) {
            $this->assertStringNotContainsString($kata, $r->body, "rekap mahasiswa memuat {$kata}");
        }
        $this->assertSame(16, substr_count($r->body, 'data-pertemuan='));
        $this->assertStringNotContainsString('data-di-bawah', $this->sebagai($d['mhsA'])->get($d['p'])->body);
        // Halaman kelas mahasiswa dan staf menautkan presensi.
        $this->assertStringContainsString("{$d['p']}\"", $this->sebagai($d['mhsA'])->get($d['a'])->body);
        $this->assertStringContainsString("{$d['p']}\"", $ajar->get($d['a'])->body);
        // Mahasiswa tidak mencapai rekap mahasiswa lain, lembar, atau ekspor.
        $mhs = $this->sebagai($d['mhsA']);
        $this->assertSame(403, $mhs->get("{$d['p']}/mahasiswa/{$cici}")->status);
        $this->assertSame(403, $mhs->get("{$d['p']}/1")->status);
        $this->assertSame(403, $this->kirim($mhs, "{$d['p']}/csv")->status);

        // CSV, diperiksa dari byte-nya: BOM, CRLF, titik koma, koma desimal, penjaga rumus.
        $r = $this->kirim($ajar, "{$d['p']}/csv");
        $this->assertSame(200, $r->status);
        $this->assertStringStartsWith('text/csv', (string) $r->header('Content-Type'));
        $this->assertStringContainsString('presensi_UJX101_XA.csv', (string) $r->header('Content-Disposition'));
        $this->assertStringStartsWith("\xEF\xBB\xBF", $r->body);
        $baris = explode("\r\n", substr($r->body, 3));
        $this->assertSame('', array_pop($baris));
        $this->assertCount(4, $baris);
        $this->assertStringNotContainsString("\n", implode('', $baris));
        $this->assertSame('Kelas;Nomor induk;Nama;Masih di kelas ini;P1;P2;P3;P4;P5;P6;P7;P8;P9;P10;P11;P12;P13;P14;P15;P16;Hadir;Terlambat;Izin;Sakit;Alpa;Kehadiran (%);Ambang (%);Di bawah ambang', $baris[0]);
        $per = array_column(array_map(static fn (string $b): array => explode(';', $b), array_slice($baris, 1)), null, 2);
        $this->assertSame(['XA', (string) $d['mhsA']['nomor_induk'], 'Mahasiswa Ani', 'Ya', 'Hadir', 'Hadir', 'Hadir', 'Terlambat', 'Hadir', '', '', '', 'Hadir', '', '', '', '', '', '', '', '5', '1', '0', '0', '0', '37,5', '19', 'Tidak'], $per['Mahasiswa Ani']);
        $this->assertSame(['Hadir', 'Terlambat', 'Izin', 'Sakit', 'Alpa', '', '', '', 'Hadir'], array_slice($per['Mahasiswa Cici'], 4, 9));
        $this->assertSame(['2', '1', '1', '1', '1', '18,75', '19', 'Ya'], array_slice($per['Mahasiswa Cici'], 20));
        // Nama berawalan "=" diberi apostrof: tidak pernah menjadi rumus di lembar kerja dosen.
        $this->assertArrayHasKey("'=SUM(A1:A9)", $per);
        $this->assertSame(['1', '0', '1', '0', '2', '6,25', '19', 'Ya'], array_slice($per["'=SUM(A1:A9)"], 20));
        // Dengan pemisah koma, tanda desimalnya titik.
        $r = $this->kirim($ajar, "{$d['p']}/csv", ['pemisah' => 'koma']);
        $this->assertStringContainsString(',5,1,0,0,0,37.5,19,Tidak', $r->body);
        // Setiap ekspor tercatat.
        $audit = $this->audit('ekspor.presensi');
        $this->assertCount(2, $audit);
        $this->assertSame(['baris' => 3], $audit[0]['sesudah']);
        $this->assertSame((string) $d['pengajarA']['id'], $audit[0]['pelaku_id']);

        // Ambang dikosongkan: tanda hilang, kolom CSV kosong.
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/ambang", ['ambang' => ''])->status);
        $this->assertStringNotContainsString('data-di-bawah', $ajar->get($d['p'])->body);
        $this->assertStringContainsString(';18,75;;' . "\r\n", $this->kirim($ajar, "{$d['p']}/csv")->body);
    }

    /**
     * Dua permintaan pada saat yang sama: lembar hanya terbuka satu kali, dan dua perubahan untuk
     * mahasiswa yang sama keduanya masuk ke riwayat — tidak ada yang hilang diam-diam.
     */
    public function testPermintaanBersamaanTidakMenggandakanDanTidakMenghilangkan(): void
    {
        $d   = $this->duniaPresensi();
        $ani = (string) $d['mhsA']['id'];
        $hari = self::wib('now')[0];

        for ($n = 1; $n <= 3; $n++) {
            $kode = $this->serentak([
                [$d['pengajarA'], "{$d['p']}/{$n}", ['tanggal' => $hari]],
                [$d['pengampuX'], "{$d['p']}/{$n}", ['tanggal' => $hari]],
                [$d['superadmin'], "{$d['p']}/{$n}", ['tanggal' => $hari]],
            ]);
            $this->assertSame([303, 303, 303], $kode, "pertemuan {$n}");
            $this->assertSame($n, $this->jumlah('lembar_presensi'), "pertemuan {$n}: lembar ganda");
            $this->assertSame(3 * $n, $this->jumlah('presensi'), "pertemuan {$n}: baris ganda");
            $this->assertCount($n, $this->audit('presensi.dibuka'));
        }

        // Dua staf mengisi mahasiswa yang sama dengan status berbeda pada saat yang sama.
        for ($putaran = 1; $putaran <= 3; $putaran++) {
            $awal = count($this->riwayat($ani));
            $kode = $this->serentak([
                [$d['pengajarA'], "{$d['p']}/{$putaran}/mahasiswa/{$ani}", ['status' => 'IZIN', 'keterangan' => 'dari pengajar']],
                [$d['pengampuX'], "{$d['p']}/{$putaran}/mahasiswa/{$ani}", ['status' => 'ALPA', 'keterangan' => 'dari pengampu']],
            ]);
            $this->assertSame([303, 303], $kode, "putaran {$putaran}");
            $riwayat = array_slice($this->riwayat($ani), $awal);
            $this->assertCount(2, $riwayat, "putaran {$putaran}: satu perubahan hilang");
            // Berantai: perubahan kedua berangkat dari hasil yang pertama.
            $this->assertNull($riwayat[0]['status_lama']);
            $this->assertSame($riwayat[0]['status_baru'], $riwayat[1]['status_lama']);
            $this->assertSame($riwayat[1]['status_baru'], $this->statusBaris($d['kelasXA'], $putaran, $ani)['status']);
            $this->assertSame($riwayat[1]['keterangan_baru'], $this->statusBaris($d['kelasXA'], $putaran, $ani)['keterangan']);
        }

        // Mahasiswa yang masuk kemudian (belum punya baris) diisi dua staf sekaligus: tetap satu baris.
        $eko = $this->user('mahasiswa', 'Mahasiswa Eko');
        RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $eko['id']);
        $kode = $this->serentak([
            [$d['pengajarA'], "{$d['p']}/1/mahasiswa/{$eko['id']}", ['status' => 'HADIR']],
            [$d['pengampuX'], "{$d['p']}/1/mahasiswa/{$eko['id']}", ['status' => 'TERLAMBAT']],
            [$d['pengajarA'], "{$d['p']}/1/semua-hadir", []],
        ]);
        $this->assertSame([303, 303, 303], $kode);
        $this->assertSame(1, $this->jumlah('presensi', "user_id = '{$eko['id']}'"));
        $this->assertNotNull($this->statusBaris($d['kelasXA'], 1, (string) $eko['id'])['status']);
        // Tidak ada baris presensi tanpa riwayat, dan tidak ada riwayat yang tidak berantai.
        $this->assertSame(0, (int) $this->db->query('SELECT COUNT(*) AS n FROM presensi pr WHERE pr.status IS NOT NULL AND NOT EXISTS (SELECT 1 FROM presensi_riwayat r WHERE r.presensi_id = pr.id)')->fetch_assoc()['n']);
        $this->assertSame(0, (int) $this->db->query('SELECT COUNT(*) AS n FROM presensi pr JOIN presensi_riwayat r ON r.id = (SELECT MAX(id) FROM presensi_riwayat WHERE presensi_id = pr.id) WHERE r.status_baru <> pr.status')->fetch_assoc()['n']);
    }

    /**
     * /data-saya (KONTRAK.md §14): presensi sendiri dengan riwayatnya; untuk staf lembar yang
     * dibukanya — tanpa baris mahasiswa. Tidak pernah milik orang lain.
     */
    public function testDataSayaMemuatPresensiSendiriSaja(): void
    {
        $d    = $this->duniaPresensi(['Mahasiswa Cici']);
        $ajar = $this->sebagai($d['pengajarA']);
        [$ani, $cici] = [(string) $d['mhsA']['id'], (string) $d['m'][0]['id']];
        $this->bukaLembar($ajar, $d['kelasXA'], 2, '-1 day');
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 2, $ani, 'HADIR')->status);
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 2, $ani, 'IZIN', 'RAHASIA-ANI')->status);
        $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 2, $cici, 'ALPA', 'RAHASIA-CICI')->status);

        $j = $this->dataSaya($this->sebagai($d['mhsA']), $d['mhsA']);
        $this->assertCount(1, $j['presensi']);
        $p = $j['presensi'][0];
        $this->assertSame(['UJX101', 'XA', 2, self::wib('-1 day')[0], 'IZIN', 'RAHASIA-ANI'], [$p['mata_kuliah'], $p['kelas'], $p['pertemuan'], $p['tanggal'], $p['status'], $p['keterangan']]);
        $this->assertSame([[null, 'HADIR'], ['HADIR', 'IZIN']], array_map(static fn (array $r): array => [$r['dari'], $r['menjadi']], $p['riwayat']));
        $this->assertSame([], $j['lembar_presensi_dibuka']);
        $mentah = json_encode($j, JSON_UNESCAPED_UNICODE);
        $this->assertStringNotContainsString('RAHASIA-CICI', $mentah);
        $this->assertStringNotContainsString($cici, $mentah);
        $this->assertStringNotContainsString((string) $d['pengajarA']['id'], $mentah);

        // Pengajar: lembar yang dibukanya, tanpa satu pun baris atau nama mahasiswa.
        $j = $this->dataSaya($ajar, $d['pengajarA']);
        $this->assertSame([], $j['presensi']);
        $this->assertCount(1, $j['lembar_presensi_dibuka']);
        $this->assertSame(['UJX101', 'XA', 2, self::wib('-1 day')[0]], [$j['lembar_presensi_dibuka'][0]['mata_kuliah'], $j['lembar_presensi_dibuka'][0]['kelas'], $j['lembar_presensi_dibuka'][0]['pertemuan'], $j['lembar_presensi_dibuka'][0]['tanggal']]);
        $mentah = json_encode($j['lembar_presensi_dibuka'], JSON_UNESCAPED_UNICODE);
        $this->assertStringNotContainsString('RAHASIA', $mentah);
        $this->assertStringNotContainsString($ani, $mentah);
        // Halaman /data-saya menyebut presensi.
        $this->assertStringContainsString('Presensi Anda', $this->sebagai($d['mhsA'])->get('/data-saya')->body);
    }
}
