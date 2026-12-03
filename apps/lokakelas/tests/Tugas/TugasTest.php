<?php

declare(strict_types=1);

namespace Tests\Tugas;

use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Tahap K4 — tugas perorangan (SPEC-LOKAKELAS.md §7; KONTRAK.md §27), lewat HTTP sungguhan ke
 * lokakelas-tes dengan MySQL, Redis dan berkas sungguhan. Gerbang tahap ini ada di sini:
 * mengirim sebelum dan sesudah tenggat dengan hasil yang dikatakan kebijakannya; berkas 21 MB
 * ditolak dengan saran mengirim tautan; nilai tidak terlihat sebelum dirilis.
 *
 * Tenggat diletakkan di masa lalu dengan menulis tugas_kelas langsung (KelasCase::bukaTugas):
 * aplikasinya sendiri selalu bertanya pada jam MySQL.
 */
final class TugasTest extends KelasCase
{
    /**
     * @return array<string, mixed> dunia() dengan X disiapkan pada tahun aktif dan mahasiswa kedua di XA
     */
    private function duniaTugas(): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $d['mhsA2'] = $this->user('mahasiswa', 'Mahasiswa Citra');
        RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $d['mhsA2']['id']);
        $d['mt'] = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $d['a']  = "/kelas/{$d['kelasXA']}";
        $d['b']  = "/kelas/{$d['kelasXB']}";

        return $d;
    }

    /**
     * Isi ekspor data sendiri. Jeda 60 detik per pengguna (KONTRAK.md §14) dihapus dulu dari
     * Redis DB 15, supaya satu tes bisa mengunduh sebelum dan sesudah nilai dirilis.
     *
     * @param array<string, mixed> $pengguna
     */
    private function dataSaya(\Lokandita\Auth\Testing\Http $http, array $pengguna): string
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

        return $jawab->body;
    }

    private function jumlah(string $tabel, string $syarat = '1 = 1'): int
    {
        return (int) $this->db->query("SELECT COUNT(*) AS n FROM {$tabel} WHERE {$syarat}")->fetch_assoc()['n'];
    }

    public function testTugasMataKuliahBaruTerbukaBagiKelasYangSudahDiberiWaktu(): void
    {
        $d    = $this->duniaTugas();
        $ampu = $this->sebagai($d['pengampuX']);
        $ani  = $this->sebagai($d['mhsA']);
        $budi = $this->sebagai($d['mhsB']);
        $id   = $this->buatTugas($ampu, $d['mt'], ['judul' => 'Laporan praktikum', 'pertemuan' => '3']);

        // Draf: tidak ada bagi mahasiswa, di halaman kelas maupun lewat alamatnya.
        $this->assertSame('DRAF', $this->db->query("SELECT status FROM tugas WHERE id = {$id}")->fetch_assoc()['status']);
        $this->assertStringNotContainsString('Laporan praktikum', $ani->get($d['a'])->body);
        $this->assertSame(404, $ani->get("{$d['a']}/tugas/{$id}")->status);

        // Terbit tetapi kelasnya belum diberi waktu: tetap tidak ada bagi mahasiswa; staf melihat "belum diberi waktu".
        $this->assertSame(303, $this->kirim($ampu, "{$d['mt']}/tugas/{$id}/status", ['tindakan' => 'terbitkan'])->status);
        $this->assertSame(404, $ani->get("{$d['a']}/tugas/{$id}")->status);
        $this->assertStringContainsString('data-status="TANPA_WAKTU"', $this->sebagai($d['pengajarA'])->get($d['a'])->body);

        // Pengajar A memberi waktu untuk kelasnya: dibuka kemarin, tenggat besok (WIB, lewat form).
        [$tb, $jb] = self::wib('-1 day');
        [$tt, $jt] = self::wib('+1 day');
        $r         = $this->kirim($this->sebagai($d['pengajarA']), "{$d['a']}/tugas/{$id}/waktu", ['buka_tanggal' => $tb, 'buka_jam' => $jb, 'tenggat_tanggal' => $tt, 'tenggat_jam' => $jt]);
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
        $tk = $this->db->query("SELECT * FROM tugas_kelas WHERE tugas_id = {$id}")->fetch_all(MYSQLI_ASSOC);
        $this->assertCount(1, $tk);
        $this->assertSame((string) $d['kelasXA'], (string) $tk[0]['class_id']);
        // Disimpan UTC: tujuh jam di belakang WIB.
        $this->assertSame(gmdate('Y-m-d H:i:00', (int) strtotime("{$tt} {$jt} Asia/Jakarta")), $tk[0]['tenggat']);

        // Mahasiswa XA melihatnya di bawah pertemuan 3; mahasiswa XB tidak.
        $r = $ani->get($d['a']);
        $this->assertStringContainsString('Laporan praktikum', $r->body);
        $this->assertStringContainsString('data-keadaan="belum"', $r->body);
        $r = $ani->get("{$d['a']}/tugas/{$id}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-keadaan="tepat"', $r->body);
        $this->assertStringContainsString("{$jt} WIB", $r->body);
        $this->assertStringNotContainsString('Laporan praktikum', $budi->get($d['b'])->body);
        $this->assertSame(404, $budi->get("{$d['b']}/tugas/{$id}")->status);
        $this->assertSame(404, $budi->get("{$d['a']}/tugas/{$id}")->status);

        // XB dibuka BESOK: sampai waktunya tiba tetap tidak ada bagi mahasiswa XB.
        $this->bukaTugas($id, $d['kelasXB'], '+1 day', '+2 day');
        $this->assertSame(404, $budi->get("{$d['b']}/tugas/{$id}")->status);
        $r = $this->kirim($budi, "{$d['b']}/tugas/{$id}/kiriman", ['teks' => 'terlalu cepat']);
        $this->assertSame(404, $r->status);
        $this->assertStringContainsString('data-status="BELUM_BUKA"', $this->sebagai($d['pengajarB'])->get($d['b'])->body);
        $this->bukaTugas($id, $d['kelasXB'], '-1 minute', '+2 day');
        $this->assertSame(200, $budi->get("{$d['b']}/tugas/{$id}")->status);

        // Ditarik ke draf: hilang lagi bagi mahasiswa. Diarsipkan lalu dipulihkan: kembali draf.
        $this->assertSame(303, $this->kirim($ampu, "{$d['mt']}/tugas/{$id}/status", ['tindakan' => 'tarik'])->status);
        $this->assertSame(404, $ani->get("{$d['a']}/tugas/{$id}")->status);
        $this->assertSame(303, $this->kirim($ampu, "{$d['mt']}/tugas/{$id}/status", ['tindakan' => 'arsipkan'])->status);
        $this->assertSame(422, $this->kirim($ampu, "{$d['mt']}/tugas/{$id}/status", ['tindakan' => 'terbitkan'])->status);
        $this->assertSame(303, $this->kirim($ampu, "{$d['mt']}/tugas/{$id}/status", ['tindakan' => 'pulihkan'])->status);

        // Audit: setiap perubahan, dengan kelasnya untuk perubahan waktu.
        $this->assertSame('Laporan praktikum', $this->audit('tugas.dibuat')[0]['sesudah']['judul']);
        $this->assertSame('mata_kuliah', $this->audit('tugas.dibuat')[0]['sesudah']['tingkat']);
        $this->assertCount(1, $this->audit('tugas.diterbitkan'));
        $w = $this->audit('tugas.waktu_diubah');
        $this->assertCount(1, $w);
        $this->assertSame((string) $d['kelasXA'], (string) $w[0]['class_id']);
        $this->assertNull($w[0]['sebelum']['tenggat']);
        $this->assertSame($tk[0]['tenggat'], $w[0]['sesudah']['tenggat']);
        $this->assertSame($d['pengajarA']['id'], $w[0]['pelaku_id']);
        $this->assertCount(1, $this->audit('tugas.ditarik'));
        $this->assertCount(1, $this->audit('tugas.diarsipkan'));
        $this->assertCount(1, $this->audit('tugas.dipulihkan'));
    }

    public function testIsianTugasDanWaktuYangTidakSahDitolakTanpaPerubahan(): void
    {
        $d    = $this->duniaTugas();
        $ampu = $this->sebagai($d['pengampuX']);
        $id   = $this->buatTugas($ampu, $d['a'], ['terima_terlambat' => '1'], true);
        $tanpa = $this->buatTugas($ampu, $d['a'], [], true);
        $sebelum = $this->sidik();
        foreach ([
            ['judul' => ''], ['judul' => str_repeat('x', 191)], ['pertemuan' => '17'], ['bentuk' => 'VIDEO'], ['tipe_boleh' => []], ['tipe_boleh' => ['exe']],
            ['maks_berkas' => '6'], ['maks_berkas' => '0'], ['skor_maks' => '0'], ['skor_maks' => '1001'], ['skor_maks' => '9.5'],
        ] as $salah) {
            $r = $this->kirim($ampu, "{$d['a']}/tugas", $salah + self::TUGAS);
            $this->assertSame(422, $r->status, json_encode($salah));
            $this->assertStringContainsString('data-galat', $r->body);
        }
        [$t1, $j1] = self::wib('+1 day');
        [$t2, $j2] = self::wib('+2 day');
        [$t3, $j3] = self::wib('+3 day');
        foreach ([
            'tenggat sebelum buka'       => [$id, ['buka_tanggal' => $t2, 'buka_jam' => $j2, 'tenggat_tanggal' => $t1, 'tenggat_jam' => $j1]],
            'tanpa tenggat'              => [$id, ['buka_tanggal' => $t1, 'buka_jam' => $j1]],
            'tanggal tidak sah'          => [$id, ['buka_tanggal' => '2026-02-30', 'buka_jam' => '08:00', 'tenggat_tanggal' => $t2, 'tenggat_jam' => $j2]],
            'batas akhir sebelum tenggat' => [$id, ['buka_tanggal' => $t1, 'buka_jam' => $j1, 'tenggat_tanggal' => $t3, 'tenggat_jam' => $j3, 'akhir_tanggal' => $t2, 'akhir_jam' => $j2]],
            'batas akhir tanpa kebijakan' => [$tanpa, ['buka_tanggal' => $t1, 'buka_jam' => $j1, 'tenggat_tanggal' => $t2, 'tenggat_jam' => $j2, 'akhir_tanggal' => $t3, 'akhir_jam' => $j3]],
        ] as $apa => [$tugas, $isian]) {
            $this->assertSame(422, $this->kirim($ampu, "{$d['a']}/tugas/{$tugas}/waktu", $isian)->status, $apa);
        }
        $this->assertSame($sebelum, $this->sidik(), 'isian yang ditolak mengubah data');

        // Yang sah: dengan batas akhir. Menyimpan hal yang sama lagi tidak menulis baris audit.
        $sah = ['buka_tanggal' => $t1, 'buka_jam' => $j1, 'tenggat_tanggal' => $t2, 'tenggat_jam' => $j2, 'akhir_tanggal' => $t3, 'akhir_jam' => $j3];
        $this->assertStringContainsString('pesan=waktu', (string) $this->kirim($ampu, "{$d['a']}/tugas/{$id}/waktu", $sah)->header('Location'));
        $this->assertStringContainsString('pesan=sama', (string) $this->kirim($ampu, "{$d['a']}/tugas/{$id}/waktu", $sah)->header('Location'));
        $this->assertCount(1, $this->audit('tugas.waktu_diubah'));
        // Isian form waktu tampil lagi dalam WIB.
        $r = $ampu->get("{$d['a']}/tugas/{$id}");
        $this->assertSame($t2, self::nilai($r->body, 'w-tenggat-tanggal'));
        $this->assertSame($j2, self::nilai($r->body, 'w-tenggat-jam'));
        // Dikosongkan: boleh selama belum ada kiriman.
        $this->assertSame(303, $this->kirim($ampu, "{$d['a']}/tugas/{$id}/waktu", [])->status);
        $this->assertNull($this->db->query("SELECT tenggat FROM tugas_kelas WHERE tugas_id = {$id}")->fetch_assoc()['tenggat']);
    }

    /**
     * Gerbang K4: mengirim sebelum dan sesudah tenggat, dengan hasil yang dikatakan kebijakannya.
     */
    public function testKirimSebelumDanSesudahTenggatMenurutKebijakanTerlambat(): void
    {
        $d     = $this->duniaTugas();
        $ampu  = $this->sebagai($d['pengampuX']);
        $ani   = $this->sebagai($d['mhsA']);
        $tolak = $this->buatTugas($ampu, $d['mt'], ['judul' => 'Tanpa terlambat'], true);
        $terima = $this->buatTugas($ampu, $d['mt'], ['judul' => 'Dengan terlambat', 'terima_terlambat' => '1'], true);
        $this->bukaTugas($tolak, $d['kelasXA']);
        $this->bukaTugas($terima, $d['kelasXA'], '-1 day', '+1 day', '+2 day');

        // Sebelum tenggat: diterima, tepat waktu.
        foreach ([$tolak, $terima] as $id) {
            $r = $this->kirim($ani, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => 'Jawaban tepat waktu']);
            $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
            $this->assertStringEndsWith('?pesan=dikirim', (string) $r->header('Location'));
        }
        $k = $this->db->query("SELECT * FROM kiriman WHERE tugas_id = {$tolak}")->fetch_all(MYSQLI_ASSOC);
        $this->assertCount(1, $k);
        $this->assertSame(['1', '0', $d['mhsA']['id'], (string) $d['kelasXA']], [$k[0]['versi'], $k[0]['terlambat'], $k[0]['user_id'], (string) $k[0]['class_id']]);
        $this->assertEqualsWithDelta(time(), strtotime($k[0]['dikirim_pada'] . ' UTC'), 5, 'waktu kirim adalah jam server');

        // Tenggat lewat satu menit yang lalu.
        $this->bukaTugas($tolak, $d['kelasXA'], '-1 day', '-1 minute');
        $this->bukaTugas($terima, $d['kelasXA'], '-1 day', '-1 minute', '+1 day');

        // Kebijakan "ditolak": tidak diterima, tidak ada yang tertulis, kiriman lama tetap terbaca.
        $sebelum = $this->sidik();
        $r       = $this->kirim($ani, "{$d['a']}/tugas/{$tolak}/kiriman", ['teks' => 'Jawaban terlambat']);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('Tenggat sudah lewat', $r->body);
        $this->assertStringContainsString('data-kiriman-lama-berlaku', $r->body);
        $this->assertSame($sebelum, $this->sidik());
        $r = $ani->get("{$d['a']}/tugas/{$tolak}");
        $this->assertStringContainsString('data-keadaan="lewat"', $r->body);
        $this->assertStringNotContainsString('data-form-kirim', $r->body);
        $this->assertStringContainsString('Jawaban tepat waktu', $r->body);

        // Kebijakan "diterima sampai batas akhir": diterima sebagai versi 2 dengan tanda Terlambat.
        $r = $ani->get("{$d['a']}/tugas/{$terima}");
        $this->assertStringContainsString('data-keadaan="terlambat"', $r->body);
        $this->assertStringContainsString('data-form-kirim', $r->body);
        $r = $this->kirim($ani, "{$d['a']}/tugas/{$terima}/kiriman", ['teks' => 'Jawaban terlambat']);
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith('?pesan=dikirimTerlambat', (string) $r->header('Location'));
        $k = $this->db->query("SELECT versi, terlambat, tenggat_berlaku FROM kiriman WHERE tugas_id = {$terima} ORDER BY versi")->fetch_all(MYSQLI_ASSOC);
        $this->assertSame([['1', '0'], ['2', '1']], array_map(static fn (array $b): array => [$b['versi'], $b['terlambat']], $k));
        $this->assertLessThan(gmdate('Y-m-d H:i:s'), $k[1]['tenggat_berlaku'], 'tenggat yang berlaku saat itu ikut tersimpan');
        $this->assertStringContainsString('data-terlambat', $ani->get("{$d['a']}/tugas/{$terima}")->body);
        $this->assertStringContainsString('data-keadaan="terlambat"', $this->sebagai($d['pengajarA'])->get("{$d['a']}/tugas/{$terima}")->body);

        // Batas akhir juga lewat: ditolak.
        $this->bukaTugas($terima, $d['kelasXA'], '-1 day', '-2 hour', '-1 minute');
        $sebelum = $this->sidik();
        $this->assertSame(422, $this->kirim($ani, "{$d['a']}/tugas/{$terima}/kiriman", ['teks' => 'Sesudah batas akhir'])->status);
        $this->assertSame($sebelum, $this->sidik());

        // Jam peramban tidak berperan: tidak ada isian waktu yang dibaca dari permintaan.
        $r = $this->kirim($ani, "{$d['a']}/tugas/{$tolak}/kiriman", ['teks' => 'x', 'dikirim_pada' => '2020-01-01 00:00:00', 'terlambat' => '0', 'tenggat' => '2099-01-01 00:00:00']);
        $this->assertSame(422, $r->status);
    }

    public function testPerpanjanganPerMahasiswaDenganAlasanDanAudit(): void
    {
        $d     = $this->duniaTugas();
        $ajar  = $this->sebagai($d['pengajarA']);
        $ani   = $this->sebagai($d['mhsA']);
        $citra = $this->sebagai($d['mhsA2']);
        $id    = $this->buatTugas($this->sebagai($d['pengampuX']), $d['mt'], [], true);
        $this->bukaTugas($id, $d['kelasXA'], '-2 day', '-1 hour');
        $u = "{$d['a']}/tugas/{$id}/mahasiswa";
        [$t, $j] = self::wib('+1 day');

        // Ditolak: tanpa alasan, tenggat sebelum tenggat kelas, mahasiswa kelas lain, mahasiswa yang mundur.
        $sebelum = $this->sidik();
        $this->assertSame(422, $this->kirim($ajar, "{$u}/{$d['mhsA']['id']}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => ''])->status);
        [$tl, $jl] = self::wib('-1 day');
        $r         = $this->kirim($ajar, "{$u}/{$d['mhsA']['id']}/perpanjangan", ['tanggal' => $tl, 'jam' => $jl, 'alasan' => 'Sakit']);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('sesudah tenggat kelas', $r->body);
        $this->assertSame(404, $this->kirim($ajar, "{$u}/{$d['mhsB']['id']}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Curian'])->status);
        $this->assertSame(404, $this->kirim($ajar, "{$u}/{$d['mhsMundur']['id']}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Curian'])->status);
        $this->assertSame($sebelum, $this->sidik());

        // Diberikan sesudah tenggat lewat: Ani bisa mengirim tepat waktu; Citra tetap ditolak.
        $this->assertSame(422, $this->kirim($ani, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => 'sebelum perpanjangan'])->status);
        $r = $this->kirim($ajar, "{$u}/{$d['mhsA']['id']}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Sakit, surat menyusul']);
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
        $r = $ani->get("{$d['a']}/tugas/{$id}");
        $this->assertStringContainsString('data-keadaan="tepat"', $r->body);
        $this->assertStringContainsString('data-perpanjangan', $r->body);
        $this->assertStringContainsString("{$j} WIB", $r->body);
        $this->assertSame(303, $this->kirim($ani, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => 'dengan perpanjangan'])->status);
        $k = $this->db->query("SELECT terlambat, tenggat_berlaku FROM kiriman WHERE tugas_id = {$id}")->fetch_all(MYSQLI_ASSOC);
        $this->assertSame('0', $k[0]['terlambat']);
        $this->assertSame(gmdate('Y-m-d H:i:00', (int) strtotime("{$t} {$j} Asia/Jakarta")), $k[0]['tenggat_berlaku']);
        $this->assertSame(422, $this->kirim($citra, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => 'tanpa perpanjangan'])->status);
        $this->assertStringNotContainsString('data-perpanjangan', $citra->get("{$d['a']}/tugas/{$id}")->body);

        // Tercatat: baris perpanjangan dan baris audit dengan alasan; staf melihatnya di daftar dan di halaman mahasiswa.
        $a = $this->audit('perpanjangan.diberikan');
        $this->assertCount(1, $a);
        $this->assertSame(['Sakit, surat menyusul', $d['mhsA']['id'], (string) $d['kelasXA'], $d['pengajarA']['id']], [$a[0]['sesudah']['alasan'], $a[0]['sesudah']['mahasiswa'], (string) $a[0]['class_id'], $a[0]['pelaku_id']]);
        $this->assertStringContainsString('data-perpanjangan', $ajar->get("{$d['a']}/tugas/{$id}")->body);
        $this->assertStringContainsString('Sakit, surat menyusul', $ajar->get("{$u}/{$d['mhsA']['id']}")->body);

        // Perpanjangan kedua menambah baris; yang terbaru berlaku, yang lama masuk `sebelum`.
        [$t2, $j2] = self::wib('+3 day');
        $this->assertSame(303, $this->kirim($ajar, "{$u}/{$d['mhsA']['id']}/perpanjangan", ['tanggal' => $t2, 'jam' => $j2, 'alasan' => 'Diperpanjang lagi'])->status);
        $this->assertSame(2, $this->jumlah('perpanjangan'));
        $this->assertSame('Sakit, surat menyusul', $this->audit('perpanjangan.diberikan')[1]['sebelum']['alasan']);
        $this->assertStringContainsString("{$j2} WIB", $ani->get("{$d['a']}/tugas/{$id}")->body);
    }

    public function testKirimUlangMenyimpanSemuaVersiDanDuaKirimanSerentakTidakHilang(): void
    {
        $d   = $this->duniaTugas();
        $ani = $this->sebagai($d['mhsA']);
        $id  = $this->buatTugas($this->sebagai($d['pengampuX']), $d['a'], [], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $alamat = "{$d['a']}/tugas/{$id}";

        $this->assertSame(303, $this->unggahBanyak($ani, "{$alamat}/kiriman", ['teks' => 'Versi pertama'], [['laporan.pdf', self::pdf('ISI-V1')]])->status);
        $this->assertSame(303, $this->unggahBanyak($ani, "{$alamat}/kiriman", ['teks' => 'Versi kedua', 'tautan' => 'https://github.com/contoh/tugas'], [['laporan.pdf', self::pdf('ISI-V2')], ['lampiran.zip', self::zip()]])->status);
        $this->assertSame(2, $this->jumlah('kiriman'));
        $this->assertSame(3, $this->jumlah('kiriman_berkas'));

        // Mahasiswa melihat kedua versinya dan bisa membuka berkas tiap versi — selalu sebagai lampiran.
        $r = $ani->get($alamat);
        $this->assertStringContainsString('Versi pertama', $r->body);
        $this->assertStringContainsString('Versi kedua', $r->body);
        $this->assertSame(1, substr_count($r->body, 'data-versi-terakhir'));
        $r = $ani->get("{$alamat}/kiriman/1/berkas/1");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('ISI-V1', $r->body);
        $this->assertStringStartsWith('attachment; filename="laporan.pdf"', (string) $r->header('Content-Disposition'));
        $this->assertSame('nosniff', $r->header('X-Content-Type-Options'));
        $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'));
        $this->assertStringContainsString('ISI-V2', $ani->get("{$alamat}/kiriman/2/berkas/1")->body);
        $this->assertSame('application/zip', $ani->get("{$alamat}/kiriman/2/berkas/2")->header('Content-Type'));
        $this->assertSame(404, $ani->get("{$alamat}/kiriman/2/berkas/3")->status);
        $this->assertSame(404, $ani->get("{$alamat}/kiriman/3/berkas/1")->status);

        // Staf melihat versi terakhir di daftar dan semua versi di halaman mahasiswa itu.
        $ajar = $this->sebagai($d['pengajarA']);
        $r    = $ajar->get($alamat);
        $this->assertStringContainsString('Versi 2', $r->body);
        $this->assertStringContainsString('data-keadaan="dikirim"', $r->body);
        $r = $ajar->get("{$alamat}/mahasiswa/{$d['mhsA']['id']}");
        $this->assertStringContainsString('Versi pertama', $r->body);
        $this->assertStringContainsString('https://github.com/contoh/tugas', $r->body);
        $this->assertStringContainsString('ISI-V1', $ajar->get("{$alamat}/mahasiswa/{$d['mhsA']['id']}/kiriman/1/berkas/1")->body);
        // Halaman kelas staf: 1 dari 2 mahasiswa aktif sudah mengirim.
        $this->assertMatchesRegularExpression('/data-dikirim>1 dari 2 mahasiswa/', $ajar->get($d['a'])->body);

        // Dua kiriman orang yang sama pada saat yang sama: keduanya tersimpan sebagai versi berurutan.
        $csrf = $this->csrf($ani);
        $kuki = [];
        foreach ($ani->cookies as $n => $v) {
            $kuki[] = "{$n}={$v}";
        }
        $multi = curl_multi_init();
        $h     = [];
        foreach (['Serentak satu', 'Serentak dua'] as $teks) {
            $c = curl_init(rtrim((string) getenv('APP_TES_URL'), '/') . "{$alamat}/kiriman");
            curl_setopt_array($c, [
                CURLOPT_POST => true, CURLOPT_POSTFIELDS => http_build_query(['teks' => $teks, 'csrf' => $csrf]), CURLOPT_RETURNTRANSFER => true, CURLOPT_HEADER => true, CURLOPT_TIMEOUT => 20,
                CURLOPT_HTTPHEADER => ['X-Forwarded-Proto: https', 'X-Forwarded-For: ' . $ani->ip, 'Cookie: ' . implode('; ', $kuki)],
            ]);
            curl_multi_add_handle($multi, $c);
            $h[] = $c;
        }
        do {
            curl_multi_exec($multi, $jalan);
            curl_multi_select($multi, 0.2);
        } while ($jalan > 0);
        foreach ($h as $c) {
            $jawab = (string) curl_multi_getcontent($c);
            $this->assertSame(303, curl_getinfo($c, CURLINFO_RESPONSE_CODE), 'kiriman serentak: ' . substr(strip_tags($jawab), 0, 300));
            $this->assertMatchesRegularExpression('#^Location: \\S+/tugas/' . $id . '\\?pesan=dikirim\\s*$#mi', $jawab, 'kiriman serentak dijawab 303 tetapi bukan "diterima"');
        }
        $versi = array_column($this->db->query("SELECT versi, teks FROM kiriman WHERE tugas_id = {$id} ORDER BY versi")->fetch_all(MYSQLI_ASSOC), 'teks', 'versi');
        $this->assertSame([1, 2, 3, 4], array_keys($versi), 'yang tersimpan: ' . json_encode($versi));
        $akhir = [$versi[3], $versi[4]];
        sort($akhir);
        $this->assertSame(['Serentak dua', 'Serentak satu'], $akhir);
    }

    /**
     * Gerbang K4: berkas 21 MB ditolak dengan saran mengirim tautan — dan tidak ada yang tertulis.
     */
    public function testBerkasDiAtasDuaPuluhMbDitolakDenganSaranTautanDanTipeMengikutiTugas(): void
    {
        $d   = $this->duniaTugas();
        $ani = $this->sebagai($d['mhsA']);
        $id  = $this->buatTugas($this->sebagai($d['pengampuX']), $d['a'], ['bentuk' => 'BERKAS', 'tipe_boleh' => ['pdf'], 'maks_berkas' => '2'], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $alamat = "{$d['a']}/tugas/{$id}";
        $this->assertStringContainsString('20 MB', $ani->get($alamat)->body);

        // Kiriman pertama yang sah, supaya terlihat bahwa penolakan berikutnya tidak mengganggunya.
        $this->assertSame(303, $this->unggahBanyak($ani, "{$alamat}/kiriman", [], [['awal.pdf', self::pdf('ISI-AWAL')]])->status);
        $sebelum = $this->sidik();

        $r = $this->unggahBanyak($ani, "{$alamat}/kiriman", [], [['besar.pdf', self::pdf('BESAR', 21 * 1024 * 1024)]]);
        $this->assertSame(413, $r->status);
        $this->assertStringContainsString('lebih besar dari 20 MB', $r->body);
        $this->assertStringContainsString('kirim tautannya', $r->body);
        $this->assertStringContainsString('besar.pdf', $r->body);
        $this->assertStringContainsString('data-kiriman-lama-berlaku', $r->body);
        // Satu berkas sah bersama satu berkas terlalu besar: seluruh kiriman ditolak.
        $this->assertSame(413, $this->unggahBanyak($ani, "{$alamat}/kiriman", [], [['kecil.pdf', self::pdf()], ['besar.pdf', self::pdf('BESAR', 21 * 1024 * 1024)]])->status);
        // Tepat 20 MB masih diterima oleh pemeriksaan ukuran (diuji tanpa menyimpannya: tipe salah).
        $this->assertSame(422, $this->unggahBanyak($ani, "{$alamat}/kiriman", [], [['pas.zip', self::zip()], ['dua.pdf', self::pdf()]])->status);

        // Tipe di luar daftar tugas (ZIP dan PNG padahal hanya PDF), tipe yang menyamar, terlalu banyak berkas, kosong.
        foreach ([
            'zip'            => [[['kode.zip', self::zip()]], 'tidak diterima untuk tugas ini'],
            'png bernama pdf' => [[['gambar.pdf', self::gambar('png')]], 'tidak diterima untuk tugas ini'],
            'html bernama pdf' => [[['laporan.pdf', '<html><script>alert(1)</script></html>']], 'Jenis berkas ini tidak diterima'],
            'tiga berkas'    => [[['1.pdf', self::pdf('1')], ['2.pdf', self::pdf('2')], ['3.pdf', self::pdf('3')]], 'Paling banyak 2 berkas'],
            'tanpa apa pun'  => [[], 'Pilih paling sedikit satu berkas'],
        ] as $apa => [$berkas, $pesan]) {
            $r = $this->unggahBanyak($ani, "{$alamat}/kiriman", [], $berkas);
            $this->assertSame(422, $r->status, $apa);
            $this->assertStringContainsString($pesan, $r->body, $apa);
        }
        // Tautan yang bukan https ditolak.
        foreach (['http://contoh.test/a', 'javascript:alert(1)', 'https://pengguna:sandi@contoh.test/'] as $tautan) {
            $this->assertSame(422, $this->kirim($ani, "{$alamat}/kiriman", ['tautan' => $tautan])->status, $tautan);
        }
        $this->assertSame($sebelum, $this->sidik(), 'kiriman yang ditolak menulis sesuatu');
        $this->assertStringContainsString('ISI-AWAL', $ani->get("{$alamat}/kiriman/1/berkas/1")->body);

        // Sarannya berlaku: tautan saja diterima sebagai kiriman tugas berbentuk berkas.
        $r = $this->kirim($ani, "{$alamat}/kiriman", ['tautan' => 'https://drive.google.com/file/d/abc/view']);
        $this->assertSame(303, $r->status);
        $k = $this->db->query("SELECT tautan, teks FROM kiriman WHERE tugas_id = {$id} AND versi = 2")->fetch_assoc();
        $this->assertSame('https://drive.google.com/file/d/abc/view', $k['tautan']);
        $this->assertNull($k['teks'], 'tugas berbentuk berkas tidak menyimpan teks');
        // Gambar kiriman ditulis ulang tanpa metadata (jalur yang sama dengan materi).
        $gambar = $this->buatTugas($this->sebagai($d['pengampuX']), $d['a'], ['bentuk' => 'BERKAS', 'tipe_boleh' => ['jpeg']], true);
        $this->bukaTugas($gambar, $d['kelasXA']);
        $this->assertSame(303, $this->unggahBanyak($ani, "{$d['a']}/tugas/{$gambar}/kiriman", [], [['foto.jpg', self::jpegBermetadata('KOORDINAT-RAHASIA')]])->status);
        $r = $ani->get("{$d['a']}/tugas/{$gambar}/kiriman/1/berkas/1");
        $this->assertSame('image/jpeg', $r->header('Content-Type'));
        $this->assertStringStartsWith('attachment', (string) $r->header('Content-Disposition'));
        $this->assertStringNotContainsString('KOORDINAT-RAHASIA', $r->body);
    }

    /**
     * Gerbang K4: nilai tidak terlihat sebelum dirilis.
     */
    public function testNilaiDanUmpanBalikBaruTerlihatSesudahDirilisDanPerubahannyaDiaudit(): void
    {
        $d     = $this->duniaTugas();
        $ajar  = $this->sebagai($d['pengajarA']);
        $ani   = $this->sebagai($d['mhsA']);
        $citra = $this->sebagai($d['mhsA2']);
        $id    = $this->buatTugas($this->sebagai($d['pengampuX']), $d['mt'], ['skor_maks' => '90'], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $alamat = "{$d['a']}/tugas/{$id}";
        $this->assertSame(303, $this->kirim($ani, "{$alamat}/kiriman", ['teks' => 'Jawaban Ani'])->status);
        $nilaiAni = "{$alamat}/mahasiswa/{$d['mhsA']['id']}";

        // Nilai yang tidak sah.
        $sebelum = $this->sidik();
        foreach (['', '-1', '90.5', '91', 'sembilan', '80.123'] as $skor) {
            $this->assertSame(422, $this->kirim($ajar, "{$nilaiAni}/nilai", ['skor' => $skor, 'umpan_balik' => 'x'])->status, "skor {$skor}");
        }
        $this->assertSame(422, $this->kirim($ajar, "{$nilaiAni}/nilai", ['skor' => '80', 'umpan_balik' => str_repeat('x', 5001)])->status);
        $this->assertSame($sebelum, $this->sidik());

        // Nilai dengan koma desimal, umpan balik dan berkas umpan balik.
        $r = $this->unggah($ajar, "{$nilaiAni}/nilai", ['skor' => '87,5', 'umpan_balik' => "UMPAN-RAHASIA: bagian 2 kurang.\n<script>x</script>"], 'koreksi.pdf', self::pdf('ISI-KOREKSI'));
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
        $n = $this->db->query("SELECT * FROM nilai WHERE tugas_id = {$id}")->fetch_assoc();
        $this->assertSame(['87.50', '1', (string) $d['kelasXA'], $d['pengajarA']['id']], [$n['skor'], $n['versi_dinilai'], (string) $n['class_id'], $n['dinilai_oleh']]);
        // Nilai tanpa kiriman: boleh (Citra tidak mengirim).
        $this->assertSame(303, $this->kirim($ajar, "{$alamat}/mahasiswa/{$d['mhsA2']['id']}/nilai", ['skor' => '0', 'umpan_balik' => 'Tidak mengumpulkan'])->status);
        $this->assertNull($this->db->query("SELECT versi_dinilai FROM nilai WHERE user_id = '{$d['mhsA2']['id']}'")->fetch_assoc()['versi_dinilai']);

        // SEBELUM dirilis: mahasiswa tidak melihat nilai, umpan balik, maupun berkasnya — di halaman
        // tugas, halaman kelas, alamat berkas, dan ekspor datanya sendiri.
        foreach ([$alamat, $d['a']] as $jalur) {
            $r = $ani->get($jalur);
            $this->assertSame(200, $r->status);
            foreach (['87.5', '87,5', 'UMPAN-RAHASIA', 'koreksi.pdf', 'data-nilai-saya', 'data-skor>'] as $kata) {
                $this->assertStringNotContainsString($kata, $r->body, "{$jalur} membocorkan {$kata} sebelum rilis");
            }
        }
        $this->assertSame(404, $ani->get("{$alamat}/umpan-balik")->status);
        $ekspor = $this->dataSaya($ani, $d['mhsA']);
        $this->assertStringContainsString('Jawaban Ani', $ekspor);
        $this->assertStringNotContainsString('UMPAN-RAHASIA', $ekspor);
        $this->assertStringNotContainsString('87.5', $ekspor);
        // Staf melihatnya.
        $r = $ajar->get($nilaiAni);
        $this->assertStringContainsString('87.5 / 90', $r->body);
        $this->assertStringContainsString('UMPAN-RAHASIA', $r->body);
        $this->assertStringNotContainsString('<script>x</script>', $r->body);
        $this->assertStringContainsString('ISI-KOREKSI', $ajar->get("{$nilaiAni}/umpan-balik")->body);
        $this->assertStringContainsString('data-keadaan="dinilai"', $ajar->get($alamat)->body);

        // Dirilis untuk XA: sekarang terlihat, hanya miliknya sendiri.
        $this->assertStringEndsWith('?pesan=dirilis', (string) $this->kirim($ajar, "{$alamat}/rilis", ['tindakan' => 'rilis'])->header('Location'));
        $this->assertStringEndsWith('?pesan=sama', (string) $this->kirim($ajar, "{$alamat}/rilis", ['tindakan' => 'rilis'])->header('Location'));
        $r = $ani->get($alamat);
        $this->assertStringContainsString('data-nilai-saya', $r->body);
        $this->assertStringContainsString('87.5 / 90', $r->body);
        $this->assertStringContainsString('UMPAN-RAHASIA: bagian 2 kurang.', $r->body);
        $this->assertStringNotContainsString('<script>x</script>', $r->body, 'umpan balik ditampilkan sebagai teks');
        $r = $ani->get("{$alamat}/umpan-balik");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('ISI-KOREKSI', $r->body);
        $this->assertStringStartsWith('attachment', (string) $r->header('Content-Disposition'));
        $r = $citra->get($alamat);
        $this->assertStringContainsString('0 / 90', $r->body);
        $this->assertStringNotContainsString('UMPAN-RAHASIA', $r->body);
        $this->assertSame(404, $citra->get("{$alamat}/umpan-balik")->status, 'Citra tidak punya berkas umpan balik, dan tidak mendapat milik Ani');
        $this->assertStringContainsString('UMPAN-RAHASIA', $this->dataSaya($ani, $d['mhsA']));
        $this->assertStringNotContainsString('UMPAN-RAHASIA', $this->dataSaya($citra, $d['mhsA2']));

        // Mengubah nilai sesudah rilis: boleh, nilai lama dan baru tercatat.
        $this->assertSame(303, $this->kirim($ajar, "{$nilaiAni}/nilai", ['skor' => '90', 'umpan_balik' => 'Sudah diperbaiki.'])->status);
        $this->assertStringEndsWith('?pesan=sama', (string) $this->kirim($ajar, "{$nilaiAni}/nilai", ['skor' => '90', 'umpan_balik' => 'Sudah diperbaiki.'])->header('Location'));
        $ubah = $this->audit('nilai.diubah');
        $this->assertCount(1, $ubah);
        $this->assertSame(['87.50', '90.00', true], [$ubah[0]['sebelum']['skor'], $ubah[0]['sesudah']['skor'], $ubah[0]['sesudah']['sudah_dirilis']]);
        $this->assertStringContainsString('UMPAN-RAHASIA', (string) $ubah[0]['sebelum']['umpan_balik']);
        $this->assertSame('koreksi.pdf', $ubah[0]['sesudah']['berkas'], 'berkas umpan balik lama tetap menempel bila tidak diganti');
        $this->assertCount(2, $this->audit('nilai.diberikan'));
        $this->assertStringContainsString('90 / 90', $ani->get($alamat)->body);

        // Kirim ulang sesudah dinilai: staf diberi tahu nilainya untuk versi lama.
        $this->assertSame(303, $this->kirim($ani, "{$alamat}/kiriman", ['teks' => 'Jawaban Ani, perbaikan'])->status);
        $this->assertStringContainsString('data-versi-lama', $ajar->get($alamat)->body);
        $this->assertStringContainsString('data-versi-lama', $ajar->get($nilaiAni)->body);

        // Rilis ditarik: tersembunyi lagi. Keduanya diaudit dengan kelasnya.
        $this->assertStringEndsWith('?pesan=rilisDitarik', (string) $this->kirim($ajar, "{$alamat}/rilis", ['tindakan' => 'tarik'])->header('Location'));
        $r = $ani->get($alamat);
        $this->assertStringNotContainsString('data-nilai-saya', $r->body);
        $this->assertStringNotContainsString('Sudah diperbaiki', $r->body);
        $this->assertSame(404, $ani->get("{$alamat}/umpan-balik")->status);
        $rilis = $this->audit('nilai.dirilis');
        $this->assertCount(1, $rilis);
        $this->assertSame([(string) $d['kelasXA'], 2], [(string) $rilis[0]['class_id'], $rilis[0]['sesudah']['jumlah_nilai']]);
        $this->assertCount(1, $this->audit('nilai.rilis_ditarik'));

        // Rilis berlaku per kelas: dirilis untuk XB tidak membuka nilai mahasiswa XA.
        $this->bukaTugas($id, $d['kelasXB']);
        $this->assertSame(303, $this->kirim($this->sebagai($d['pengajarB']), "{$d['b']}/tugas/{$id}/rilis", ['tindakan' => 'rilis'])->status);
        $this->assertStringNotContainsString('data-nilai-saya', $ani->get($alamat)->body);
    }

    public function testBentukDanSkalaTerkunciSesudahKirimanPertama(): void
    {
        $d    = $this->duniaTugas();
        $ampu = $this->sebagai($d['pengampuX']);
        $id   = $this->buatTugas($ampu, $d['a'], [], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $alamat = "{$d['a']}/tugas/{$id}";

        // Sebelum ada kiriman semuanya bisa diubah.
        $this->assertStringEndsWith('?pesan=disimpan', (string) $this->kirim($ampu, $alamat, ['skor_maks' => '50', 'judul' => 'Judul baru'] + self::TUGAS)->header('Location'));
        $this->assertSame(303, $this->kirim($this->sebagai($d['mhsA']), "{$alamat}/kiriman", ['teks' => 'Jawaban'])->status);

        // Sesudahnya: bentuk, tipe, jumlah berkas dan skala terkunci; judul, petunjuk, pertemuan dan kebijakan terlambat tidak.
        $kini = ['skor_maks' => '50', 'judul' => 'Judul baru'] + self::TUGAS;
        $sebelum = $this->sidik();
        foreach ([['skor_maks' => '100'], ['bentuk' => 'TEKS'], ['tipe_boleh' => ['pdf']], ['maks_berkas' => '5']] as $ubah) {
            $r = $this->kirim($ampu, $alamat, $ubah + $kini);
            $this->assertSame(422, $r->status, json_encode($ubah));
            $this->assertStringContainsString('Sudah ada kiriman', $r->body);
        }
        $this->assertSame($sebelum, $this->sidik());
        $this->assertStringContainsString('data-terkunci', $ampu->get($alamat)->body);
        $this->assertSame(303, $this->kirim($ampu, $alamat, ['judul' => 'Judul sesudah kiriman', 'petunjuk' => 'Petunjuk baru', 'pertemuan' => '4', 'terima_terlambat' => '1'] + $kini)->status);
        $g = $this->db->query("SELECT judul, skor_maks, terima_terlambat FROM tugas WHERE id = {$id}")->fetch_assoc();
        $this->assertSame(['Judul sesudah kiriman', '50', '1'], array_values($g));
        // Waktu kelas yang sudah punya kiriman tidak bisa dikosongkan; tugasnya tidak bisa dihapus (tidak ada rutenya), hanya diarsipkan.
        $this->assertSame(422, $this->kirim($ampu, "{$alamat}/waktu", [])->status);
        $this->assertSame(303, $this->kirim($ampu, "{$alamat}/status", ['tindakan' => 'arsipkan'])->status);
        $this->assertSame(1, $this->jumlah('kiriman'), 'mengarsipkan tugas tidak menyentuh kirimannya');
    }

    public function testPengajarMengurusKelasnyaTetapiTidakMengubahTugasMataKuliah(): void
    {
        $d    = $this->duniaTugas();
        $ampu = $this->sebagai($d['pengampuX']);
        $ajar = $this->sebagai($d['pengajarA']);
        $mk   = $this->buatTugas($ampu, $d['mt'], ['judul' => 'Tugas mata kuliah'], true);
        $this->bukaTugas($mk, $d['kelasXA']);

        // Pengajar: melihat tugas mata kuliah dari kelasnya dan dari halaman mata kuliah, tetapi tidak mengubahnya.
        $this->assertSame(200, $ajar->get("{$d['a']}/tugas/{$mk}")->status);
        $this->assertStringContainsString('data-hanya-baca', $ajar->get("{$d['mt']}/tugas/{$mk}")->body);
        $sebelum = $this->sidik();
        foreach ([[$d['a'], ''], [$d['mt'], '']] as [$dasar]) {
            $this->assertSame(403, $this->kirim($ajar, "{$dasar}/tugas/{$mk}", ['judul' => 'Curian'] + self::TUGAS)->status);
            $this->assertSame(403, $this->kirim($ajar, "{$dasar}/tugas/{$mk}/status", ['tindakan' => 'arsipkan'])->status);
        }
        $this->assertSame(403, $this->kirim($ajar, "{$d['mt']}/tugas", self::TUGAS)->status);
        $this->assertSame(403, $ajar->get("{$d['mt']}/tugas/baru")->status);
        $this->assertSame($sebelum, $this->sidik());

        // Pengajar: tugas untuk kelasnya sendiri, dan waktu, nilai, rilis untuk tugas mata kuliah di kelasnya.
        $kelas = $this->buatTugas($ajar, $d['a'], ['judul' => 'Tugas kelas XA'], true);
        $this->assertSame((string) $d['kelasXA'], (string) $this->db->query("SELECT class_id FROM tugas WHERE id = {$kelas}")->fetch_assoc()['class_id']);
        $this->assertSame(303, $this->kirim($ajar, "{$d['a']}/tugas/{$mk}/rilis", ['tindakan' => 'rilis'])->status);
        $this->assertSame(303, $this->kirim($ajar, "{$d['a']}/tugas/{$mk}/mahasiswa/{$d['mhsA']['id']}/nilai", ['skor' => '70'])->status);
        // Tugas kelas XA tidak ada di kelas XB dan tidak ada di halaman mata kuliah.
        $this->assertStringNotContainsString('Tugas kelas XA', $this->sebagai($d['pengajarB'])->get($d['b'])->body);
        $this->assertStringNotContainsString('Tugas kelas XA', $ampu->get($d['mt'])->body);
        $this->assertStringContainsString('Tugas mata kuliah', $ampu->get($d['mt'])->body);
        // Halaman mata kuliah tugas itu menyebut tiap kelas yang dilihat pengampu.
        $r = $ampu->get("{$d['mt']}/tugas/{$mk}");
        $this->assertStringContainsString("data-kelas=\"{$d['kelasXA']}\"", $r->body);
        $this->assertStringContainsString("data-kelas=\"{$d['kelasXB']}\"", $r->body);

        // Kelas yang diarsipkan dan tahun yang tidak aktif: hanya bisa dibaca.
        $this->db->query("INSERT INTO matkul_tahun (course_id, academic_year_id, disiapkan_oleh, disiapkan_pada) VALUES ({$d['matkulX']}, {$d['tahunLama']}, 'tes', UTC_TIMESTAMP())");
        $this->db->query("INSERT INTO tugas (course_id, academic_year_id, class_id, judul, petunjuk, bentuk, tipe_boleh, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES ({$d['matkulX']}, {$d['tahunLama']}, NULL, 'Tugas lama', '', 'TEKS', '', 'TERBIT', 'tes', UTC_TIMESTAMP(), 'tes', UTC_TIMESTAMP())");
        $lama = (int) $this->db->insert_id;
        $l    = "/kelas/{$d['kelasXLama']}/tugas/{$lama}";
        $this->assertSame(200, $ajar->get($l)->status);
        $sebelum = $this->sidik();
        $this->assertSame(403, $this->kirim($ajar, "{$l}/waktu", [])->status);
        $this->assertSame(403, $this->kirim($ajar, "{$l}/rilis", ['tindakan' => 'rilis'])->status);
        $this->assertSame(403, $this->kirim($ajar, "{$l}/mahasiswa/{$d['mhsLama']['id']}/nilai", ['skor' => '1'])->status);
        $this->assertSame(403, $this->kirim($ampu, "/kelas/{$d['kelasXArsip']}/tugas", self::TUGAS)->status);
        $this->assertSame(403, $this->kirim($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahunLama']}/tugas", self::TUGAS)->status);
        $this->assertSame($sebelum, $this->sidik());
        // …tetapi masih bisa diekspor (dan ekspornya diaudit).
        $this->assertSame(200, $this->kirim($ajar, "{$l}/csv")->status);
    }

    public function testPetunjukDanJawabanMarkdownTidakMenjalankanHtml(): void
    {
        $d    = $this->duniaTugas();
        $ampu = $this->sebagai($d['pengampuX']);
        $id   = $this->buatTugas($ampu, $d['a'], ['petunjuk' => "# Petunjuk\n\n<script>alert('p')</script>\n\n[klik](javascript:alert(1))"], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $ani = $this->sebagai($d['mhsA']);
        $this->assertSame(303, $this->kirim($ani, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => "**Jawaban**\n\n<img src=x onerror=alert(2)>", 'tautan' => 'https://contoh.test/a'])->status);
        foreach ([$ani->get("{$d['a']}/tugas/{$id}")->body, $ampu->get("{$d['a']}/tugas/{$id}/mahasiswa/{$d['mhsA']['id']}")->body] as $body) {
            $this->assertStringContainsString('<strong>Jawaban</strong>', $body);
            $this->assertStringNotContainsString('<script>alert', $body);
            $this->assertStringNotContainsString('<img src=x', $body);
            $this->assertStringNotContainsString('href="javascript:', $body);
        }
        $this->assertStringContainsString('<h1>Petunjuk</h1>', $ani->get("{$d['a']}/tugas/{$id}")->body);
    }
}
