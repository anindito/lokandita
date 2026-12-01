<?php

declare(strict_types=1);

namespace Tests\Materi;

use Lokandita\Auth\Testing\Http;
use Tests\Support\KelasCase;

/**
 * Materi (SPEC-LOKAKELAS.md §6; KONTRAK.md §26) lewat HTTP sungguhan: tingkat mata kuliah dan
 * kelas, draf / terbit / terjadwal / arsip, versi berkas, tautan, teks Markdown, jejak akses,
 * log audit, dan ekspor data sendiri.
 *
 * Gerbang K3 yang dibuktikan di sini: materi terjadwal muncul tepat waktu tanpa ada yang
 * bertindak; mahasiswa tidak pernah mendapat draf atau materi yang belum waktunya — di daftar,
 * di halaman, di berkas maupun di tautannya.
 */
final class MateriTest extends KelasCase
{
    /** @var array<string, mixed> */
    private array $d;

    private Http $ampu;

    private string $mt;

    private string $ka;

    private function siap(): void
    {
        $this->d = $this->dunia();
        $this->isiLangsung($this->d['matkulX'], $this->d['tahun'], 'Topik');
        $this->ampu = $this->sebagai($this->d['pengampuX']);
        $this->mt   = "/mata-kuliah/{$this->d['matkulX']}/{$this->d['tahun']}";
        $this->ka   = "/kelas/{$this->d['kelasXA']}";
    }

    /**
     * Semua cara mahasiswa bisa mendapat sebuah materi; semuanya harus 404 bila materi itu tidak
     * terlihat baginya, dan judulnya tidak boleh ada di halaman kelasnya.
     */
    private function assertTersembunyi(Http $mhs, int $id, string $judul, string $apa): void
    {
        $r = $mhs->get($this->ka);
        $this->assertSame(200, $r->status);
        $this->assertStringNotContainsString($judul, $r->body, "{$apa}: tampil di halaman kelas");
        $this->assertStringNotContainsString("/materi/{$id}", $r->body, "{$apa}: tertaut di halaman kelas");
        foreach (['', '/berkas', '/buka'] as $akhir) {
            $r = $mhs->get("{$this->ka}/materi/{$id}{$akhir}");
            $this->assertSame(404, $r->status, "{$apa}: {$akhir}");
            $this->assertStringNotContainsString($judul, $r->body);
            $this->assertStringNotContainsString('ISI-RAHASIA', $r->body);
            $this->assertNull($r->header('Location'));
        }
    }

    public function testDrafTerjadwalDanArsipTidakPernahSampaiKeMahasiswa(): void
    {
        $this->siap();
        $mhs = $this->sebagai($this->d['mhsA']);
        $ids = [
            'berkas' => $this->buatMateri($this->ampu, $this->mt, 'BERKAS', ['judul' => 'Judul Berkas Sembunyi', 'pertemuan' => '2'], ['a.pdf', self::pdf('ISI-RAHASIA')]),
            'tautan' => $this->buatMateri($this->ampu, $this->mt, 'TAUTAN', ['judul' => 'Judul Tautan Sembunyi', 'tautan' => 'https://contoh.test/ISI-RAHASIA']),
            'teks'   => $this->buatMateri($this->sebagai($this->d['pengajarA']), $this->ka, 'TEKS', ['judul' => 'Judul Teks Sembunyi', 'teks' => 'ISI-RAHASIA teks']),
        ];
        $judul = ['berkas' => 'Judul Berkas Sembunyi', 'tautan' => 'Judul Tautan Sembunyi', 'teks' => 'Judul Teks Sembunyi'];
        $dasar = ['berkas' => $this->mt, 'tautan' => $this->mt, 'teks' => $this->ka];

        // 1. Draf.
        foreach ($ids as $k => $id) {
            $this->assertTersembunyi($mhs, $id, $judul[$k], "draf {$k}");
        }
        // 2. Terjadwal satu jam lagi.
        $nanti = (new \DateTimeImmutable('+1 hour', new \DateTimeZone('Asia/Jakarta')));
        foreach ($ids as $k => $id) {
            $r = $this->kirim($this->ampu, "{$dasar[$k]}/materi/{$id}/status", ['tindakan' => 'jadwalkan', 'tanggal' => $nanti->format('Y-m-d'), 'jam' => $nanti->format('H:i')]);
            $this->assertSame(303, $r->status, $k);
            $this->assertTersembunyi($mhs, $id, $judul[$k], "terjadwal {$k}");
        }
        $this->assertSame('3', $this->db->query("SELECT COUNT(*) AS n FROM materi WHERE status = 'TERBIT' AND terbit_pada > UTC_TIMESTAMP()")->fetch_assoc()['n']);
        $this->assertStringContainsString('data-status="TERJADWAL"', $this->ampu->get($this->ka)->body);
        $sidikAkses = $this->db->query('SELECT COUNT(*) AS n FROM akses_materi')->fetch_assoc()['n'];
        $this->assertSame('0', $sidikAkses, 'percobaan yang ditolak tidak tercatat sebagai akses');

        // 3. Waktunya tiba: hanya waktu tersimpan yang digeser; TIDAK ada yang menekan apa pun.
        $audit = $this->db->query('SELECT COUNT(*) AS n FROM log_audit')->fetch_assoc()['n'];
        $this->db->query("UPDATE materi SET terbit_pada = UTC_TIMESTAMP() - INTERVAL 1 SECOND WHERE status = 'TERBIT'");
        $r = $mhs->get($this->ka);
        foreach ($judul as $j) {
            $this->assertStringContainsString($j, $r->body, 'materi terjadwal tidak muncul pada waktunya');
        }
        $this->assertStringContainsString('ISI-RAHASIA', $mhs->get("{$this->ka}/materi/{$ids['berkas']}/berkas")->body);
        $r = $mhs->get("{$this->ka}/materi/{$ids['tautan']}/buka");
        $this->assertSame(303, $r->status);
        $this->assertSame('https://contoh.test/ISI-RAHASIA', $r->header('Location'));
        $this->assertStringContainsString('ISI-RAHASIA teks', $mhs->get("{$this->ka}/materi/{$ids['teks']}")->body);
        $this->assertSame($audit, $this->db->query('SELECT COUNT(*) AS n FROM log_audit')->fetch_assoc()['n']);
        // Mahasiswa kelas lain: materi mata kuliah ya, materi kelas XA tidak.
        $r = $this->sebagai($this->d['mhsB'])->get("/kelas/{$this->d['kelasXB']}");
        $this->assertStringContainsString($judul['berkas'], $r->body);
        $this->assertStringNotContainsString($judul['teks'], $r->body);

        // 4. Ditarik ke draf, lalu diarsipkan: hilang lagi.
        foreach (['tarik', 'arsipkan'] as $tindakan) {
            foreach ($ids as $k => $id) {
                $this->assertSame(303, $this->kirim($this->ampu, "{$dasar[$k]}/materi/{$id}/status", ['tindakan' => $tindakan])->status, "{$tindakan} {$k}");
                $this->assertTersembunyi($mhs, $id, $judul[$k], "{$tindakan} {$k}");
            }
        }
        // Tidak ada yang terhapus: ketiganya ARSIP, berkasnya masih bisa dibuka staf.
        $this->assertSame('3', $this->db->query("SELECT COUNT(*) AS n FROM materi WHERE status = 'ARSIP'")->fetch_assoc()['n']);
        $this->assertStringContainsString('ISI-RAHASIA', $this->ampu->get("{$this->mt}/materi/{$ids['berkas']}/berkas")->body);
    }

    public function testPerubahanStatusDanJadwalTercatatDiLogAudit(): void
    {
        $this->siap();
        $id = $this->buatMateri($this->ampu, $this->mt, 'TAUTAN', ['judul' => 'Tautan audit', 'tautan' => 'https://lokakode.lokandita.com/soal/1']);
        $st = "{$this->mt}/materi/{$id}/status";
        $this->assertSame('materi', $this->audit('materi.dibuat')[0]['target_tipe']);
        $this->assertSame('mata_kuliah', $this->audit('materi.dibuat')[0]['sesudah']['tingkat']);

        // Jadwal di masa lalu, tanggal ngawur, tindakan yang tidak berlaku: ditolak tanpa perubahan.
        $sebelum = $this->sidik();
        foreach ([['tindakan' => 'jadwalkan', 'tanggal' => '2020-01-01', 'jam' => '08:00'], ['tindakan' => 'jadwalkan', 'tanggal' => '2026-02-31', 'jam' => '08:00'],
            ['tindakan' => 'jadwalkan', 'tanggal' => '', 'jam' => ''], ['tindakan' => 'tarik'], ['tindakan' => 'pulihkan'], ['tindakan' => 'hapus'], ['tindakan' => '']] as $isian) {
            $this->assertSame(422, $this->kirim($this->ampu, $st, $isian)->status, json_encode($isian));
        }
        $this->assertSame($sebelum, $this->sidik());

        $besok = new \DateTimeImmutable('+1 day 09:30', new \DateTimeZone('Asia/Jakarta'));
        $lusa  = new \DateTimeImmutable('+2 day 13:00', new \DateTimeZone('Asia/Jakarta'));
        $this->assertSame(303, $this->kirim($this->ampu, $st, ['tindakan' => 'jadwalkan', 'tanggal' => $besok->format('Y-m-d'), 'jam' => '09:30'])->status);
        // Disimpan UTC, ditampilkan WIB.
        $utc = $besok->setTimezone(new \DateTimeZone('UTC'))->format('Y-m-d H:i:s');
        $this->assertSame($utc, $this->db->query("SELECT terbit_pada FROM materi WHERE id = {$id}")->fetch_assoc()['terbit_pada']);
        $r = $this->ampu->get("{$this->mt}/materi/{$id}");
        $this->assertStringContainsString($besok->format('d-m-Y') . ' 09:30 WIB', $r->body);
        $this->assertSame($besok->format('Y-m-d'), self::nilai($r->body, 'j-tanggal'));
        $this->assertSame(303, $this->kirim($this->ampu, $st, ['tindakan' => 'jadwalkan', 'tanggal' => $lusa->format('Y-m-d'), 'jam' => '13:00'])->status);
        $this->assertSame(303, $this->kirim($this->ampu, $st, ['tindakan' => 'terbitkan'])->status);
        // Yang sudah tampil tidak bisa dijadwalkan ke masa depan tanpa ditarik dulu.
        $r = $this->kirim($this->ampu, $st, ['tindakan' => 'jadwalkan', 'tanggal' => $lusa->format('Y-m-d'), 'jam' => '13:00']);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('Tarik dulu ke draf', $r->body);
        $this->assertSame(422, $this->kirim($this->ampu, $st, ['tindakan' => 'terbitkan'])->status);
        foreach (['tarik', 'arsipkan', 'pulihkan'] as $t) {
            $this->assertSame(303, $this->kirim($this->ampu, $st, ['tindakan' => $t])->status, $t);
        }
        $this->assertSame('DRAF', $this->db->query("SELECT status FROM materi WHERE id = {$id}")->fetch_assoc()['status']);

        foreach (['materi.dijadwalkan' => 1, 'materi.jadwal_diubah' => 1, 'materi.diterbitkan' => 1, 'materi.ditarik' => 1, 'materi.diarsipkan' => 1, 'materi.dipulihkan' => 1] as $aksi => $n) {
            $baris = $this->audit($aksi);
            $this->assertCount($n, $baris, $aksi);
            $this->assertSame((string) $id, $baris[0]['target_id'], $aksi);
            $this->assertSame($this->d['pengampuX']['id'], $baris[0]['pelaku_id'], $aksi);
            $this->assertSame((string) $this->d['matkulX'], (string) $baris[0]['course_id'], $aksi);
            $this->assertArrayHasKey('status', $baris[0]['sebelum'], $aksi);
        }
        $this->assertEquals(['status' => 'DRAF', 'terbit_pada' => null], $this->audit('materi.dijadwalkan')[0]['sebelum']);
        $this->assertSame($utc, $this->audit('materi.dijadwalkan')[0]['sesudah']['terbit_pada']);
        $this->assertSame($utc, $this->audit('materi.jadwal_diubah')[0]['sebelum']['terbit_pada']);
        // Tidak ada rute hapus.
        foreach (['DELETE', 'PUT', 'PATCH'] as $metode) {
            $this->assertContains($this->ampu->send($metode, "{$this->mt}/materi/{$id}", null)->status, [403, 404, 405], $metode);
        }
        $this->assertContains($this->kirim($this->ampu, "{$this->mt}/materi/{$id}/hapus")->status, [404, 405]);
        $this->assertSame('1', $this->db->query("SELECT COUNT(*) AS n FROM materi WHERE id = {$id}")->fetch_assoc()['n']);
    }

    public function testMenggantiBerkasMenyimpanVersiLamaDanMahasiswaMendapatYangTerbaru(): void
    {
        $this->siap();
        $mhs = $this->sebagai($this->d['mhsA']);
        $id  = $this->buatMateri($this->ampu, $this->mt, 'BERKAS', ['judul' => 'Salindia minggu 1'], ['v1.pdf', self::pdf('VERSI-SATU')], true);
        $this->assertStringContainsString('VERSI-SATU', $mhs->get("{$this->ka}/materi/{$id}/berkas")->body);

        $r = $this->unggah($this->ampu, "{$this->mt}/materi/{$id}/versi", [], 'v2.pptx', self::zip(['ppt/catatan.txt' => 'VERSI-DUA'], 'pptx'));
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
        $this->assertSame('2', $this->db->query("SELECT COUNT(*) AS n FROM materi_versi WHERE materi_id = {$id}")->fetch_assoc()['n']);
        $this->assertSame('2', $this->db->query('SELECT COUNT(*) AS n FROM dokumen')->fetch_assoc()['n']);

        // Mahasiswa: hanya yang terbaru, dan tidak ada jalan ke versi lama.
        $r = $mhs->get("{$this->ka}/materi/{$id}/berkas");
        $this->assertSame(200, $r->status);
        $this->assertStringStartsWith('attachment;', (string) $r->header('Content-Disposition'));
        $this->assertStringContainsString('v2.pptx', (string) $r->header('Content-Disposition'));
        $this->assertStringNotContainsString('VERSI-SATU', $r->body);
        foreach ([1, 2] as $v) {
            $this->assertSame(403, $mhs->get("{$this->ka}/materi/{$id}/versi/{$v}/berkas")->status, "mahasiswa pada versi {$v}");
            $this->assertSame(403, $mhs->get("{$this->mt}/materi/{$id}/versi/{$v}/berkas")->status);
        }
        // Staf: daftar versi, dan tiap versi bisa diunduh — dari halaman mata kuliah maupun kelas.
        $r = $this->ampu->get("{$this->mt}/materi/{$id}");
        $this->assertStringContainsString('data-versi-nomor="1"', $r->body);
        $this->assertStringContainsString('data-versi-nomor="2"', $r->body);
        $this->assertStringContainsString('VERSI-SATU', $this->ampu->get("{$this->mt}/materi/{$id}/versi/1/berkas")->body);
        $ajar = $this->sebagai($this->d['pengajarA']);
        $this->assertStringContainsString('VERSI-SATU', $ajar->get("{$this->ka}/materi/{$id}/versi/1/berkas")->body);
        $this->assertSame('application/pdf', $ajar->header('Content-Type'));
        $this->assertSame(404, $this->ampu->get("{$this->mt}/materi/{$id}/versi/3/berkas")->status);
        $this->assertSame(404, $this->ampu->get("{$this->mt}/materi/{$id}/versi/0/berkas")->status);

        $audit = $this->audit('materi.versi_diunggah');
        $this->assertCount(2, $audit);
        $this->assertSame(1, $audit[1]['sebelum']['versi']);
        $this->assertSame('v1.pdf', $audit[1]['sebelum']['nama']);
        // Kolom JSON MySQL mengurutkan kuncinya sendiri: yang dibandingkan isinya, bukan urutannya.
        $this->assertEquals(['versi' => 2, 'nama' => 'v2.pptx', 'tipe' => 'pptx'], array_intersect_key($audit[1]['sesudah'], ['versi' => 1, 'nama' => 1, 'tipe' => 1]));
        // Versi untuk materi yang bukan berkas: tidak ada.
        $tautan = $this->buatMateri($this->ampu, $this->mt, 'TAUTAN', ['tautan' => 'https://contoh.test/']);
        $this->assertSame(404, $this->unggah($this->ampu, "{$this->mt}/materi/{$tautan}/versi", [], 'x.pdf', self::pdf())->status);
        $this->assertSame(404, $this->ampu->get("{$this->mt}/materi/{$tautan}/berkas")->status);
    }

    public function testTautanHanyaHttpsDanDibukaDiTabBaru(): void
    {
        $this->siap();
        $sebelum = $this->sidik();
        $buruk   = [
            'javascript:alert(1)', 'JAVASCRIPT:alert(1)', 'data:text/html,<script>alert(1)</script>', 'http://contoh.test/', '//contoh.test/', 'ftp://contoh.test/a',
            'vbscript:msgbox(1)', 'file:///etc/passwd', 'https://', 'https:///jalur', 'https://pengguna:sandi@contoh.test/', 'https://pengguna@contoh.test/',
            'https://contoh.test/a b', "https://contoh.test/\njavascript:alert(1)", ' ', 'contoh.test', 'https:contoh.test', 'https://contoh.test/"onmouseover="x', 'https://contoh.test/' . str_repeat('a', 2000),
        ];
        foreach ($buruk as $t) {
            $r = $this->kirim($this->ampu, "{$this->mt}/materi", ['jenis' => 'TAUTAN', 'judul' => 'Tautan buruk', 'pertemuan' => '', 'tautan' => $t]);
            $this->assertSame(422, $r->status, $t);
            $this->assertStringContainsString('https://', $r->body);
        }
        $this->assertSame($sebelum, $this->sidik(), 'tautan yang ditolak tersimpan');

        $baik = ['https://www.youtube.com/watch?v=abc123&t=10s', 'https://drive.google.com/file/d/1AbC/view?usp=sharing', 'https://lokakode.lokandita.com/kelas/3/pertemuan/2', 'https://lokaujian.lokandita.com/ujian/5/masuk', 'https://contoh.test/jalur/%D8%B9?q=1#bagian'];
        $mhs  = $this->sebagai($this->d['mhsA']);
        foreach ($baik as $t) {
            $id = $this->buatMateri($this->ampu, $this->mt, 'TAUTAN', ['judul' => 'Tautan baik', 'tautan' => $t], null, true);
            $this->assertSame($t, $this->db->query("SELECT tautan FROM materi WHERE id = {$id}")->fetch_assoc()['tautan'], 'disimpan apa adanya');
            $r = $mhs->get("{$this->ka}/materi/{$id}/buka");
            $this->assertSame(303, $r->status);
            $this->assertSame($t, $r->header('Location'));
            // Halaman staf: tautan asli, tab baru, noopener noreferrer.
            $this->assertMatchesRegularExpression('#<a href="[^"]+" target="_blank" rel="noopener noreferrer"[^>]*data-tautan>#', $this->ampu->get("{$this->mt}/materi/{$id}")->body);
        }
        // Halaman mahasiswa: tidak ada alamat luar sebagai href; semuanya lewat /buka, tab baru.
        $r = $mhs->get($this->ka);
        $this->assertSame(count($baik), preg_match_all('#<a href="/kelas/\d+/materi/\d+/buka" target="_blank" rel="noopener noreferrer"#', $r->body));
        $this->assertStringNotContainsString('youtube.com', $r->body);
        // Sunting dengan tautan buruk juga ditolak; tautan yang entah bagaimana buruk di basis data tidak dialihkan.
        $this->assertSame(422, $this->kirim($this->ampu, "{$this->mt}/materi/{$id}", ['judul' => 'x', 'pertemuan' => '', 'tautan' => 'javascript:alert(1)'])->status);
        $this->db->query("UPDATE materi SET tautan = 'javascript:alert(1)' WHERE id = {$id}");
        $r = $mhs->get("{$this->ka}/materi/{$id}/buka");
        $this->assertSame(404, $r->status);
        $this->assertNull($r->header('Location'));
    }

    public function testTeksMarkdownTidakMenjalankanHtmlAtauSkrip(): void
    {
        $this->siap();
        $teks = "# Judul bagian\n\nParagraf **tebal** dan `kode`.\n\n<script>alert('XSS-1')</script>\n\n<img src=x onerror=\"alert('XSS-2')\">\n\n"
            . "[klik](javascript:alert('XSS-3')) [data](data:text/html;base64,PHNjcmlwdD4=) [aman](https://contoh.test/a)\n\n<iframe src=\"https://jahat.test\"></iframe>\n\nمرحبا بالعالم\n";
        $id = $this->buatMateri($this->sebagai($this->d['pengajarA']), $this->ka, 'TEKS', ['judul' => 'Catatan <b>kuliah</b>', 'teks' => $teks, 'pertemuan' => '3'], null, true);
        foreach ([$this->sebagai($this->d['mhsA']), $this->sebagai($this->d['pengajarA'])] as $klien) {
            $r = $klien->get("{$this->ka}/materi/{$id}");
            $this->assertSame(200, $r->status);
            $isi = preg_match('#<article[^>]*data-materi-teks[^>]*>(.*?)</article>#s', $r->body, $m) === 1 ? $m[1] : '';
            $this->assertStringContainsString('<h1>Judul bagian</h1>', $isi);
            $this->assertStringContainsString('<strong>tebal</strong>', $isi);
            $this->assertStringContainsString('مرحبا بالعالم', $isi);
            $this->assertStringContainsString('&lt;script&gt;', $isi, 'HTML mentah tampil sebagai teks');
            // "onerror=" boleh ada sebagai TEKS (di dalam &lt;img …&gt;); yang tidak boleh ada adalah tag-nya.
            foreach (['<script', '<img', '<iframe', 'href="javascript:', 'href="data:', 'javascript:alert', 'base64,'] as $bahaya) {
                $this->assertStringNotContainsString($bahaya, $isi, $bahaya);
            }
            $this->assertSame(1, preg_match('#<a ([^>]*)>aman</a>#', $isi, $a));
            foreach (['href="https://contoh.test/a"', 'target="_blank"', 'noopener', 'noreferrer'] as $atribut) {
                $this->assertStringContainsString($atribut, $a[1]);
            }
            $this->assertStringContainsString('<a>klik</a>', $isi, 'tautan javascript: kehilangan alamatnya');
            $this->assertStringContainsString('Catatan &lt;b&gt;kuliah&lt;/b&gt;', $r->body);
            // CSP tidak berubah: tanpa unsafe-inline untuk skrip.
            $csp = (string) $r->header('Content-Security-Policy');
            $this->assertStringContainsString("script-src 'self' 'nonce-", $csp);
            $this->assertStringNotContainsString("'unsafe-inline'", $csp);
            $this->assertStringContainsString("object-src 'none'", $csp);
        }
        // Teks kosong dan terlalu panjang ditolak.
        $ajar = $this->sebagai($this->d['pengajarA']);
        $this->assertSame(422, $this->kirim($ajar, "{$this->ka}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => '   '])->status);
        $this->assertSame(422, $this->kirim($ajar, "{$this->ka}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => str_repeat('a', 20001)])->status);
        $this->assertSame(422, $this->kirim($ajar, "{$this->ka}/materi", ['jenis' => 'TEKS', 'judul' => '', 'pertemuan' => '', 'teks' => 'a'])->status);
        $this->assertSame(422, $this->kirim($ajar, "{$this->ka}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '17', 'teks' => 'a'])->status);
        $this->assertSame(422, $this->kirim($ajar, "{$this->ka}/materi", ['jenis' => 'VIDEO', 'judul' => 'x', 'pertemuan' => ''])->status);
    }

    public function testJejakAksesXDariYDanSiapaYangBelum(): void
    {
        $this->siap();
        $d = $this->d;
        // Kelas XA: Ani dan dua mahasiswa lagi (Mundur sudah tidak AKTIF dan tidak dihitung).
        $cici = $this->user('mahasiswa', 'Mahasiswa Cici');
        $dodi = $this->user('mahasiswa', 'Mahasiswa Dodi');
        \Lokandita\Auth\Testing\RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $cici['id']);
        \Lokandita\Auth\Testing\RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $dodi['id']);
        $berkas = $this->buatMateri($this->ampu, $this->mt, 'BERKAS', ['judul' => 'Berkas jejak'], ['a.pdf', self::pdf()], true);
        $tautan = $this->buatMateri($this->ampu, $this->mt, 'TAUTAN', ['judul' => 'Tautan jejak', 'tautan' => 'https://contoh.test/'], null, true);
        $teks   = $this->buatMateri($this->ampu, $this->mt, 'TEKS', ['judul' => 'Teks jejak', 'teks' => 'isi'], null, true);
        $ajar   = $this->sebagai($d['pengajarA']);

        // Staf membuka semuanya: tidak dihitung.
        foreach ([$this->ampu, $ajar, $this->sebagai($d['superadmin'])] as $staf) {
            $staf->get("{$this->ka}/materi/{$berkas}/berkas");
            $staf->get("{$this->ka}/materi/{$tautan}/buka");
            $staf->get("{$this->ka}/materi/{$teks}");
        }
        $this->assertSame('0', $this->db->query('SELECT COUNT(*) AS n FROM akses_materi')->fetch_assoc()['n']);
        $this->assertStringContainsString('0 dari 3 mahasiswa', $ajar->get("{$this->ka}/materi/{$berkas}/jejak")->body);

        // Ani mengunduh berkas dua kali dan membuka tautan; Cici membuka halaman teks. Melihat
        // halaman materi berkas atau daftar kelas saja BUKAN membuka.
        $ani = $this->sebagai($d['mhsA']);
        $ani->get($this->ka);
        $ani->get("{$this->ka}/materi/{$berkas}");
        $this->assertSame('0', $this->db->query('SELECT COUNT(*) AS n FROM akses_materi')->fetch_assoc()['n']);
        $ani->get("{$this->ka}/materi/{$berkas}/berkas");
        $this->db->query('UPDATE akses_materi SET pertama_dibuka = pertama_dibuka - INTERVAL 2 HOUR, terakhir_dibuka = terakhir_dibuka - INTERVAL 2 HOUR');
        $ani->get("{$this->ka}/materi/{$berkas}/berkas");
        $ani->get("{$this->ka}/materi/{$tautan}/buka");
        $this->sebagai($cici)->get("{$this->ka}/materi/{$teks}");
        // Mahasiswa kelas XB membuka materi mata kuliah yang sama: dihitung di kelasnya, bukan di XA.
        $this->sebagai($d['mhsB'])->get("/kelas/{$d['kelasXB']}/materi/{$berkas}/berkas");

        $baris = $this->db->query("SELECT * FROM akses_materi WHERE materi_id = {$berkas} AND user_id = '{$d['mhsA']['id']}'")->fetch_assoc();
        $this->assertSame((string) $d['kelasXA'], (string) $baris['class_id']);
        $this->assertGreaterThan(strtotime($baris['pertama_dibuka']) + 7000, strtotime($baris['terakhir_dibuka']), 'pertama dibuka tidak ditimpa');

        $r = $ajar->get("{$this->ka}/materi/{$berkas}/jejak");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('1 dari 3 mahasiswa', $r->body);
        $belum = preg_match('#<table data-jejak-belum>.*?</table>#s', $r->body, $m) === 1 ? $m[0] : '';
        $sudah = preg_match('#<table data-jejak-sudah>.*?</table>#s', $r->body, $m) === 1 ? $m[0] : '';
        $this->assertStringContainsString('Mahasiswa Cici', $belum);
        $this->assertStringContainsString('Mahasiswa Dodi', $belum);
        $this->assertStringContainsString($dodi['nomor_induk'], $belum);
        $this->assertStringNotContainsString('Mahasiswa Ani', $belum);
        $this->assertStringContainsString('Mahasiswa Ani', $sudah);
        foreach (['Mahasiswa Budi', 'Mahasiswa Mundur', $d['mhsB']['nomor_induk']] as $bukan) {
            $this->assertStringNotContainsString((string) $bukan, $r->body, "{$bukan} bukan mahasiswa aktif kelas ini");
        }
        // Daftar kelas staf dan halaman materi: angka yang sama.
        $r = $ajar->get($this->ka);
        $this->assertSame(3, preg_match_all('#data-jejak-ringkas>1 dari 3 mahasiswa<#', $r->body), 'tiga materi, masing-masing dibuka satu mahasiswa');
        // Pengampu di halaman mata kuliah: per kelas yang dilihatnya.
        $r = $this->ampu->get("{$this->mt}/materi/{$berkas}");
        $this->assertMatchesRegularExpression('#data-jejak-kelas="' . $d['kelasXA'] . '">.*?1 dari 3 mahasiswa#s', $r->body);
        $this->assertMatchesRegularExpression('#data-jejak-kelas="' . $d['kelasXB'] . '">.*?1 dari 1 mahasiswa#s', $r->body);
        // Pengajar A di halaman mata kuliah hanya melihat kelasnya.
        $r = $ajar->get("{$this->mt}/materi/{$berkas}");
        $this->assertStringContainsString('data-jejak-kelas="' . $d['kelasXA'] . '"', $r->body);
        $this->assertStringNotContainsString('data-jejak-kelas="' . $d['kelasXB'] . '"', $r->body);
        // Mahasiswa tidak mendapat jejak, juga jejaknya sendiri di rute staf.
        $this->assertSame(403, $ani->get("{$this->ka}/materi/{$berkas}/jejak")->status);

        // Mahasiswa yang keluar dari roster tidak lagi dihitung di Y; barisnya tetap ada.
        $this->roster->query("UPDATE enrollments SET status = 'MENGUNDURKAN_DIRI' WHERE user_id = '{$d['mhsA']['id']}'");
        $this->assertStringContainsString('0 dari 2 mahasiswa', $ajar->get("{$this->ka}/materi/{$berkas}/jejak")->body);
        $this->assertSame('1', $this->db->query("SELECT COUNT(*) AS n FROM akses_materi WHERE materi_id = {$berkas} AND user_id = '{$d['mhsA']['id']}'")->fetch_assoc()['n']);
    }

    public function testTingkatMataKuliahDanKelasSertaSiapaBolehMengubah(): void
    {
        $this->siap();
        $d    = $this->d;
        $ajar = $this->sebagai($d['pengajarA']);
        $mk   = $this->buatMateri($this->ampu, $this->mt, 'TEKS', ['judul' => 'Milik mata kuliah', 'teks' => 'a', 'pertemuan' => '4'], null, true);
        $kls  = $this->buatMateri($ajar, $this->ka, 'TEKS', ['judul' => 'Milik kelas XA', 'teks' => 'b'], null, true);
        $this->assertNull($this->db->query("SELECT class_id FROM materi WHERE id = {$mk}")->fetch_assoc()['class_id']);
        $this->assertSame((string) $d['kelasXA'], (string) $this->db->query("SELECT class_id FROM materi WHERE id = {$kls}")->fetch_assoc()['class_id']);

        // Halaman mata kuliah: hanya materi tingkat mata kuliah. Halaman kelas: keduanya.
        $r = $this->ampu->get($this->mt);
        $this->assertStringContainsString('Milik mata kuliah', $r->body);
        $this->assertStringNotContainsString('Milik kelas XA', $r->body);
        $this->assertSame(404, $this->ampu->get("{$this->mt}/materi/{$kls}")->status, 'materi kelas tidak ada di lingkup halaman mata kuliah');
        $r = $ajar->get($this->ka);
        $this->assertStringContainsString('Milik mata kuliah', $r->body);
        $this->assertStringContainsString('Milik kelas XA', $r->body);
        // Mahasiswa: satu linimasa; materi pertemuan 4 ada di dalam kartu pertemuan 4.
        $r = $this->sebagai($d['mhsA'])->get($this->ka);
        $this->assertMatchesRegularExpression('#<li class="kartu" data-nomor="4">(?:(?!</li>\s*<li class="kartu").)*Milik mata kuliah#s', $r->body);
        $this->assertMatchesRegularExpression('#data-materi-umum>.*Milik kelas XA#s', $r->body);

        // Pengajar: melihat materi mata kuliah, tidak boleh mengubahnya (403), tidak boleh menambahnya.
        $r = $ajar->get("{$this->ka}/materi/{$mk}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('data-hanya-baca', $r->body);
        $this->assertStringNotContainsString('<form method="post"', self::inti($r->body, ''));
        $sebelum = $this->sidik();
        foreach ([$this->ka, $this->mt] as $dasar) {
            $this->assertSame(403, $this->kirim($ajar, "{$dasar}/materi/{$mk}", ['judul' => 'Curian', 'pertemuan' => '', 'teks' => 'x'])->status, $dasar);
            $this->assertSame(403, $this->kirim($ajar, "{$dasar}/materi/{$mk}/status", ['tindakan' => 'arsipkan'])->status, $dasar);
            $this->assertSame(403, $this->unggah($ajar, "{$dasar}/materi/{$mk}/versi", [], 'a.pdf', self::pdf())->status, $dasar);
        }
        $this->assertSame(403, $ajar->get("{$this->mt}/materi/baru")->status);
        $this->assertSame(403, $this->kirim($ajar, "{$this->mt}/materi", ['jenis' => 'TEKS', 'judul' => 'Curian', 'pertemuan' => '', 'teks' => 'x'])->status);
        $this->assertSame($sebelum, $this->sidik());
        // Pengampu boleh mengubah materi kelas mana pun dari mata kuliahnya, dan materi mata kuliah dari halaman kelas.
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/materi/{$kls}", ['judul' => 'Milik kelas XA (disunting)', 'pertemuan' => '5', 'teks' => 'b2'])->status);
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/materi/{$mk}", ['judul' => 'Milik mata kuliah', 'pertemuan' => '4', 'teks' => 'a2'])->status);
        $audit = $this->audit('materi.diubah');
        $this->assertCount(2, $audit);
        $this->assertEquals(['judul' => 'Milik kelas XA', 'pertemuan' => null, 'tautan' => null, 'teks' => 'b'], $audit[0]['sebelum']);
        $this->assertEquals(['judul' => 'Milik kelas XA (disunting)', 'pertemuan' => 5, 'tautan' => null, 'teks' => 'b2'], $audit[0]['sesudah']);
        $this->assertSame((string) $d['kelasXA'], (string) $audit[0]['class_id']);
        // Simpan tanpa perubahan: tidak ada baris audit baru.
        $this->assertSame(303, $this->kirim($this->ampu, "{$this->ka}/materi/{$mk}", ['judul' => 'Milik mata kuliah', 'pertemuan' => '4', 'teks' => 'a2'])->status);
        $this->assertCount(2, $this->audit('materi.diubah'));

        // Tahun yang tidak aktif dan kelas arsip: dibaca saja.
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');
        $lama = "/mata-kuliah/{$d['matkulX']}/{$d['tahunLama']}";
        $this->assertSame(403, $this->ampu->get("{$lama}/materi/baru")->status);
        $this->assertSame(403, $this->kirim($this->ampu, "{$lama}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => 'x'])->status);
        $this->assertSame(403, $this->kirim($this->ampu, "/kelas/{$d['kelasXArsip']}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => 'x'])->status);
        $this->assertSame(403, $this->kirim($this->ampu, "/kelas/{$d['kelasXLama']}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => 'x'])->status);
        // Mata kuliah yang belum disiapkan: belum bisa diberi materi.
        $y = $this->sebagai($d['pengampuY']);
        $r = $this->kirim($y, "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}/materi", ['jenis' => 'TEKS', 'judul' => 'x', 'pertemuan' => '', 'teks' => 'x']);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('belum disiapkan', $r->body);
    }

    public function testDataSayaHanyaMemuatMilikSendiri(): void
    {
        $this->siap();
        $d  = $this->d;
        $id = $this->buatMateri($this->ampu, $this->mt, 'BERKAS', ['judul' => 'Berkas untuk ekspor'], ['ekspor.pdf', self::pdf()], true);
        $this->sebagai($d['mhsA'])->get("{$this->ka}/materi/{$id}/berkas");
        $this->sebagai($d['mhsB'])->get("/kelas/{$d['kelasXB']}/materi/{$id}/berkas");

        $ani = $this->sebagai($d['mhsA']);
        $this->assertSame(200, $ani->get('/data-saya')->status);
        $r = $this->kirim($ani, '/data-saya/unduh');
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('lokandita-lokakelas-data-saya.json', (string) $r->header('Content-Disposition'));
        $j = $r->json();
        $this->assertSame('lokakelas', $j['aplikasi']);
        $this->assertSame($d['mhsA']['id'], $j['pengguna']);
        $this->assertCount(1, $j['materi_dibuka']);
        $this->assertSame(['judul' => 'Berkas untuk ekspor', 'jenis' => 'BERKAS', 'mata_kuliah' => 'UJX101', 'kelas' => 'XA'], array_intersect_key($j['materi_dibuka'][0], ['judul' => 1, 'jenis' => 1, 'mata_kuliah' => 1, 'kelas' => 1]));
        $this->assertSame([], $j['materi_dibuat']);
        $this->assertSame([], $j['berkas_diunggah']);
        $this->assertStringNotContainsString($d['mhsB']['id'], $r->body);
        $this->assertStringNotContainsString($d['pengampuX']['id'], $r->body);
        $this->assertSame(429, $this->kirim($ani, '/data-saya/unduh')->status, 'paling banyak sekali per 60 detik');
        $this->assertCount(1, $this->audit('data.diekspor'));

        $j = $this->kirim($this->ampu, '/data-saya/unduh')->json();
        $this->assertSame([], $j['materi_dibuka']);
        $this->assertSame('Berkas untuk ekspor', $j['materi_dibuat'][0]['judul']);
        $this->assertSame(['nama' => 'ekspor.pdf', 'tipe' => 'pdf'], array_intersect_key($j['berkas_diunggah'][0], ['nama' => 1, 'tipe' => 1]));
        $this->assertContains('materi.diterbitkan', array_column($j['tindakan'], 'aksi'));
        $this->assertStringNotContainsString($d['mhsA']['id'], json_encode($j));
    }
}
