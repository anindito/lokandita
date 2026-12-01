<?php

declare(strict_types=1);

namespace Tests\Materi;

use Lokandita\Auth\Testing\Http;
use Tests\Support\KelasCase;

/**
 * Berkas materi (SPEC-LOKAKELAS.md §11; KONTRAK.md §26, §10 "Upload limits"), dengan unggahan
 * sungguhan lewat HTTP ke lokakelas-tes dan berkas sungguhan di /srv/berkas kontainer itu.
 *
 * Yang dibuktikan: tipe diputuskan dari ISI, bukan nama; yang di luar daftar putih ditolak tanpa
 * menulis apa pun; jawaban berkas membawa nosniff, no-store, dan lampiran untuk semua jenis
 * kecuali PDF dan gambar; gambar ditulis ulang tanpa metadata; batas 50 MB dengan pesan dalam
 * tiga bahasa, juga ketika PHP sendiri yang menolak.
 */
final class BerkasTest extends KelasCase
{
    /**
     * @return array{0: array<string, mixed>, 1: Http, 2: string} dunia, klien pengampu X, alamat mata kuliah X
     */
    private function siap(): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');

        return [$d, $this->sebagai($d['pengampuX']), "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}"];
    }

    public function testSetiapJenisYangDiterimaTersimpanDanKeluarDenganKepalaYangBenar(): void
    {
        [$d, $ampu, $mt] = $this->siap();
        $kantor = 'application/vnd.openxmlformats-officedocument.';
        $uji    = [
            // nama unggahan, isi, tipe, Content-Type, lampiran?, nama unduhan
            ['Silabus Kuliah.pdf', self::pdf('silabus'), 'pdf', 'application/pdf', false, 'Silabus Kuliah.pdf'],
            ['Salindia 1.pptx', self::zip(['ppt/slides/slide1.xml' => '<s/>'], 'pptx'), 'pptx', $kantor . 'presentationml.presentation', true, 'Salindia 1.pptx'],
            ['Modul.docx', self::zip([], 'docx'), 'docx', $kantor . 'wordprocessingml.document', true, 'Modul.docx'],
            ['Nilai.xlsx', self::zip([], 'xlsx'), 'xlsx', $kantor . 'spreadsheetml.sheet', true, 'Nilai.xlsx'],
            ['Kode contoh.zip', self::zip(['main.py' => 'print(1)']), 'zip', 'application/zip', true, 'Kode contoh.zip'],
            ['Diagram.png', self::gambar('png'), 'png', 'image/png', false, 'Diagram.png'],
            ['Foto.JPG', self::gambar('jpeg'), 'jpeg', 'image/jpeg', false, 'Foto.jpg'],
            ['Bagan.webp', self::gambar('webp'), 'webp', 'image/webp', false, 'Bagan.webp'],
        ];
        foreach ($uji as [$nama, $isi, $tipe, $mime, $lampiran, $unduh]) {
            $id  = $this->buatMateri($ampu, $mt, 'BERKAS', ['judul' => "Uji {$tipe}"], [$nama, $isi]);
            $dok = $this->db->query("SELECT d.* FROM materi_versi v JOIN dokumen d ON d.id = v.dokumen_id WHERE v.materi_id = {$id}")->fetch_assoc();
            $this->assertSame($tipe, $dok['tipe'], $nama);
            $this->assertSame($nama, $dok['nama_asli']);
            $this->assertMatchesRegularExpression('/^[0-9a-f]{32}$/', $dok['kunci']);

            $r = $ampu->get("{$mt}/materi/{$id}/berkas");
            $this->assertSame(200, $r->status, $nama);
            $this->assertSame($mime, $r->header('Content-Type'), $nama);
            $this->assertSame('nosniff', $r->header('X-Content-Type-Options'), $nama);
            $this->assertStringContainsString('no-store', (string) $r->header('Cache-Control'), $nama);
            $this->assertStringContainsString('private', (string) $r->header('Cache-Control'), $nama);
            $cd = (string) $r->header('Content-Disposition');
            $this->assertStringStartsWith($lampiran ? 'attachment;' : 'inline;', $cd, $nama);
            $this->assertStringContainsString("filename*=UTF-8''" . rawurlencode($unduh), $cd, $nama);
            // Yang keluar adalah persis yang tercatat: ukuran dan SHA-256 baris dokumen.
            $this->assertSame((int) $dok['byte'], strlen($r->body), $nama);
            $this->assertSame($dok['sha256'], hash('sha256', $r->body), $nama);
            if (! in_array($tipe, ['png', 'jpeg', 'webp'], true)) {
                $this->assertSame(hash('sha256', $isi), $dok['sha256'], "{$nama}: berkas bukan gambar disimpan apa adanya");
            }
        }
        $this->assertCount(8, $this->audit('materi.versi_diunggah'));
        $this->assertSame($uji[0][0], $this->audit('materi.versi_diunggah')[0]['sesudah']['nama']);
    }

    public function testTipeDiputuskanDariIsiBukanDariNama(): void
    {
        [$d, $ampu, $mt] = $this->siap();
        // PDF bernama .html dan bernama .exe: diterima sebagai PDF, diunduh sebagai .pdf.
        foreach (['catatan.html', 'pasang.exe', '../../etc/passwd', "a\"b\r\nX-Jahat: 1.pdf"] as $nama) {
            $id = $this->buatMateri($ampu, $mt, 'BERKAS', [], [$nama, self::pdf()]);
            $r  = $ampu->get("{$mt}/materi/{$id}/berkas");
            $this->assertSame('application/pdf', $r->header('Content-Type'), $nama);
            $this->assertMatchesRegularExpression('/^inline; filename="[^"\r\n]*\.pdf"; filename\*=UTF-8\'\'[^\r\n;]*\.pdf$/', (string) $r->header('Content-Disposition'), $nama);
            $this->assertNull($r->header('X-Jahat'));
        }
        $sebelum = $this->sidik();
        $tolak   = [
            'program.pdf'   => ["MZ\x90\x00" . str_repeat("\0", 200), 'tidak diterima'],
            'halaman.pdf'   => ['<!doctype html><html><script>alert(1)</script></html>', 'tidak diterima'],
            'gambar.png'    => ['<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>', 'tidak diterima'],
            'animasi.png'   => ["GIF89a\x01\x00\x01\x00\x80\x00\x00\xff\xff\xff\x00\x00\x00!\xf9\x04\x00\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;", 'GIF'],
            'lama.pptx'     => ["\xD0\xCF\x11\xE0\xA1\xB1\x1A\xE1" . str_repeat("\0", 600), 'Office lama'],
            'makro.docx'    => [self::zip(['word/vbaProject.bin' => 'x'], 'docx'), 'bermakro'],
            'makro2.xlsx'   => [self::zip(['[Content_Types].xml' => '<Types><Override ContentType="application/vnd.ms-excel.sheet.macroEnabled.main+xml"/></Types>', 'xl/workbook.xml' => '<x/>']), 'bermakro'],
            'potong.png'    => [substr(self::gambar('png', 400, 300), 0, 120), 'rusak'],
            'kosong.pdf'    => ['', 'kosong'],
            'pdfpalsu.pdf'  => ['%PDF', 'tidak diterima'],
        ];
        foreach ($tolak as $nama => [$isi, $kata]) {
            $r = $this->unggah($ampu, "{$mt}/materi", ['jenis' => 'BERKAS', 'judul' => 'Ditolak', 'pertemuan' => ''], $nama, $isi);
            $this->assertSame(422, $r->status, $nama);
            $this->assertStringContainsString('data-galat', $r->body, $nama);
            $this->assertStringContainsString($kata, $r->body, $nama);
        }
        $this->assertSame($sebelum, $this->sidik(), 'unggahan yang ditolak menulis baris');
    }

    public function testGambarDitulisUlangTanpaMetadata(): void
    {
        [$d, $ampu, $mt] = $this->siap();
        $rahasia = 'RAHASIA-GPS-6.2088S-106.8456E';
        $asal    = self::jpegBermetadata($rahasia) . 'EKOR-TEMPELAN-' . $rahasia;
        $this->assertStringContainsString($rahasia, $asal);
        $id = $this->buatMateri($ampu, $mt, 'BERKAS', ['judul' => 'Foto papan tulis'], ['papan.jpg', $asal]);
        $r  = $ampu->get("{$mt}/materi/{$id}/berkas");
        $this->assertSame(200, $r->status);
        $this->assertSame('image/jpeg', $r->header('Content-Type'));
        $this->assertStringNotContainsString($rahasia, $r->body, 'metadata atau tempelan ikut tersimpan');
        $this->assertStringNotContainsString('Exif', $r->body);
        $this->assertStringNotContainsString('EKOR-TEMPELAN', $r->body);
        $this->assertNotSame(hash('sha256', $asal), hash('sha256', $r->body));
        $ukuran = getimagesizefromstring($r->body);
        $this->assertSame([40, 30], [$ukuran[0], $ukuran[1]], 'ukuran piksel tidak diubah');
    }

    /**
     * Batas 50 MB di aplikasi dan di PHP (KONTRAK.md §10): 49 MB diterima; 51 MB ditolak aplikasi;
     * 65 MB ditolak PHP (upload_max_filesize 64M) dan tetap dijawab aplikasi dengan kalimat yang
     * sama; permintaan di atas post_max_size (128M) dijawab filter sebelum CSRF. Semua dalam
     * bahasa pengguna, dan tidak ada yang tertulis.
     */
    public function testBatasUkuranDenganPesanTigaBahasa(): void
    {
        ini_set('memory_limit', '1G');
        [$d, $ampu, $mt] = $this->siap();
        $mb = 1024 * 1024;

        $id = $this->buatMateri($ampu, $mt, 'BERKAS', ['judul' => 'Hampir batas'], ['besar.pdf', self::pdf('49', 49 * $mb)]);
        $this->assertSame((string) (49 * $mb), $this->db->query("SELECT d.byte FROM materi_versi v JOIN dokumen d ON d.id = v.dokumen_id WHERE v.materi_id = {$id}")->fetch_assoc()['byte']);
        $r = $ampu->get("{$mt}/materi/{$id}/berkas");
        $this->assertSame(49 * $mb, strlen($r->body));
        $r->body = '';

        $sebelum = $this->sidik();
        $kalimat = ['id' => ['lebih besar dari 50 MB', 'Tautan'], 'en' => ['larger than 50 MB', 'Link material'], 'ar' => ['أكبر من 50 ميغابايت', 'رابط']];
        foreach ([51, 65] as $ukuran) {
            $isi = self::pdf('besar', $ukuran * $mb);
            foreach ($kalimat as $bahasa => $harap) {
                $this->idn->query("UPDATE users SET locale = '{$bahasa}' WHERE id = '{$d['pengampuX']['id']}'");
                $r = $this->unggah($ampu, "{$mt}/materi", ['jenis' => 'BERKAS', 'judul' => 'Terlalu besar', 'pertemuan' => ''], 'video.pdf', $isi);
                $this->assertSame(413, $r->status, "{$ukuran} MB, {$bahasa}");
                foreach ($harap as $h) {
                    $this->assertStringContainsString($h, $r->body, "{$ukuran} MB, {$bahasa}");
                }
                // Versi baru pada materi yang ada: penolakan yang sama.
                $r = $this->unggah($ampu, "{$mt}/materi/{$id}/versi", [], 'video.pdf', $isi);
                $this->assertSame(413, $r->status, "versi {$ukuran} MB, {$bahasa}");
                $this->assertStringContainsString($harap[0], $r->body);
            }
            unset($isi);
        }
        $this->idn->query("UPDATE users SET locale = 'id' WHERE id = '{$d['pengampuX']['id']}'");

        // Di atas post_max_size: PHP membuang seluruh form (termasuk token CSRF). Badan 130 MB
        // dialirkan, tidak dibangun di memori.
        $r = $this->alirkan($ampu, "{$mt}/materi", 130 * $mb);
        $this->assertSame(413, $r['status']);
        foreach ($kalimat as $harap) {
            $this->assertStringContainsString($harap[0], $r['body']);
        }
        $this->assertStringContainsString('data-terlalu-besar', $r['body']);
        $this->assertSame($sebelum, $this->sidik(), 'unggahan yang terlalu besar menulis baris');
    }

    /**
     * POST multipart sebesar $byte yang badannya dialirkan (nol semua), dengan cookie $http.
     *
     * @return array{status: int, body: string}
     */
    private function alirkan(Http $http, string $jalur, int $byte): array
    {
        $kuki = [];
        foreach ($http->cookies as $n => $v) {
            $kuki[] = "{$n}={$v}";
        }
        $kepala = "--batas\r\nContent-Disposition: form-data; name=\"berkas\"; filename=\"besar.pdf\"\r\nContent-Type: application/pdf\r\n\r\n";
        $ekor   = "\r\n--batas--\r\n";
        $sisa   = $byte;
        $awal   = $kepala;
        $ch     = curl_init(rtrim((string) getenv('APP_TES_URL'), '/') . $jalur);
        curl_setopt_array($ch, [
            CURLOPT_UPLOAD         => true,
            CURLOPT_CUSTOMREQUEST  => 'POST',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => 120,
            CURLOPT_INFILESIZE     => strlen($kepala) + $byte + strlen($ekor),
            CURLOPT_HTTPHEADER     => ['Content-Type: multipart/form-data; boundary=batas', 'X-Forwarded-Proto: https', 'X-Forwarded-For: ' . $http->ip, 'Cookie: ' . implode('; ', $kuki), 'Expect:'],
            CURLOPT_READFUNCTION   => static function ($ch, $fd, int $n) use (&$sisa, &$awal, &$ekor): string {
                if ($awal !== '') {
                    $k    = substr($awal, 0, $n);
                    $awal = (string) substr($awal, strlen($k));

                    return $k;
                }
                if ($sisa > 0) {
                    $k     = min($n, $sisa);
                    $sisa -= $k;

                    return str_repeat("\0", $k);
                }
                $k    = substr($ekor, 0, $n);
                $ekor = (string) substr($ekor, strlen($k));

                return $k;
            },
        ]);
        $body = curl_exec($ch);
        $this->assertNotFalse($body, 'permintaan besar gagal: ' . curl_error($ch));
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        curl_close($ch);

        return ['status' => $status, 'body' => (string) $body];
    }

    /**
     * Tidak ada alamat yang menjawab berkas tanpa lewat materinya: bukan /berkas/<kunci>, bukan
     * jalur disk, bukan /media, dengan atau tanpa sesi (KONTRAK.md §9 "File volume").
     */
    public function testBerkasTidakTerjangkauLewatAlamatLangsung(): void
    {
        [$d, $ampu, $mt] = $this->siap();
        $isi   = self::pdf('RAHASIA-ISI-BERKAS');
        $id    = $this->buatMateri($ampu, $mt, 'BERKAS', [], ['rahasia.pdf', $isi], true);
        $kunci = $this->db->query("SELECT d.kunci, d.id FROM materi_versi v JOIN dokumen d ON d.id = v.dokumen_id WHERE v.materi_id = {$id}")->fetch_assoc();
        $k     = $kunci['kunci'];
        $dua   = substr($k, 0, 2);
        $coba  = [
            "/berkas/{$k}", "/berkas/{$dua}/{$k}", "/srv/berkas/{$dua}/{$k}", "/media/{$dua}/{$k}", "/media/{$k}", "/{$k}", "/dokumen/{$kunci['id']}", "/dokumen/{$k}",
            "/materi/{$id}/berkas", "/materi/{$id}", "/kelas/materi/{$id}/berkas", "/berkas?kunci={$k}", "/../../srv/berkas/{$dua}/{$k}",
        ];
        foreach ([$this->tamu(), $ampu, $this->sebagai($d['mhsA']), $this->sebagai($d['superadmin'])] as $klien) {
            foreach ($coba as $jalur) {
                $r = $klien->get($jalur);
                $this->assertContains($r->status, [302, 400, 403, 404], $jalur);
                $this->assertStringNotContainsString('RAHASIA-ISI-BERKAS', $r->body, $jalur);
            }
        }
        // Tanpa sesi, alamat materinya sendiri hanya mengalihkan ke halaman masuk.
        $r = $this->tamu()->get("/kelas/{$d['kelasXA']}/materi/{$id}/berkas");
        $this->assertSame(302, $r->status);
        $this->assertSame('', trim($r->body));
        // Dengan hak, lewat materinya: dapat.
        $this->assertStringContainsString('RAHASIA-ISI-BERKAS', $this->sebagai($d['mhsA'])->get("/kelas/{$d['kelasXA']}/materi/{$id}/berkas")->body);
    }

    public function testBatasLajuUnggahPerPengguna(): void
    {
        [$d, $ampu, $mt] = $this->siap();
        $r = new \Redis();
        $u = parse_url((string) getenv('REDIS_URL'));
        $r->connect((string) $u['host'], (int) ($u['port'] ?? 6379));
        if (($u['pass'] ?? '') !== '') {
            $r->auth($u['pass']);
        }
        $r->select((int) ltrim((string) $u['path'], '/'));
        $this->assertSame(15, (int) ltrim((string) $u['path'], '/'), 'tes hanya memakai Redis DB 15');
        $r->set('unggah:' . $d['pengampuX']['id'], '60', ['ex' => 600]);
        $sebelum = $this->sidik();
        $jawab   = $this->unggah($ampu, "{$mt}/materi", ['jenis' => 'BERKAS', 'judul' => 'Ke-61', 'pertemuan' => ''], 'a.pdf', self::pdf());
        $this->assertSame(429, $jawab->status);
        $this->assertStringContainsString('terlalu banyak berkas', $jawab->body);
        $this->assertSame($sebelum, $this->sidik());
        // Pengguna lain tidak terkena.
        $this->buatMateri($this->sebagai($d['superadmin']), $mt, 'BERKAS', [], ['b.pdf', self::pdf()]);
        $r->del('unggah:' . $d['pengampuX']['id']);
    }
}
