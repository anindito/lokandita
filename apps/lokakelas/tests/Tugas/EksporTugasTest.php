<?php

declare(strict_types=1);

namespace Tests\Tugas;

use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Tahap K4 — ekspor (SPEC-LOKAKELAS.md §12; KONTRAK.md §27): CSV nilai dan ZIP kiriman, diperiksa
 * dari BYTE jawabannya. Yang TIDAK bisa dibuktikan di sini: bahwa Excel sungguhan membuka CSV-nya
 * dengan kolom yang benar — itu gerbang pemilik.
 */
final class EksporTugasTest extends KelasCase
{
    /**
     * @return array{0: array<string, mixed>, 1: string, 2: int} dunia, alamat tugas, id tugas
     */
    private function siap(): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        // Nama yang menguji CSV dan nama berkas: rumus, tanda kutip, pemisah, garis miring, huruf Arab.
        $d['rumus'] = $this->user('mahasiswa', '=HYPERLINK("http://jahat.test";"Klik")');
        $d['arab']  = $this->user('mahasiswa', 'أحمد / بن: علي');
        $d['diam']  = $this->user('mahasiswa', 'Mahasiswa Diam');
        foreach (['rumus', 'arab', 'diam'] as $k) {
            RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $d[$k]['id']);
        }
        $ampu = $this->sebagai($d['pengampuX']);
        $id   = $this->buatTugas($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}", ['judul' => 'Laporan: bab 1/2', 'maks_berkas' => '3'], true);
        $this->bukaTugas($id, $d['kelasXA'], '-2 day', '-1 hour', '+1 day');
        $this->bukaTugas($id, $d['kelasXB']);
        $this->db->query("UPDATE tugas SET terima_terlambat = 1 WHERE id = {$id}");
        $g = "/kelas/{$d['kelasXA']}/tugas/{$id}";

        // Ani: dua versi; versi terakhir terlambat, dua berkas bernama sama dan sebuah tautan.
        $ani = $this->sebagai($d['mhsA']);
        $this->db->query("UPDATE tugas_kelas SET tenggat = UTC_TIMESTAMP() + INTERVAL 1 HOUR, batas_akhir = UTC_TIMESTAMP() + INTERVAL 2 HOUR WHERE tugas_id = {$id} AND class_id = {$d['kelasXA']}");
        $this->assertSame(303, $this->unggahBanyak($ani, "{$g}/kiriman", [], [['lama.pdf', self::pdf('ISI-VERSI-LAMA')]])->status);
        $this->bukaTugas($id, $d['kelasXA'], '-2 day', '-1 hour', '+1 day');
        $this->assertSame(303, $this->unggahBanyak($ani, "{$g}/kiriman", ['tautan' => 'https://github.com/ani/tugas', 'teks' => "Baris satu\nBaris dua"], [['laporan.pdf', self::pdf('ISI-ANI-1')], ['laporan.pdf', self::pdf('ISI-ANI-2')]])->status);
        // Dua mahasiswa lain: teks saja (berawalan rumus), dan satu berkas.
        $this->assertSame(303, $this->kirim($this->sebagai($d['rumus']), "{$g}/kiriman", ['teks' => '=1+1'])->status);
        $this->assertSame(303, $this->unggahBanyak($this->sebagai($d['arab']), "{$g}/kiriman", [], [['../../etc/passwd.pdf', self::pdf('ISI-ARAB')]])->status);
        // Budi (XB) mengirim untuk tugas yang sama dari kelasnya.
        $this->assertSame(303, $this->unggahBanyak($this->sebagai($d['mhsB']), "/kelas/{$d['kelasXB']}/tugas/{$id}/kiriman", [], [['budi.pdf', self::pdf('ISI-BUDI')]])->status);
        // Nilai: Ani 87,5 dengan umpan balik berbaris dua dan bertanda kutip; si rumus dengan umpan balik berawalan "+".
        $this->assertSame(303, $this->kirim($ampu, "{$g}/mahasiswa/{$d['mhsA']['id']}/nilai", ['skor' => '87,5', 'umpan_balik' => "Bagus; \"rapi\".\nPerbaiki bab 2."])->status);
        $this->assertSame(303, $this->kirim($ampu, "{$g}/mahasiswa/{$d['rumus']['id']}/nilai", ['skor' => '60', 'umpan_balik' => '+SUM(A1:A9)'])->status);

        return [$d, $g, $id];
    }

    /**
     * @return list<list<string>>
     */
    private static function urai(string $csv, string $pemisah): array
    {
        $f = fopen('php://memory', 'w+b');
        fwrite($f, substr($csv, 3));
        rewind($f);
        $baris = [];
        while (($b = fgetcsv($f, null, $pemisah, '"', '')) !== false) {
            $baris[] = $b;
        }
        fclose($f);

        return $baris;
    }

    public function testCsvNilaiUntukExcel(): void
    {
        [$d, $g, $id] = $this->siap();
        $ajar         = $this->sebagai($d['pengajarA']);
        $r            = $this->kirim($ajar, "{$g}/csv");
        $this->assertSame(200, $r->status);
        $this->assertSame('text/csv; charset=UTF-8', $r->header('Content-Type'));
        $this->assertStringStartsWith('attachment; filename="nilai_UJX101_XA_Laporan_ bab 1_2.csv"', (string) $r->header('Content-Disposition'));
        $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'));
        $this->assertSame('nosniff', $r->header('X-Content-Type-Options'));

        // Byte: BOM UTF-8, baris diakhiri CRLF, pemisah bawaan titik koma.
        $this->assertStringStartsWith("\xEF\xBB\xBF", $r->body);
        $this->assertStringEndsWith("\r\n", $r->body);
        $baris = self::urai($r->body, ';');
        $this->assertSame(['Kelas', 'Nomor induk', 'Nama', 'Status', 'Kiriman terakhir (WIB)', 'Versi', 'Terlambat', 'Tautan', 'Nilai', 'Nilai maksimum', 'Umpan balik'], $baris[0]);
        // Satu baris per mahasiswa AKTIF kelas XA (Ani, si rumus, si Arab, yang diam) — bukan yang mundur, bukan XB.
        $this->assertCount(5, $baris);
        $per = array_column(array_slice($baris, 1), null, 2);
        $this->assertArrayNotHasKey('Mahasiswa Budi', $per);
        $this->assertArrayNotHasKey('Mahasiswa Mundur', $per);

        $ani = $per['Mahasiswa Ani'];
        $this->assertSame(['XA', $d['mhsA']['nomor_induk'], 'Mahasiswa Ani', 'Dinilai'], array_slice($ani, 0, 4));
        $this->assertMatchesRegularExpression('/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/', $ani[4]);
        $this->assertSame(['2', 'ya', 'https://github.com/ani/tugas', '87,5', '100', "Bagus; \"rapi\".\nPerbaiki bab 2."], array_slice($ani, 5));
        // Sel yang berawalan = + - @ diberi tanda petik supaya Excel tidak menjalankannya sebagai rumus.
        $rumus = $per["'=HYPERLINK(\"http://jahat.test\";\"Klik\")"] ?? null;
        $this->assertNotNull($rumus, 'nama berawalan "=" tidak dijinakkan');
        $this->assertSame(['60', '100', "'+SUM(A1:A9)"], array_slice($rumus, 8));
        $this->assertSame('أحمد / بن: علي', $per['أحمد / بن: علي'][2]);
        $this->assertSame(['Belum mengirim', '', '', '', '', '', '100', ''], array_slice($per['Mahasiswa Diam'], 3));
        foreach (array_slice($baris, 1) as $b) {
            $this->assertCount(11, $b);
        }

        // Pemisah koma bila diminta; nilai desimal lalu memakai titik.
        $koma = $this->kirim($ajar, "{$g}/csv", ['pemisah' => 'koma']);
        $per  = array_column(array_slice(self::urai($koma->body, ','), 1), null, 2);
        $this->assertSame('87.5', $per['Mahasiswa Ani'][8]);

        // CSV semua tugas kelas: kolom Tugas di depan, draf tidak ikut.
        $draf = $this->buatTugas($this->sebagai($d['pengampuX']), "/kelas/{$d['kelasXA']}", ['judul' => 'Masih draf']);
        $r    = $this->kirim($ajar, "/kelas/{$d['kelasXA']}/tugas/csv");
        $this->assertSame(200, $r->status);
        $semua = self::urai($r->body, ';');
        $this->assertSame('Tugas', $semua[0][0]);
        $this->assertCount(5, $semua);
        $this->assertSame(['Laporan: bab 1/2'], array_values(array_unique(array_column(array_slice($semua, 1), 0))));
        $this->assertStringNotContainsString('Masih draf', $r->body);
        $this->assertGreaterThan(0, $draf);

        // Setiap unduhan tercatat: siapa, tugas mana, kelas mana, berapa baris.
        $audit = $this->audit('ekspor.csv');
        $this->assertCount(3, $audit);
        $this->assertSame([$d['pengajarA']['id'], (string) $d['kelasXA'], 4], [$audit[0]['pelaku_id'], (string) $audit[0]['class_id'], $audit[0]['sesudah']['baris']]);
        // Lewat GET tidak ada ekspor (rutenya POST dengan token CSRF).
        $this->assertSame(404, $ajar->get("{$g}/csv")->status);
        $this->assertContains($ajar->post("{$g}/csv", [])->status, [403], 'ekspor tanpa token CSRF');
    }

    public function testZipKirimanBernamaNimNamaDanHanyaVersiTerakhir(): void
    {
        [$d, $g, $id] = $this->siap();
        $ajar         = $this->sebagai($d['pengajarA']);
        $r            = $this->kirim($ajar, "{$g}/zip");
        $this->assertSame(200, $r->status);
        $this->assertSame('application/zip', $r->header('Content-Type'));
        $this->assertStringStartsWith('attachment; filename="kiriman_UJX101_XA_Laporan_ bab 1_2.zip"', (string) $r->header('Content-Disposition'));
        $this->assertSame('nosniff', $r->header('X-Content-Type-Options'));
        $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'));

        // ZIP yang sah menurut pembaca ZIP sungguhan.
        $berkas = tempnam(sys_get_temp_dir(), 'zip');
        file_put_contents($berkas, $r->body);
        $zip = new \ZipArchive();
        $this->assertTrue($zip->open($berkas, \ZipArchive::CHECKCONS), 'jawaban bukan ZIP yang utuh');
        $isi = [];
        for ($i = 0; $i < $zip->numFiles; $i++) {
            $isi[(string) $zip->getNameIndex($i)] = (string) $zip->getFromIndex($i);
        }
        $zip->close();
        unlink($berkas);

        $nimAni   = $d['mhsA']['nomor_induk'];
        $nimArab  = $d['arab']['nomor_induk'];
        $nimRumus = $d['rumus']['nomor_induk'];
        $nama     = array_keys($isi);
        sort($nama);
        $harap = [
            "{$nimAni}_Mahasiswa Ani_laporan.pdf",
            "{$nimAni}_Mahasiswa Ani_laporan (2).pdf",
            "{$nimAni}_Mahasiswa Ani_kiriman.txt",
            "{$nimArab}_أحمد _ بن_ علي_passwd.pdf",
            "{$nimRumus}_=HYPERLINK(_http_jahat.test_;_Klik_)_kiriman.txt",
        ];
        sort($harap);
        $this->assertSame($harap, $nama);
        // Tidak ada nama yang keluar dari folder ZIP.
        foreach ($nama as $n) {
            $this->assertStringNotContainsString('/', $n);
            $this->assertStringNotContainsString('\\', $n);
            $this->assertStringNotContainsString('..', $n);
        }
        // Isi: versi TERAKHIR Ani (bukan versi lama), kedua berkas bernama sama, teks dan tautannya.
        $this->assertStringContainsString('ISI-ANI-1', $isi["{$nimAni}_Mahasiswa Ani_laporan.pdf"]);
        $this->assertStringContainsString('ISI-ANI-2', $isi["{$nimAni}_Mahasiswa Ani_laporan (2).pdf"]);
        $this->assertStringNotContainsString('ISI-VERSI-LAMA', $r->body);
        $this->assertStringNotContainsString('ISI-BUDI', $r->body, 'kiriman kelas XB ikut ke ZIP kelas XA');
        $catatan = $isi["{$nimAni}_Mahasiswa Ani_kiriman.txt"];
        $this->assertStringStartsWith("\xEF\xBB\xBF", $catatan);
        $this->assertStringContainsString('https://github.com/ani/tugas', $catatan);
        $this->assertStringContainsString("Baris satu\r\nBaris dua", $catatan);
        $this->assertStringContainsString('ISI-ARAB', $isi["{$nimArab}_أحمد _ بن_ علي_passwd.pdf"]);

        // Tercatat di audit; tidak ada berkas sementara yang tertinggal di volume berkas.
        $audit = $this->audit('ekspor.zip');
        $this->assertCount(1, $audit);
        $this->assertSame([$d['pengajarA']['id'], (string) $d['kelasXA'], 5], [$audit[0]['pelaku_id'], (string) $audit[0]['class_id'], $audit[0]['sesudah']['berkas']]);

        // ZIP kelas XB memuat milik Budi saja. Tugas tanpa kiriman: kembali ke halaman dengan pesan, bukan ZIP kosong.
        $r = $this->kirim($this->sebagai($d['pengajarB']), "/kelas/{$d['kelasXB']}/tugas/{$id}/zip");
        $this->assertStringContainsString('ISI-BUDI', $r->body);
        $this->assertStringNotContainsString('ISI-ANI', $r->body);
        $kosong = $this->buatTugas($this->sebagai($d['pengampuX']), "/kelas/{$d['kelasXA']}", [], true);
        $r      = $this->kirim($ajar, "/kelas/{$d['kelasXA']}/tugas/{$kosong}/zip");
        $this->assertSame(303, $r->status);
        $this->assertStringEndsWith('?pesan=zipKosong', (string) $r->header('Location'));
        $this->assertCount(2, $this->audit('ekspor.zip'), 'ZIP kosong tidak dicatat sebagai ekspor');
    }
}
