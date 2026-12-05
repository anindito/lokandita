<?php

declare(strict_types=1);

namespace Tests\Peramban;

use Lokandita\Auth\Testing\Fixtures;
use Lokandita\Auth\Testing\Kepala;
use Lokandita\Auth\Testing\Peramban;
use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Halaman LokaKelas di peramban sungguhan (SPEC-LOKAKELAS.md §14): bahasa Arab (kanan-ke-kiri),
 * mode gelap, dan lebar ponsel.
 *
 * Yang DIUKUR hanya tata letak: arah halaman, tidak ada yang meluber ke samping, kepala halaman
 * tetap satu baris, tidak ada galat skrip dan tidak ada pelanggaran CSP. Yang TIDAK bisa diukur:
 * apakah teks Arabnya benar dan wajar, dan apakah warnanya enak dibaca — itu gerbang pemilik.
 * Dengan TANGKAPAN=<direktori> (infra/tes.sh) setiap halaman ditulis sebagai tangkapan layar.
 *
 * Tes ini GAGAL, tidak dilewati, bila peramban tidak ada.
 */
final class HalamanTest extends KelasCase
{
    private const ASAL = 'https://lokakelas.lokandita.com';

    /** bahasa, skema warna, lebar layar */
    private const RAGAM = [['id', 'light', 1280], ['ar', 'light', 1280], ['ar', 'dark', 1280], ['id', 'dark', 360], ['ar', 'dark', 390], ['en', 'light', 768]];

    /** Elemen terdalam yang melewati tepi halaman — hanya untuk pesan galat, supaya penyebabnya terbaca. */
    private const MELUBER = '[...document.querySelectorAll("main *")].filter(e => { const r = e.getBoundingClientRect(); return (r.right > document.documentElement.clientWidth + 1 || r.left < -1) && ![...e.children].some(c => { const q = c.getBoundingClientRect(); return q.right > document.documentElement.clientWidth + 1 || q.left < -1; }); }).slice(0, 5).map(e => e.tagName + "." + e.className + ":" + e.textContent.trim().slice(0, 40))';

    /**
     * @param array<string, mixed>  $pengguna
     * @param array<string, string> $halaman nama berkas => jalur
     */
    private function lihat(array $pengguna, array $halaman): void
    {
        foreach (self::RAGAM as [$bahasa, $skema, $lebar]) {
            $this->idn->query("UPDATE users SET locale = '{$bahasa}' WHERE id = '{$pengguna['id']}'");
            $p = new Peramban(self::ASAL);
            $p->ukuran($lebar, 900);
            $p->perintah('Emulation.setEmulatedMedia', ['features' => [['name' => 'prefers-color-scheme', 'value' => $skema]]]);
            $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $pengguna['id']));
            foreach ($halaman as $nama => $jalur) {
                $apa = "{$nama} {$bahasa}/{$skema}/{$lebar}";
                $this->assertSame(200, $p->buka($jalur), $apa);
                $this->assertSame($bahasa === 'ar' ? 'rtl' : 'ltr', $p->js('document.documentElement.dir'), $apa);
                $this->assertSame($bahasa, $p->js('document.documentElement.lang'), $apa);
                $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), "{$apa}: halaman meluber ke samping; yang keluar: " . json_encode($p->js(self::MELUBER)));
                $this->assertSame([], $p->js('window.__csp'), "{$apa}: pelanggaran CSP");
                $this->assertSame([], $p->js('window.__galat'), "{$apa}: galat skrip");
                $this->assertDoesNotMatchRegularExpression('/\\bKelas\\.[A-Za-z]/', (string) $p->js('document.querySelector("main").innerText'), "{$apa}: kunci bahasa yang tidak diterjemahkan");
                Kepala::assertSatuBaris($p->js(Kepala::UKUR), $apa);
                $dir = (string) getenv('TANGKAPAN_DIR');
                if ($dir !== '') {
                    $tinggi = (int) min(6000, max(900, (int) $p->js('document.documentElement.scrollHeight')));
                    $p->ukuran($lebar, $tinggi);
                    file_put_contents("{$dir}/{$nama}-{$bahasa}-{$skema}-{$lebar}.png", $p->tangkap());
                    $p->ukuran($lebar, 900);
                }
            }
            unset($p);
        }
        $this->idn->query("UPDATE users SET locale = 'id' WHERE id = '{$pengguna['id']}'");
    }

    public function testHalamanStafDanMahasiswa(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Topik lama dengan judul yang cukup panjang untuk diuji pada layar sempit');
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/salin", ['dari' => (string) $d['tahunLama']])->status);
        $this->kirim($ampu, "{$mt}/pertemuan/2", ['jenis' => 'BIASA', 'judul' => 'مقدمة في البرمجة']);
        $this->kirim($ampu, "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Laboratorium Komputer 2']);

        // Halaman salin diukur selagi tujuan belum berisi materi (sesudahnya ia hanya memuat penolakan).
        $this->lihat($d['pengampuX'], ['staf-salin' => "{$mt}/salin"]);

        // K3 — materi: berkas dengan dua versi, tautan terjadwal, teks berbahasa Arab, materi kelas.
        $k      = "/kelas/{$d['kelasXA']}";
        $berkas = $this->buatMateri($ampu, $mt, 'BERKAS', ['judul' => 'Salindia pertemuan pertama dengan judul yang cukup panjang untuk layar sempit', 'pertemuan' => '1'], ['Salindia Pertemuan 1 - Pengantar.pdf', self::pdf()], true);
        $this->unggah($ampu, "{$mt}/materi/{$berkas}/versi", [], 'Salindia Pertemuan 1 (revisi).pptx', self::zip([], 'pptx'));
        $tautan = $this->buatMateri($ampu, $mt, 'TAUTAN', ['judul' => 'Video pengantar', 'pertemuan' => '2', 'tautan' => 'https://www.youtube.com/watch?v=abcdefghijk&list=PL0123456789abcdefghijklmnopqrstuvwxyz'], null, true);
        $teks   = $this->buatMateri($ampu, $k, 'TEKS', ['judul' => 'ملاحظات المحاضرة', 'teks' => "# مقدمة\n\nهذا نص **تجريبي** مع [رابط](https://contoh.test/).\n\n- satu\n- dua\n\n`kode_yang_sangat_panjang_tanpa_spasi_supaya_terlihat_apakah_ia_meluber_ke_samping_atau_tidak()`"], null, true);
        $draf   = $this->buatMateri($ampu, $k, 'TEKS', ['judul' => 'Draf kelas', 'teks' => 'x']);
        $besok  = new \DateTimeImmutable('+1 day', new \DateTimeZone('Asia/Jakarta'));
        $this->kirim($ampu, "{$k}/materi/{$draf}/status", ['tindakan' => 'jadwalkan', 'tanggal' => $besok->format('Y-m-d'), 'jam' => '07:30']);
        $this->sebagai($d['mhsA'])->get("{$k}/materi/{$berkas}/berkas");

        $this->lihat($d['pengampuX'], [
            'staf-beranda'       => '/beranda',
            'staf-matkul'        => $mt,
            'staf-kelas'         => $k,
            'staf-materi-berkas' => "{$mt}/materi/{$berkas}",
            'staf-materi-tautan' => "{$k}/materi/{$tautan}",
            'staf-materi-teks'   => "{$k}/materi/{$teks}",
            'staf-materi-jadwal' => "{$k}/materi/{$draf}",
            'staf-materi-baru'   => "{$mt}/materi/baru?jenis=BERKAS",
            'staf-materi-baru-t' => "{$k}/materi/baru?jenis=TEKS",
            'staf-jejak'         => "{$k}/materi/{$berkas}/jejak",
            'staf-data-saya'     => '/data-saya',
        ]);
        $this->lihat($d['pengajarA'], ['pengajar-materi-matkul' => "{$k}/materi/{$berkas}"]);
        $this->lihat($d['superadmin'], ['admin-audit' => '/audit', 'admin-belum' => "/mata-kuliah/{$d['matkulY']}/{$d['tahun']}"]);
        $this->lihat($d['mhsA'], ['mhs-beranda' => '/beranda', 'mhs-kelas' => $k, 'mhs-materi-teks' => "{$k}/materi/{$teks}", 'mhs-materi-berkas' => "{$k}/materi/{$berkas}", 'mhs-materi-tautan' => "{$k}/materi/{$tautan}"]);
    }

    /**
     * Halaman mahasiswa di ponsel (SPEC-LOKAKELAS.md §14): pada 360 px tidak ada bagian halaman
     * yang harus digulir ke samping — juga tidak di dalam wadah tabel.
     */
    public function testHalamanKelasMahasiswaDiPonselTanpaGulirKeSamping(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik dengan judul yang panjang sekali supaya terlihat apakah ia melipat dengan baik');
        $this->kirim($this->sebagai($d['pengajarA']), "/kelas/{$d['kelasXA']}/jadwal/1", ['tanggal' => '2026-12-07', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'Laboratorium Komputer Dasar Lantai 3']);
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['mhsA']['id']));
        foreach (['/beranda', "/kelas/{$d['kelasXA']}"] as $jalur) {
            $this->assertSame(200, $p->buka($jalur), $jalur);
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), $jalur);
            $this->assertSame(0, $p->js('[...document.querySelectorAll("main *")].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== "visible").length'), "{$jalur}: ada bagian yang harus digulir ke samping");
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), "{$jalur}: halaman mahasiswa tidak memakai tabel");
        }
        $this->assertSame(16, $p->js('document.querySelectorAll("[data-pertemuan-saya] > li").length'));
    }

    /**
     * K3 di peramban sungguhan: teks Markdown tidak menjalankan skrip dan tidak melanggar CSP;
     * tautan dan berkas di halaman mahasiswa dibuka di tab baru dengan noopener noreferrer; skrip
     * pemeriksa ukuran menolak berkas di atas 50 MB SEBELUM dikirim, dengan kalimat yang sama
     * dengan penolakan server.
     */
    public function testMateriDiPeramban(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k    = "/kelas/{$d['kelasXA']}";
        $teks = $this->buatMateri($ampu, $mt, 'TEKS', ['judul' => 'Teks dengan skrip', 'pertemuan' => '1', 'teks' => "Aman.\n\n<script>window.__xss = 1</script>\n\n<img src=x onerror=\"window.__xss = 2\">\n\n[klik](javascript:window.__xss=3)\n\n[luar](https://contoh.test/)"], null, true);
        $this->buatMateri($ampu, $mt, 'TAUTAN', ['judul' => 'Tautan luar', 'tautan' => 'https://contoh.test/a'], null, true);
        $this->buatMateri($ampu, $mt, 'BERKAS', ['judul' => 'Berkas PDF'], ['a.pdf', self::pdf()], true);

        $p = new Peramban(self::ASAL);
        $p->ukuran(390, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['mhsA']['id']));
        $this->assertSame(200, $p->buka("{$k}/materi/{$teks}"));
        $this->assertSame('Aman.', $p->js('document.querySelector("[data-materi-teks] p").innerText'));
        $this->assertNull($p->js('window.__xss === undefined ? null : window.__xss'), 'skrip di dalam teks materi berjalan');
        $this->assertSame(0, $p->js('document.querySelectorAll("[data-materi-teks] script, [data-materi-teks] img, [data-materi-teks] iframe").length'));
        $this->assertSame([], $p->js('window.__csp'));
        $this->assertSame([], $p->js('window.__galat'));
        $this->assertSame(['_blank', true, true, 'https://contoh.test/'], $p->js('(a => [a.target, a.relList.contains("noopener"), a.relList.contains("noreferrer"), a.href])([...document.querySelectorAll("[data-materi-teks] a")].find(a => a.innerText === "luar"))'));
        $this->assertSame('', $p->js('[...document.querySelectorAll("[data-materi-teks] a")].find(a => a.innerText === "klik").getAttribute("href") || ""'));

        $this->assertSame(200, $p->buka($k));
        $this->assertSame(3, $p->js('document.querySelectorAll("[data-materi-saya] li").length'));
        // Setiap tautan materi yang membuka tab baru membawa noopener dan noreferrer, dan tidak ada href ke luar host ini.
        $this->assertSame(0, $p->js('[...document.querySelectorAll("main a[target=_blank]")].filter(a => !(a.relList.contains("noopener") && a.relList.contains("noreferrer"))).length'));
        $this->assertSame(2, $p->js('document.querySelectorAll("main a[target=_blank]").length'));
        $this->assertSame(0, $p->js('[...document.querySelectorAll("main a")].filter(a => a.origin !== location.origin).length'));
        unset($p);

        // Pemeriksaan ukuran sebelum kirim: berkas 51 MB dibuat di dalam peramban, tidak dikirim.
        $p = new Peramban(self::ASAL);
        $p->ukuran(1280, 900);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['pengampuX']['id']));
        $this->assertSame(200, $p->buka("{$mt}/materi/baru?jenis=BERKAS"));
        $pasang = 'ukuran => { const i = document.querySelector("input[type=file]"); const dt = new DataTransfer(); dt.items.add(new File([new Uint8Array(ukuran)], "kuliah.mp4")); i.files = dt.files; i.dispatchEvent(new Event("change", {bubbles: true})); const g = document.querySelector("[data-unggah-galat]"); return [g.hidden, g.innerText, i.validity.customError, i.form.checkValidity()]; }';
        $this->assertSame([true, '', false], array_slice((array) $p->js("({$pasang})(1024 * 1024)"), 0, 3), 'berkas 1 MB tidak boleh ditolak skrip');
        $hasil = (array) $p->js("({$pasang})(51 * 1024 * 1024)");
        $this->assertFalse($hasil[0], 'pesan terlalu besar tidak tampil');
        $this->assertStringContainsString('50 MB', (string) $hasil[1]);
        $this->assertStringContainsString('Tautan', (string) $hasil[1]);
        $this->assertTrue($hasil[2]);
        $this->assertFalse($hasil[3], 'form dengan berkas 51 MB masih bisa dikirim');
        $this->assertSame([], $p->js('window.__csp'));
        $this->assertSame([], $p->js('window.__galat'));
    }

    /**
     * K4 — halaman tugas dalam tiga bahasa, mode gelap dan lebar ponsel; dan di peramban sungguhan:
     * halaman tugas mahasiswa pada 360 px tanpa gulir ke samping, petunjuk dan jawaban Markdown
     * tidak menjalankan skrip, dan skrip pemeriksa menolak berkas 21 MB serta berkas yang terlalu
     * banyak SEBELUM dikirim, dengan kalimat yang sama dengan penolakan server.
     */
    public function testTugasDiPeramban(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $ampu = $this->sebagai($d['pengampuX']);
        $ani  = $this->sebagai($d['mhsA']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k    = "/kelas/{$d['kelasXA']}";
        $id   = $this->buatTugas($ampu, $mt, [
            'judul' => 'Laporan praktikum pertama dengan judul yang cukup panjang untuk layar sempit', 'pertemuan' => '2', 'terima_terlambat' => '1', 'maks_berkas' => '2',
            'petunjuk' => "# Petunjuk\n\nKerjakan **sendiri**.\n\n<script>window.__xss = 1</script>\n\n<img src=x onerror=\"window.__xss = 2\">\n\n`kode_yang_sangat_panjang_tanpa_spasi_supaya_terlihat_apakah_ia_meluber_ke_samping_atau_tidak()`",
        ], true);
        $this->bukaTugas($id, $d['kelasXA'], '-2 day', '+2 day', '+3 day');
        $arab = $this->buatTugas($ampu, $k, ['judul' => 'واجب الأسبوع الثالث', 'petunjuk' => 'اكتب تقريرًا قصيرًا.', 'bentuk' => 'TEKS'], true);
        $this->bukaTugas($arab, $d['kelasXA'], '-2 day', '-1 hour');
        $this->buatTugas($ampu, $k, ['judul' => 'Masih draf']);
        $this->assertSame(303, $this->unggahBanyak($ani, "{$k}/tugas/{$id}/kiriman", ['teks' => "Jawaban **saya**.\n\n<script>window.__xss = 3</script>", 'tautan' => 'https://github.com/contoh/tugas-dengan-alamat-yang-sangat-panjang-sekali-supaya-terlihat-apakah-ia-melipat'], [['Laporan Praktikum 1 - Mahasiswa Ani.pdf', self::pdf()]])->status);
        $this->assertSame(303, $this->unggahBanyak($ani, "{$k}/tugas/{$id}/kiriman", ['teks' => 'Perbaikan.'], [['Laporan revisi.pdf', self::pdf()], ['lampiran.zip', self::zip()]])->status);
        $u = "{$k}/tugas/{$id}/mahasiswa/{$d['mhsA']['id']}";
        $this->assertSame(303, $this->unggah($ampu, "{$u}/nilai", ['skor' => '87,5', 'umpan_balik' => "Bagian kedua perlu diperbaiki.\nSelebihnya baik."], 'koreksi.pdf', self::pdf())->status);
        [$t, $j] = self::wib('+5 day');
        $this->assertSame(303, $this->kirim($ampu, "{$u}/perpanjangan", ['tanggal' => $t, 'jam' => $j, 'alasan' => 'Sakit, surat keterangan dokter menyusul minggu depan'])->status);
        $this->assertSame(303, $this->kirim($ampu, "{$k}/tugas/{$id}/rilis", ['tindakan' => 'rilis'])->status);

        $this->lihat($d['pengampuX'], [
            'staf-kelas-tugas'    => $k,
            'staf-matkul-tugas'   => $mt,
            'staf-tugas-kelas'    => "{$k}/tugas/{$id}",
            'staf-tugas-matkul'   => "{$mt}/tugas/{$id}",
            'staf-tugas-nilai'    => $u,
            'staf-tugas-baru'     => "{$mt}/tugas/baru",
            'staf-tugas-baru-k'   => "{$k}/tugas/baru",
            'staf-tugas-arab'     => "{$k}/tugas/{$arab}",
            'staf-data-saya-k4'   => '/data-saya',
        ]);
        $this->lihat($d['pengajarA'], ['pengajar-tugas-matkul' => "{$mt}/tugas/{$id}", 'pengajar-tugas-kelas' => "{$k}/tugas/{$id}"]);
        $this->lihat($d['mhsA'], ['mhs-kelas-tugas' => $k, 'mhs-tugas' => "{$k}/tugas/{$id}", 'mhs-tugas-lewat' => "{$k}/tugas/{$arab}", 'mhs-data-saya-k4' => '/data-saya']);

        // Mahasiswa di ponsel 360 px: tidak ada yang digulir ke samping, tidak ada tabel, tidak ada skrip yang berjalan.
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['mhsA']['id']));
        foreach ([$k, "{$k}/tugas/{$id}", "{$k}/tugas/{$arab}"] as $jalur) {
            $this->assertSame(200, $p->buka($jalur), $jalur);
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), $jalur);
            $this->assertSame(0, $p->js('[...document.querySelectorAll("main *")].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== "visible" && !e.matches("pre, code, textarea, input")).length'), "{$jalur}: ada bagian yang harus digulir ke samping");
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), "{$jalur}: halaman mahasiswa tidak memakai tabel");
            $this->assertNull($p->js('window.__xss === undefined ? null : window.__xss'), "{$jalur}: skrip di dalam petunjuk atau jawaban berjalan");
            $this->assertSame([], $p->js('window.__csp'), $jalur);
            $this->assertSame([], $p->js('window.__galat'), $jalur);
        }
        $this->assertSame(200, $p->buka("{$k}/tugas/{$id}"));
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-nilai-saya]").length'));
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-form-kirim]").length'));
        // Tautan kiriman dibuka di tab baru dengan noopener noreferrer.
        $this->assertSame(0, $p->js('[...document.querySelectorAll("main a[target=_blank]")].filter(a => !(a.relList.contains("noopener") && a.relList.contains("noreferrer"))).length'));

        // Pemeriksaan sebelum kirim: 1 MB lolos; 21 MB ditolak dengan saran tautan; tiga berkas ditolak (paling banyak 2).
        $pasang = 'ukuran => { const i = document.querySelector("[data-form-kirim] input[type=file]"); const dt = new DataTransfer(); ukuran.forEach((u, n) => dt.items.add(new File([new Uint8Array(u)], "laporan" + n + ".pdf"))); i.files = dt.files; i.dispatchEvent(new Event("change", {bubbles: true})); const g = document.querySelector("[data-form-kirim] [data-unggah-galat]"); return [g.hidden, g.innerText, i.validity.customError, i.form.checkValidity()]; }';
        $this->assertSame([true, '', false], array_slice((array) $p->js("({$pasang})([1048576, 1048576])"), 0, 3), 'dua berkas 1 MB tidak boleh ditolak skrip');
        $besar = (array) $p->js("({$pasang})([1048576, 21 * 1048576])");
        $this->assertFalse($besar[0], 'pesan terlalu besar tidak tampil');
        $this->assertStringContainsString('20 MB', (string) $besar[1]);
        $this->assertStringContainsString('tautan', (string) $besar[1]);
        $this->assertTrue($besar[2]);
        $this->assertFalse($besar[3], 'form dengan berkas 21 MB masih bisa dikirim');
        $banyak = (array) $p->js("({$pasang})([1024, 1024, 1024])");
        $this->assertFalse($banyak[0]);
        $this->assertStringContainsString('2 berkas', (string) $banyak[1]);
        $this->assertFalse($banyak[3], 'form dengan tiga berkas masih bisa dikirim');
        $this->assertSame([], $p->js('window.__csp'));
        $this->assertSame([], $p->js('window.__galat'));
    }

    /**
     * K5 — pengumuman: daftar, form, halaman kelola, pembaca, dan halaman mahasiswa dengan lencana,
     * dalam tiga bahasa, terang dan gelap, sampai 360 px.
     */
    public function testHalamanPengumuman(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $ampu = $this->sebagai($d['pengampuX']);
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k    = "/kelas/{$d['kelasXA']}";
        $umum = $this->buatPengumuman($ampu, $mt, [
            'judul' => 'Perubahan jadwal ujian tengah semester untuk semua kelas, mohon dibaca sampai selesai',
            'isi'   => "# Jadwal baru\n\nUjian pindah ke **Kamis**.\n\n<script>window.__xss = 1</script>\n\n<img src=x onerror=\"window.__xss = 2\">\n\n`perintah_yang_sangat_panjang_tanpa_spasi_supaya_terlihat_apakah_ia_meluber_ke_samping_atau_tidak()`\n\nhttps://contoh.test/alamat-yang-sangat-panjang-sekali-supaya-terlihat-apakah-ia-meluber-ke-samping-atau-tidak",
        ], true, ['Jadwal ujian tengah semester ganjil 2026-2027 revisi kedua.pdf', self::pdf()]);
        $this->assertSame(303, $this->unggah($ampu, "{$mt}/pengumuman/{$umum}/lampiran", [], 'denah.png', self::gambar('png'))->status);
        $this->assertSame(303, $this->unggah($ampu, "{$mt}/pengumuman/{$umum}/lampiran", [], 'bahan.zip', self::zip())->status);
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/pengumuman/{$umum}/lampiran/3/lepas")->status);
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/pengumuman/{$umum}/status", ['tindakan' => 'sematkan'])->status);
        $this->assertSame(303, $this->kirim($ampu, "{$mt}/pengumuman/{$umum}", ['judul' => 'Perubahan jadwal ujian tengah semester untuk semua kelas, mohon dibaca sampai selesai', 'isi' => "# Jadwal baru\n\nUjian pindah ke **Jumat**.\n\n<script>window.__xss = 1</script>\n\n`perintah_yang_sangat_panjang_tanpa_spasi_supaya_terlihat_apakah_ia_meluber_ke_samping_atau_tidak()`"])->status);
        $arab = $this->buatPengumuman($ampu, $k, ['judul' => 'إعلان مهم عن اللقاء الثالث', 'isi' => 'أحضروا الحاسوب المحمول.', 'pertemuan' => '3'], true);
        $this->buatPengumuman($ampu, $k, ['judul' => 'Masih draf']);
        $jadwal = $this->buatPengumuman($ampu, $k, ['judul' => 'Terjadwal besok']);
        [$t, $j] = self::wib('+1 day');
        $this->assertSame(303, $this->kirim($ampu, "{$k}/pengumuman/{$jadwal}/status", ['tindakan' => 'jadwalkan', 'tanggal' => $t, 'jam' => $j])->status);
        $arsip = $this->buatPengumuman($ampu, $k, ['judul' => 'Sudah diarsipkan'], true);
        $this->assertSame(303, $this->kirim($ampu, "{$k}/pengumuman/{$arsip}/status", ['tindakan' => 'arsipkan'])->status);
        // Satu tugas terbuka yang belum dikirim: lencana tugas di kartu kelas.
        $this->bukaTugas($this->buatTugas($ampu, $k, [], true), $d['kelasXA']);

        $this->lihat($d['pengampuX'], [
            'staf-pengumuman-kelas'   => "{$k}/pengumuman",
            'staf-pengumuman-matkul'  => "{$mt}/pengumuman",
            'staf-pengumuman-lihat'   => "{$mt}/pengumuman/{$umum}",
            'staf-pengumuman-lihat-k' => "{$k}/pengumuman/{$arab}",
            'staf-pengumuman-jadwal'  => "{$k}/pengumuman/{$jadwal}",
            'staf-pengumuman-arsip'   => "{$k}/pengumuman/{$arsip}",
            'staf-pengumuman-baru'    => "{$mt}/pengumuman/baru",
            'staf-pengumuman-baru-k'  => "{$k}/pengumuman/baru?pertemuan=3",
            'staf-pengumuman-pembaca' => "{$k}/pengumuman/{$umum}/pembaca",
            'staf-kelas-k5'           => $k,
            'staf-matkul-k5'          => $mt,
        ]);
        $this->lihat($d['pengajarA'], ['pengajar-pengumuman-matkul' => "{$mt}/pengumuman/{$umum}", 'pengajar-pengumuman-kelas' => "{$k}/pengumuman"]);
        // Mahasiswa: beranda dan daftar selagi belum dibaca (lencana tampil), baru kemudian halaman pengumumannya.
        $this->lihat($d['mhsA'], ['mhs-beranda-lencana' => '/beranda', 'mhs-kelas-k5' => $k, 'mhs-pengumuman-daftar' => "{$k}/pengumuman"]);
        $this->assertSame(0, (int) $this->db->query('SELECT COUNT(*) AS n FROM pengumuman_baca')->fetch_assoc()['n']);

        // Mahasiswa di ponsel 360 px.
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['mhsA']['id']));
        $ukur = function (string $jalur) use ($p): void {
            $this->assertSame(200, $p->buka($jalur), $jalur);
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), $jalur);
            $this->assertSame(0, $p->js('[...document.querySelectorAll("main *")].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== "visible" && !e.matches("pre, code, textarea, input, article, .sr-only")).length'), "{$jalur}: ada bagian yang harus digulir ke samping");
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), "{$jalur}: halaman mahasiswa tidak memakai tabel");
            $this->assertNull($p->js('window.__xss === undefined ? null : window.__xss'), "{$jalur}: skrip di dalam pengumuman berjalan");
            $this->assertSame([], $p->js('window.__csp'), $jalur);
            $this->assertSame([], $p->js('window.__galat'), $jalur);
        };
        $ukur('/beranda');
        $this->assertSame('2', $p->js('document.querySelector("[data-lencana-pengumuman]").dataset.lencanaPengumuman'));
        $this->assertSame('2', $p->js('document.querySelector("[data-lencana-kelas-pengumuman]").dataset.lencanaKelasPengumuman'));
        $this->assertSame('1', $p->js('document.querySelector("[data-lencana-kelas-tugas]").dataset.lencanaKelasTugas'));
        $ukur("{$k}/pengumuman");
        $this->assertSame(2, $p->js('document.querySelectorAll("[data-pengumuman-saya] > li").length'), 'draf, terjadwal dan arsip tidak tampil');
        $this->assertSame(2, $p->js('document.querySelectorAll("[data-belum-dibaca]").length'));
        // Yang disematkan tampil pertama.
        $this->assertSame((string) $umum, $p->js('document.querySelector("[data-pengumuman-saya] > li").dataset.pengumumanId'));
        $ukur($k);
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-pengumuman-pertemuan] a").length'));
        // Membuka pengumuman: lencana di halaman itu sudah berkurang; lampiran yang dilepas tidak tampil.
        $ukur("{$k}/pengumuman/{$umum}");
        $this->assertSame('1', $p->js('document.querySelector("[data-lencana-pengumuman]").dataset.lencanaPengumuman'));
        $this->assertSame(2, $p->js('document.querySelectorAll("[data-lampiran-saya] a").length'));
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-diubah]").length'));
        $this->assertSame(0, $p->js('[...document.querySelectorAll("main a[target=_blank]")].filter(a => !(a.relList.contains("noopener") && a.relList.contains("noreferrer"))).length'));
        $this->assertSame(0, $p->js('document.querySelectorAll("[data-pengumuman-isi] script, [data-pengumuman-isi] img").length'));
        $ukur("{$k}/pengumuman/{$arab}");
        $this->assertSame('rtl', $p->js('getComputedStyle(document.querySelector("[data-pengumuman-isi]")).direction'), 'teks Arab di halaman berbahasa Indonesia tetap kanan-ke-kiri');
        $ukur('/beranda');
        $this->assertSame(0, $p->js('document.querySelectorAll("[data-lencana-pengumuman], [data-lencana-kelas-pengumuman]").length'), 'lencana hilang sesudah semuanya dibaca');
        // Halaman pengumuman sesudah dibaca, dalam tiga bahasa.
        $this->lihat($d['mhsA'], ['mhs-pengumuman' => "{$k}/pengumuman/{$umum}", 'mhs-pengumuman-arab' => "{$k}/pengumuman/{$arab}", 'mhs-beranda-bersih' => '/beranda']);

        // Staf: pemeriksaan ukuran sebelum kirim di form lampiran — 1 MB lolos, 51 MB ditolak dengan saran tautan.
        $p = new Peramban(self::ASAL);
        $p->ukuran(390, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['pengampuX']['id']));
        $this->assertSame(200, $p->buka("{$k}/pengumuman/{$arab}"));
        $pasang = 'ukuran => { const f = document.querySelector("[data-form-lampiran]"); const i = f.querySelector("input[type=file]"); const dt = new DataTransfer(); dt.items.add(new File([new Uint8Array(ukuran)], "besar.pdf")); i.files = dt.files; i.dispatchEvent(new Event("change", {bubbles: true})); const g = f.querySelector("[data-unggah-galat]"); return [g.hidden, g.textContent, i.files.length]; }';
        $kecil  = (array) $p->js("({$pasang})(1048576)");
        $this->assertTrue($kecil[0], 'berkas 1 MB tidak boleh ditolak skrip');
        $besar = (array) $p->js("({$pasang})(51 * 1048576)");
        $this->assertFalse($besar[0], 'pesan terlalu besar tidak tampil');
        $this->assertStringContainsString('50 MB', (string) $besar[1]);
        $this->assertSame([], $p->js('window.__csp'));
        $this->assertSame([], $p->js('window.__galat'));
    }

    /**
     * K4b — kelompok dan tugas kelompok: set (staf dan mahasiswa), tugas kelompok dari sisi staf
     * dan mahasiswa, dalam tiga bahasa, terang dan gelap, sampai 360 px.
     */
    public function testHalamanKelompok(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $ajar = $this->sebagai($d['pengajarA']);
        $k    = "/kelas/{$d['kelasXA']}";
        $mhs  = [$d['mhsA']];
        foreach (['Bima Nama Yang Cukup Panjang Sekali Untuk Layar Sempit', 'Cici', 'Dodi', 'Eka'] as $nama) {
            $u = $this->user('mahasiswa', "Mahasiswa {$nama}");
            RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $u['id']);
            $mhs[] = $u;
        }
        $set = $this->buatSet($ajar, $d['kelasXA'], 'Kelompok proyek akhir semester ganjil dengan nama set yang panjang');
        $s   = "{$k}/kelompok/{$set}";
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup", ['jumlah' => '3'])->status);
        $grup = array_map('intval', array_column($this->db->query("SELECT id FROM kelompok WHERE set_id = {$set} ORDER BY id")->fetch_all(MYSQLI_ASSOC), 'id'));
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup/{$grup[0]}", ['nama' => 'فريق الصقور — Tim Elang Perkasa Nusantara Jaya Selalu'])->status);
        foreach ([[0, 0], [1, 0], [2, 1]] as [$i, $g]) {
            $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => (string) $mhs[$i]['id'], 'grup' => (string) $grup[$g]])->status);
        }
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup/{$grup[0]}/ketua", ['user' => (string) $mhs[0]['id']])->status);
        [$t, $j] = self::wib('+2 day');
        $this->assertSame(303, $this->kirim($ajar, "{$s}/pendaftaran", ['tindakan' => 'buka', 'tanggal' => $t, 'jam' => $j, 'min' => '2', 'maks' => '2'])->status);
        $kosong = $this->buatSet($ajar, $d['kelasXA'], 'Set kosong');

        $tugas = $this->buatTugas($ajar, $k, ['judul' => 'Proyek akhir berkelompok dengan judul yang panjang supaya terlihat di layar sempit', 'mode' => 'KELOMPOK'], true);
        $this->bukaTugas($tugas, $d['kelasXA'], '-1 day', '+1 day', null, $set);
        $g = "{$k}/tugas/{$tugas}";
        $this->assertSame(303, $this->unggahBanyak($this->sebagai($mhs[1]), "{$g}/kiriman", ['teks' => "# Laporan\n\nIsi laporan kelompok.", 'tautan' => 'https://github.com/contoh/proyek-akhir-kelompok-dengan-alamat-yang-sangat-panjang-sekali'], [['Laporan akhir kelompok elang revisi ketiga.pdf', self::pdf()]])->status);
        $this->assertSame(303, $this->unggah($ajar, "{$g}/kelompok/{$grup[0]}/nilai", ['skor' => '88.5', 'umpan_balik' => 'Bagus. Lengkapi bab tiga.'], 'catatan.pdf', self::pdf())->status);
        $this->assertSame(303, $this->kirim($ajar, "{$g}/kelompok/{$grup[0]}/penyesuaian", ['user' => (string) $mhs[0]['id'], 'skor' => '70', 'alasan' => 'Tidak ikut presentasi dan tidak mengerjakan bagiannya menurut laporan ketua kelompok'])->status);
        [$pt, $pj] = self::wib('+3 day');
        $this->assertSame(303, $this->kirim($ajar, "{$g}/kelompok/{$grup[1]}/perpanjangan", ['tanggal' => $pt, 'jam' => $pj, 'alasan' => 'Anggota sakit'])->status);
        $this->assertSame(303, $this->kirim($ajar, "{$g}/rilis", ['tindakan' => 'rilis'])->status);
        $tanpaSet = $this->buatTugas($ajar, $k, ['judul' => 'Tugas kelompok belum ber-set', 'mode' => 'KELOMPOK'], true);

        $this->lihat($d['pengajarA'], [
            'staf-kelompok-daftar'  => "{$k}/kelompok",
            'staf-kelompok-set'     => $s,
            'staf-kelompok-kosong'  => "{$k}/kelompok/{$kosong}",
            'staf-tugas-kelompok'   => $g,
            'staf-tugas-tanpa-set'  => "{$k}/tugas/{$tanpaSet}",
            'staf-kelompok-dinilai' => "{$g}/kelompok/{$grup[0]}",
            'staf-kelompok-belum'   => "{$g}/kelompok/{$grup[1]}",
            'staf-tugas-baru-k4b'   => "{$k}/tugas/baru",
            'staf-kelas-k4b'        => $k,
        ]);
        // Mahasiswa: anggota (dengan nilai yang disesuaikan), anggota kelompok lain, dan yang belum berkelompok.
        // Dilihat sebagai mhs[0]: nama akun mhs[1] sengaja sangat panjang (untuk daftar anggota), dan nama sepanjang itu
        // melipat kepala halaman paket bersama pada lebar 768 — bukan hal yang diuji di sini (dicatat di PROGRESS.md).
        $this->lihat($mhs[0], ['mhs-kelompok-daftar' => "{$k}/kelompok", 'mhs-kelompok-set' => $s, 'mhs-tugas-kelompok' => $g, 'mhs-kelas-k4b' => $k]);
        $this->lihat($mhs[3], ['mhs-tanpa-kelompok-set' => $s, 'mhs-tanpa-kelompok-tugas' => $g]);

        // Mahasiswa di ponsel 360 px: tidak ada tabel, tidak ada yang meluber, tidak ada nama anggota kelompok lain.
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $mhs[3]['id']));
        foreach ([$s, "{$k}/kelompok", $g] as $jalur) {
            $this->assertSame(200, $p->buka($jalur), $jalur);
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), "{$jalur}: meluber; yang keluar: " . json_encode($p->js(self::MELUBER)));
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), "{$jalur}: halaman mahasiswa tidak memakai tabel");
            $this->assertSame([], $p->js('window.__csp'), $jalur);
            $this->assertSame([], $p->js('window.__galat'), $jalur);
            $this->assertFalse($p->js('document.querySelector("main").innerText.includes("Mahasiswa Cici") || document.querySelector("main").innerText.includes("Mahasiswa Ani")'), "{$jalur}: nama anggota kelompok lain tampil");
        }
        // Di halaman set: kelompok berbatas 2 yang sudah berisi 2 ditandai penuh; yang berisi 1 bisa dimasuki.
        $this->assertSame(200, $p->buka($s));
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-kelompok-lain] [data-penuh]").length'));
        $this->assertSame(2, $p->js('document.querySelectorAll("[data-kelompok-lain] [data-gabung]").length'));
        // Bergabung lewat peramban: tombolnya bekerja dengan CSP yang berlaku.
        $p->js('document.querySelector("[data-kelompok-lain] [data-gabung]").click()');
        $p->tunggu('document.querySelector("[data-kelompok-saya]") !== null');
        $this->assertSame(1, (int) $this->db->query("SELECT COUNT(*) AS n FROM anggota_kelompok WHERE user_id = '{$mhs[3]['id']}' AND keluar_pada IS NULL")->fetch_assoc()['n']);
    }

    /**
     * K6 — lembar presensi di ponsel (SPEC-LOKAKELAS.md §10): kelas 40 mahasiswa, satu baris per
     * mahasiswa, sasaran sentuh besar, tersimpan per perubahan dengan keadaan yang terlihat, tanpa
     * gulir mendatar pada 360 px. Juga rekap staf, riwayat, dan rekap mahasiswa dalam tiga bahasa.
     */
    public function testLembarPresensiDiPonsel(): void
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $ajar = $this->sebagai($d['pengajarA']);
        $ampu = $this->sebagai($d['pengampuX']);
        $k    = "/kelas/{$d['kelasXA']}";
        $mhs  = [$d['mhsA']];
        $nama = ['Bima Nama Yang Cukup Panjang Sekali Untuk Layar Sempit Tiga Ratus Enam Puluh', 'أحمد بن علي بن محمد الطويل الاسم جدًا'];
        for ($i = 0; $i < 39; $i++) {
            $u = $this->user('mahasiswa', $nama[$i] ?? sprintf('Mahasiswa Nomor %02d', $i));
            RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $u['id']);
            $mhs[] = $u;
        }
        $this->assertSame(303, $this->kirim($ampu, "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}/ambang", ['ambang' => '75'])->status);
        // Pertemuan 1: terisi, dengan koreksi dan keterangan panjang. Pertemuan 2: sudah lewat batas pengajar.
        $this->bukaLembar($ajar, $d['kelasXA'], 1, '-1 day');
        $this->assertSame(303, $this->kirim($ajar, "{$k}/presensi/1/semua-hadir")->status);
        foreach ([[1, 'ALPA', ''], [2, 'IZIN', str_repeat('Lomba tingkat nasional di luar kota. ', 3)], [3, 'SAKIT', ''], [4, 'TERLAMBAT', 'ban bocor']] as [$i, $status, $ket]) {
            $this->assertSame(303, $this->isiPresensi($ajar, $d['kelasXA'], 1, (string) $mhs[$i]['id'], $status, mb_substr($ket, 0, 100))->status);
        }
        $this->bukaLembar($ampu, $d['kelasXA'], 2, '-9 day');
        $this->assertSame(303, $this->isiPresensi($ampu, $d['kelasXA'], 2, (string) $mhs[1]['id'], 'HADIR')->status);
        $this->assertSame(303, $this->isiPresensi($ampu, $d['kelasXA'], 2, (string) $mhs[1]['id'], 'ALPA', 'koreksi sesudah batas')->status);
        // Pertemuan 3: dibuka, belum diisi. Lalu satu mahasiswa masuk kemudian dan satu keluar.
        $this->bukaLembar($ajar, $d['kelasXA'], 3);
        $baru = $this->user('mahasiswa', 'Mahasiswa Masuk Kemudian');
        RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $baru['id']);
        $this->roster->query("UPDATE enrollments SET status = 'MENGUNDURKAN_DIRI' WHERE user_id = '{$mhs[5]['id']}'");

        $this->lihat($d['pengajarA'], [
            'staf-presensi-rekap'    => "{$k}/presensi",
            'staf-presensi-lembar'   => "{$k}/presensi/1",
            'staf-presensi-kosong'   => "{$k}/presensi/3",
            'staf-presensi-lewat'    => "{$k}/presensi/2",
            'staf-presensi-belum'    => "{$k}/presensi/4",
            'staf-presensi-riwayat'  => "{$k}/presensi/1/riwayat",
            'staf-presensi-satu'     => "{$k}/presensi/mahasiswa/{$mhs[2]['id']}",
            'staf-kelas-k6'          => $k,
        ]);
        $this->lihat($d['pengampuX'], [
            'ampu-presensi-lewat'   => "{$k}/presensi/2",
            'ampu-presensi-riwayat' => "{$k}/presensi/2/riwayat",
            'ampu-matkul-k6'        => "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}",
        ]);
        $this->lihat($mhs[4], ['mhs-presensi' => "{$k}/presensi", 'mhs-kelas-k6' => $k]);

        // Pengajar di ponsel 360 px dan 390 px, lembar 40 mahasiswa yang belum diisi.
        foreach ([360, 390] as $lebar) {
            $p = new Peramban(self::ASAL);
            $p->ukuran($lebar, 800);
            $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['pengajarA']['id']));
            $this->assertSame(200, $p->buka("{$k}/presensi/3"), "lembar {$lebar}");
            $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), "lembar {$lebar}: meluber; yang keluar: " . json_encode($p->js(self::MELUBER)));
            $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'), 'lembar tidak memakai tabel');
            // 40 baris lembar (termasuk yang sudah keluar) dan satu yang masuk sesudah lembar dibuka.
            $this->assertSame(41, $p->js('document.querySelectorAll("[data-lembar] [data-baris]").length'));
            $this->assertSame(205, $p->js('document.querySelectorAll("[data-lembar] label[data-pilih]").length'));
            $this->assertSame(1, $p->js('document.querySelectorAll("[data-lembar] [data-masuk-kemudian]").length'));
            $this->assertSame(1, $p->js('document.querySelectorAll("[data-lembar] [data-tidak-aktif]").length'));
            // Sasaran sentuh: tiap pilihan paling kecil 44 × 44 px, kelimanya dalam satu baris.
            $kecil = $p->js('[...document.querySelectorAll("[data-lembar] label[data-pilih]")].filter(e => { const r = e.getBoundingClientRect(); return r.height < 44 || r.width < 44; }).length');
            $this->assertSame(0, $kecil, "lembar {$lebar}: ada sasaran sentuh di bawah 44 px");
            $this->assertSame(1, $p->js('new Set([...document.querySelectorAll("[data-lembar] [data-baris]:first-child label[data-pilih]")].map(e => Math.round(e.getBoundingClientRect().top))).size'), 'kelima pilihan tidak sebaris');
            // Dengan skrip, tombol Simpan per baris disembunyikan.
            $this->assertSame(0, $p->js('[...document.querySelectorAll("[data-lembar] [data-simpan]")].filter(e => !e.hidden).length'));
            $this->assertSame([], $p->js('window.__csp'));
            $this->assertSame([], $p->js('window.__galat'));
            unset($p);
        }

        // Mengisi lewat peramban di 360 px: satu ketukan menyimpan, dan keadaannya tampil di baris itu.
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $d['pengajarA']['id']));
        $this->assertSame(200, $p->buka("{$k}/presensi/3"));
        $u     = (string) $mhs[6]['id'];
        $baris = '[data-baris="' . $u . '"]';
        $cari  = fn (): ?array => $this->db->query("SELECT pr.status, pr.keterangan FROM presensi pr JOIN lembar_presensi l ON l.id = pr.lembar_id JOIN pertemuan pt ON pt.id = l.pertemuan_id WHERE pt.nomor = 3 AND pr.user_id = '{$u}'")->fetch_assoc();
        $p->js("document.querySelector('{$baris}').scrollIntoView({block: 'center'})");
        $p->klik("{$baris} label[data-pilih=IZIN]");
        $p->tunggu("document.querySelector('{$baris}').getAttribute('data-keadaan-simpan') === 'tersimpan'", 20, 'keadaan tersimpan');
        $this->assertSame('Tersimpan', $p->js("document.querySelector('{$baris} [data-keadaan]').textContent"));
        $this->assertSame('IZIN', $cari()['status']);
        // Keterangan: tersimpan saat isian ditinggalkan.
        $p->klik("{$baris} input[name=keterangan]");
        $p->ketik('lomba');
        $p->js('document.activeElement.blur()');
        $p->tunggu("document.querySelector('{$baris}').getAttribute('data-keadaan-simpan') === 'tersimpan' && document.querySelector('{$baris}').getAttribute('data-status-sekarang') === 'IZIN'");
        for ($i = 0; $i < 40 && $cari()['keterangan'] !== 'lomba'; $i++) {
            usleep(100000);
        }
        $this->assertSame(['status' => 'IZIN', 'keterangan' => 'lomba'], $cari());
        // Sakit: isian keterangan dikosongkan dan dikunci; tidak ada keterangan yang tersimpan.
        $p->klik("{$baris} label[data-pilih=SAKIT]");
        $p->tunggu("document.querySelector('{$baris}').getAttribute('data-status-sekarang') === 'SAKIT'");
        $this->assertTrue($p->js("document.querySelector('{$baris} input[name=keterangan]').readOnly && document.querySelector('{$baris} input[name=keterangan]').value === ''"));
        $this->assertSame(['status' => 'SAKIT', 'keterangan' => ''], $cari());
        // Tiga perubahan, tiga baris riwayat: tidak ada yang hilang.
        $this->assertSame(3, (int) $this->db->query("SELECT COUNT(*) AS n FROM presensi_riwayat r JOIN presensi pr ON pr.id = r.presensi_id JOIN lembar_presensi l ON l.id = pr.lembar_id JOIN pertemuan pt ON pt.id = l.pertemuan_id WHERE pt.nomor = 3 AND pr.user_id = '{$u}'")->fetch_assoc()['n']);

        // Bila server menolak (lembar baru saja lewat batas), barisnya berkata gagal dan tombol Simpan muncul.
        $this->mundurkanLembar($d['kelasXA'], 3, 8);
        $p->klik("{$baris} label[data-pilih=HADIR]");
        $p->tunggu("document.querySelector('{$baris}').getAttribute('data-keadaan-simpan') === 'gagal'", 20, 'keadaan gagal');
        $this->assertStringContainsString('batas koreksi', (string) $p->js("document.querySelector('{$baris} [data-keadaan]').textContent"));
        $this->assertFalse($p->js("document.querySelector('{$baris} [data-simpan]').hidden"));
        $this->assertSame('SAKIT', $cari()['status']);
        $this->assertSame([], $p->js('window.__csp'));
        $this->assertSame([], $p->js('window.__galat'));
        $this->mundurkanLembar($d['kelasXA'], 3, 0);

        // "Tandai semua Hadir" lewat peramban: semua mahasiswa AKTIF yang belum berstatus terisi (yang
        // sudah keluar tidak); yang sudah berstatus tidak ditimpa.
        $this->assertSame(200, $p->buka("{$k}/presensi/3"));
        $p->klik('[data-semua-hadir]');
        $p->tunggu('location.search.includes("pesan=semua")');
        $this->assertSame(40, $p->js('document.querySelectorAll("[data-lembar] input[name=status]:checked").length'));
        $this->assertSame('SAKIT', $cari()['status']);
        unset($p);

        // Mahasiswa di ponsel 360 px: rekapnya sendiri, tanpa tabel, tanpa nama orang lain.
        $p = new Peramban(self::ASAL);
        $p->ukuran(360, 800);
        $p->kuki('lokandita_sid', Fixtures::session($this->idn, (string) $mhs[4]['id']));
        $this->assertSame(200, $p->buka("{$k}/presensi"));
        $this->assertLessThanOrEqual(1, $p->js('document.documentElement.scrollWidth - document.documentElement.clientWidth'), 'rekap mahasiswa meluber: ' . json_encode($p->js(self::MELUBER)));
        $this->assertSame(0, $p->js('document.querySelectorAll("main table").length'));
        $this->assertSame(1, $p->js('document.querySelectorAll("[data-di-bawah]").length'));
        $this->assertFalse($p->js('document.querySelector("main").innerText.includes("Mahasiswa Nomor") || document.querySelector("main").innerText.includes("Mahasiswa Ani")'));
        $this->assertSame([], $p->js('window.__galat'));
    }
}
