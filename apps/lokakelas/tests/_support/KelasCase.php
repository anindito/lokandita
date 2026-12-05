<?php

declare(strict_types=1);

namespace Tests\Support;

use Lokandita\Auth\Testing\Fixtures;
use Lokandita\Auth\Testing\Http;
use Lokandita\Auth\Testing\RosterFixtures;
use Lokandita\Auth\Testing\TestSchema;
use PHPUnit\Framework\TestCase;

/**
 * Dasar tes LokaKelas: HTTP sungguhan ke kontainer lokakelas-tes, yang membaca sesi dari
 * identity_test, berbicara dengan auth-tes, dan membaca roster lewat lima view di roster_test
 * sebagai roster_reader. Tidak ada mock (KONTRAK.md §12).
 *
 * Baris roster disiapkan tes lewat TES_ROSTER_TULIS_DSN (auth_app pada roster_test: hanya
 * auth_app yang menulis roster); aplikasi yang diuji tidak memegang DSN itu.
 */
abstract class KelasCase extends TestCase
{
    protected \mysqli $roster; // roster_test, sebagai auth_app — hanya untuk menyiapkan baris uji

    protected \mysqli $idn;    // identity_test

    protected \mysqli $db;     // lokakelas_test — skema aplikasi yang diuji

    /** Tabel LokaKelas, anak lebih dulu (urutan penghapusan mengikuti kunci asing). */
    protected const TABEL = ['presensi_riwayat', 'presensi', 'lembar_presensi', 'pengumuman_baca', 'pengumuman_lampiran', 'pengumuman', 'nilai_kelompok', 'tugas_anggota', 'nilai', 'kiriman_berkas', 'kiriman', 'perpanjangan', 'tugas_kelas', 'anggota_kelompok', 'kelompok', 'set_kelompok', 'tugas', 'akses_materi', 'materi_versi', 'materi', 'dokumen', 'jadwal_pertemuan', 'pertemuan', 'matkul_tahun', 'log_audit'];

    protected function setUp(): void
    {
        // Hanya skema *_test (dijaga TestSchema::connect).
        $this->roster = TestSchema::connect((string) getenv('TES_ROSTER_TULIS_DSN'));
        $this->idn    = TestSchema::connect((string) getenv('TES_IDENTITY_DSN'));
        $this->db     = TestSchema::connect((string) getenv('DB_DSN'));
        RosterFixtures::kosongkan($this->roster);
        foreach (self::TABEL as $t) {
            $this->db->query("DELETE FROM {$t}");
        }
    }

    /**
     * Sidik seluruh isi tabel LokaKelas: dipakai untuk membuktikan bahwa permintaan yang ditolak
     * tidak mengubah apa pun — termasuk tidak menulis baris audit.
     */
    protected function sidik(): string
    {
        $sidik = [];
        foreach (self::TABEL as $t) {
            $sidik[] = $t . '=' . $this->db->query("CHECKSUM TABLE {$t}")->fetch_assoc()['Checksum']
                . '/' . $this->db->query("SELECT COUNT(*) AS n FROM {$t}")->fetch_assoc()['n'];
        }

        return implode(' ', $sidik);
    }

    /**
     * Sidik keenam tabel roster: LokaKelas tidak pernah menulis roster.
     */
    protected function sidikRoster(): string
    {
        $sidik = [];
        foreach (RosterFixtures::TABEL as $t) {
            $sidik[] = $t . '=' . $this->roster->query("CHECKSUM TABLE {$t}")->fetch_assoc()['Checksum'];
        }

        return implode(' ', $sidik);
    }

    /**
     * Pengguna dengan akses ke LokaKelas, kecuali 'apps' diganti lewat $over.
     *
     * @param array<string, mixed> $over
     *
     * @return array<string, mixed>
     */
    protected function user(string $peran, string $nama, array $over = []): array
    {
        return Fixtures::user($this->idn, $over + [
            'global_role' => $peran, 'nama' => $nama, 'mfa_enabled' => $peran === 'superadmin' ? 1 : 0,
            'apps' => ['portal', 'lokakelas'],
        ]);
    }

    /**
     * Klien yang sudah masuk sebagai $user (sesi dibuat langsung di identity_test).
     *
     * @param array<string, mixed> $user
     */
    protected function sebagai(array $user): Http
    {
        $http = new Http((string) getenv('APP_TES_URL'));
        $http->cookies['lokandita_sid'] = Fixtures::session($this->idn, (string) $user['id']);

        return $http;
    }

    protected function tamu(): Http
    {
        return new Http((string) getenv('APP_TES_URL'));
    }

    protected function csrf(Http $http): string
    {
        return preg_match('/data-csrf="([^"]+)"/', $http->get('/beranda')->body, $m) === 1 ? $m[1] : '';
    }

    /**
     * POST form biasa dengan token CSRF pengguna itu.
     *
     * @param array<string, mixed> $isian
     */
    protected function kirim(Http $http, string $jalur, array $isian = []): Http
    {
        return $http->post($jalur, $isian + ['csrf' => $this->csrf($http)]);
    }

    /**
     * Mengirim form multipart dengan satu berkas di medan `berkas`, dengan token CSRF pengguna itu.
     * Berkasnya sungguh dikirim lewat HTTP ke lokakelas-tes dan disimpan di /srv/berkas kontainer itu.
     *
     * @param array<string, string> $isian
     */
    protected function unggah(Http $http, string $jalur, array $isian, string $nama, string $isi): Http
    {
        return $http->upload($jalur, $isian + ['csrf' => $this->csrf($http)], 'berkas', $nama, $isi);
    }

    /**
     * Membuat satu materi LEWAT APLIKASI sebagai $http dan mengembalikan id-nya. $dasar adalah
     * '/kelas/{k}' (materi kelas) atau '/mata-kuliah/{m}/{t}' (materi mata kuliah). Dengan
     * $terbit = true materinya langsung diterbitkan.
     *
     * @param array<string, string>            $isian  judul, pertemuan, tautan, teks
     * @param array{0: string, 1: string}|null $berkas [nama, isi] untuk jenis BERKAS
     */
    protected function buatMateri(Http $http, string $dasar, string $jenis, array $isian, ?array $berkas = null, bool $terbit = false): int
    {
        $isian += ['jenis' => $jenis, 'judul' => 'Materi uji', 'pertemuan' => ''];
        $r      = $berkas === null ? $this->kirim($http, "{$dasar}/materi", $isian) : $this->unggah($http, "{$dasar}/materi", $isian, $berkas[0], $berkas[1]);
        $this->assertSame(303, $r->status, "membuat materi {$jenis} di {$dasar}: " . substr(strip_tags($r->body), 0, 300));
        $this->assertSame(1, preg_match('#/materi/(\d+)\?pesan=dibuat$#', (string) $r->header('Location'), $m));
        if ($terbit) {
            $this->assertSame(303, $this->kirim($http, "{$dasar}/materi/{$m[1]}/status", ['tindakan' => 'terbitkan'])->status);
        }

        return (int) $m[1];
    }

    /**
     * Membuat satu pengumuman LEWAT APLIKASI sebagai $http dan mengembalikan id-nya. $dasar adalah
     * '/kelas/{k}' (pengumuman kelas, atau satu pertemuannya dengan isian 'pertemuan') atau
     * '/mata-kuliah/{m}/{t}' (semua kelas). Dengan $terbit pengumumannya langsung diterbitkan.
     *
     * @param array<string, string>            $isian  judul, isi, pertemuan
     * @param array{0: string, 1: string}|null $berkas [nama, isi] lampiran pertama
     */
    protected function buatPengumuman(Http $http, string $dasar, array $isian = [], bool $terbit = false, ?array $berkas = null): int
    {
        $isian += ['judul' => 'Pengumuman uji', 'isi' => 'Isi pengumuman uji.', 'pertemuan' => ''];
        $r      = $berkas === null ? $this->kirim($http, "{$dasar}/pengumuman", $isian) : $this->unggah($http, "{$dasar}/pengumuman", $isian, $berkas[0], $berkas[1]);
        $this->assertSame(303, $r->status, "membuat pengumuman di {$dasar}: " . substr(strip_tags($r->body), 0, 300));
        $this->assertSame(1, preg_match('#/pengumuman/(\d+)\?pesan=dibuat$#', (string) $r->header('Location'), $m));
        if ($terbit) {
            $this->assertSame(303, $this->kirim($http, "{$dasar}/pengumuman/{$m[1]}/status", ['tindakan' => 'terbitkan'])->status);
        }

        return (int) $m[1];
    }

    /**
     * Mengirim form multipart dengan BEBERAPA berkas di medan `berkas[]` (kiriman tugas).
     *
     * @param array<string, string>            $isian
     * @param list<array{0: string, 1: string}> $berkas [nama, isi]
     */
    protected function unggahBanyak(Http $http, string $jalur, array $isian, array $berkas, string $medan = 'berkas[]'): Http
    {
        $batas = '----tes' . bin2hex(random_bytes(8));
        $badan = '';
        foreach ($isian + ['csrf' => $this->csrf($http)] as $nama => $nilai) {
            $badan .= "--{$batas}\r\nContent-Disposition: form-data; name=\"{$nama}\"\r\n\r\n{$nilai}\r\n";
        }
        foreach ($berkas as [$nama, $isi]) {
            $badan .= "--{$batas}\r\nContent-Disposition: form-data; name=\"{$medan}\"; filename=\"{$nama}\"\r\nContent-Type: application/octet-stream\r\n\r\n{$isi}\r\n";
        }

        return $http->send('POST', $jalur, $badan . "--{$batas}--\r\n", ['Content-Type' => 'multipart/form-data; boundary=' . $batas]);
    }

    /** Isian form tugas yang sah; tes menimpa yang perlu. */
    protected const TUGAS = [
        'judul' => 'Tugas uji', 'petunjuk' => 'Kerjakan.', 'pertemuan' => '', 'bentuk' => 'KEDUANYA',
        'tipe_boleh' => ['pdf', 'zip', 'png'], 'maks_berkas' => '3', 'skor_maks' => '100',
    ];

    /**
     * Membuat satu tugas LEWAT APLIKASI sebagai $http dan mengembalikan id-nya. $dasar adalah
     * '/kelas/{k}' (tugas kelas) atau '/mata-kuliah/{m}/{t}' (tugas mata kuliah). Dengan $terbit
     * tugasnya langsung diterbitkan — tetapi belum terbuka bagi kelas mana pun (bukaTugas()).
     *
     * @param array<string, mixed> $isian
     */
    protected function buatTugas(Http $http, string $dasar, array $isian = [], bool $terbit = false): int
    {
        $r = $this->kirim($http, "{$dasar}/tugas", $isian + self::TUGAS);
        $this->assertSame(303, $r->status, "membuat tugas di {$dasar}: " . substr(strip_tags($r->body), 0, 300));
        $this->assertSame(1, preg_match('#/tugas/(\d+)\?pesan=dibuat$#', (string) $r->header('Location'), $m));
        if ($terbit) {
            $this->assertSame(303, $this->kirim($http, "{$dasar}/tugas/{$m[1]}/status", ['tindakan' => 'terbitkan'])->status);
        }

        return (int) $m[1];
    }

    /**
     * Waktu sebuah tugas untuk satu kelas, ditulis LANGSUNG ke lokakelas_test (untuk tugas kelompok dengan set kelasnya): hanya dengan begitu
     * tes bisa meletakkan tenggat di masa lalu tanpa menunggu. Waktu relatif terhadap sekarang
     * ('-1 hour', '+1 day'); jam MySQL dan jam tes adalah jam host yang sama.
     */
    protected function bukaTugas(int $tugasId, int $kelasId, string $buka = '-1 day', string $tenggat = '+1 day', ?string $akhir = null, ?int $set = null): void
    {
        $t = static fn (?string $rel): string => $rel === null ? 'NULL' : "'" . gmdate('Y-m-d H:i:s', (int) strtotime($rel)) . "'";
        $s = $set === null ? 'NULL' : (string) $set;
        $this->db->query("INSERT INTO tugas_kelas (tugas_id, class_id, buka_pada, tenggat, batas_akhir, set_kelompok_id, diubah_oleh, diubah_pada) VALUES ({$tugasId}, {$kelasId}, {$t($buka)}, {$t($tenggat)}, {$t($akhir)}, {$s}, 'tes', UTC_TIMESTAMP())
            ON DUPLICATE KEY UPDATE buka_pada = VALUES(buka_pada), tenggat = VALUES(tenggat), batas_akhir = VALUES(batas_akhir), set_kelompok_id = VALUES(set_kelompok_id)");
    }

    /**
     * Membuat satu set kelompok LEWAT APLIKASI sebagai staf $http di kelas $kelasId; mengembalikan id-nya.
     */
    protected function buatSet(Http $http, int $kelasId, string $nama = 'Kelompok proyek'): int
    {
        $r = $this->kirim($http, "/kelas/{$kelasId}/kelompok", ['nama' => $nama]);
        $this->assertSame(303, $r->status, 'membuat set kelompok: ' . substr(strip_tags($r->body), 0, 300));
        $this->assertSame(1, preg_match('#/kelompok/(\d+)\?pesan=setDibuat$#', (string) $r->header('Location'), $m));

        return (int) $m[1];
    }

    /**
     * Membuka lembar presensi pertemuan $nomor LEWAT APLIKASI sebagai staf $http. $tanggal relatif
     * terhadap hari ini di Asia/Jakarta ('now', '-3 day').
     */
    protected function bukaLembar(Http $http, int $kelasId, int $nomor, string $tanggal = 'now'): void
    {
        $r = $this->kirim($http, "/kelas/{$kelasId}/presensi/{$nomor}", ['tanggal' => self::wib($tanggal)[0]]);
        $this->assertSame(303, $r->status, 'membuka lembar presensi: ' . substr(strip_tags($r->body), 0, 300));
        $this->assertStringEndsWith("/presensi/{$nomor}?pesan=dibuka", (string) $r->header('Location'));
    }

    /**
     * Mengisi status satu mahasiswa LEWAT APLIKASI, seperti form tanpa skrip; mengembalikan jawabannya.
     */
    protected function isiPresensi(Http $http, int $kelasId, int $nomor, string $userId, string $status, string $keterangan = ''): Http
    {
        return $this->kirim($http, "/kelas/{$kelasId}/presensi/{$nomor}/mahasiswa/{$userId}", ['status' => $status, 'keterangan' => $keterangan]);
    }

    /**
     * Memundurkan tanggal sebuah lembar LANGSUNG di lokakelas_test: hanya dengan begitu tes bisa
     * meletakkan lembar di luar jendela koreksi tanpa menunggu delapan hari.
     */
    protected function mundurkanLembar(int $kelasId, int $nomor, int $hari): void
    {
        $tanggal = self::wib("-{$hari} day")[0];
        $this->db->query("UPDATE lembar_presensi l JOIN pertemuan p ON p.id = l.pertemuan_id SET l.tanggal = '{$tanggal}' WHERE l.class_id = {$kelasId} AND p.nomor = {$nomor}");
        $this->assertSame(1, $this->db->affected_rows, 'lembar yang dimundurkan tidak ada');
    }

    /** [tanggal, jam] Asia/Jakarta untuk waktu relatif — seperti yang diketik di form. */
    protected static function wib(string $rel): array
    {
        $t = new \DateTimeImmutable($rel, new \DateTimeZone('Asia/Jakarta'));

        return [$t->format('Y-m-d'), $t->format('H:i')];
    }

    /** PDF kecil yang sah menurut isinya; $byte > 0 menambah isi sampai sebesar itu. */
    protected static function pdf(string $tanda = 'uji', int $byte = 0): string
    {
        $isi = "%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [] /Count 0 >>\nendobj\n% {$tanda}\ntrailer\n<< /Root 1 0 R >>\n%%EOF\n";

        return $byte > strlen($isi) ? $isi . str_repeat('%', $byte - strlen($isi)) : $isi;
    }

    /**
     * Wadah ZIP dengan berkas-berkas $isi (nama => isi). Dengan $office ('pptx', 'docx', 'xlsx')
     * ditambahkan [Content_Types].xml dan bagian utama jenis itu, seperti berkas Office sungguhan.
     *
     * @param array<string, string> $isi
     */
    protected static function zip(array $isi = ['catatan.txt' => 'isi uji'], ?string $office = null): string
    {
        $utama = ['pptx' => 'ppt/presentation.xml', 'docx' => 'word/document.xml', 'xlsx' => 'xl/workbook.xml'];
        if ($office !== null) {
            $isi = ['[Content_Types].xml' => '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>', $utama[$office] => '<?xml version="1.0"?><x/>'] + $isi;
        }
        $jalur = tempnam(sys_get_temp_dir(), 'zip');
        $zip   = new \ZipArchive();
        $zip->open($jalur, \ZipArchive::OVERWRITE);
        foreach ($isi as $nama => $data) {
            $zip->addFromString($nama, $data);
        }
        $zip->close();
        $hasil = (string) file_get_contents($jalur);
        unlink($jalur);

        return $hasil;
    }

    /** Gambar uji buatan GD: 'png', 'jpeg' atau 'webp'. */
    protected static function gambar(string $jenis = 'png', int $lebar = 40, int $tinggi = 30): string
    {
        $g = imagecreatetruecolor($lebar, $tinggi);
        imagefill($g, 0, 0, (int) imagecolorallocate($g, 20, 120, 200));
        ob_start();
        match ($jenis) {
            'jpeg' => imagejpeg($g, null, 90),
            'webp' => imagewebp($g, null, 90),
            default => imagepng($g),
        };

        return (string) ob_get_clean();
    }

    /**
     * JPEG dengan segmen EXIF (APP1) yang memuat teks $rahasia — seperti koordinat GPS atau nama
     * pemilik kamera di foto sungguhan — dan segmen komentar. Jalur unggah harus membuang keduanya.
     */
    protected static function jpegBermetadata(string $rahasia): string
    {
        $jpeg = self::gambar('jpeg');
        // TIFF kecil: little-endian, satu IFD dengan satu tag ImageDescription (0x010E) berisi $rahasia.
        $teks = $rahasia . "\0";
        $tiff = "II*\0" . pack('V', 8) . pack('v', 1) . pack('vvVV', 0x010E, 2, strlen($teks), 26) . pack('V', 0) . $teks;
        $app1 = "Exif\0\0" . $tiff;
        $kom  = 'komentar-' . $rahasia;

        return substr($jpeg, 0, 2) . "\xFF\xE1" . pack('n', strlen($app1) + 2) . $app1 . "\xFF\xFE" . pack('n', strlen($kom) + 2) . $kom . substr($jpeg, 2);
    }

    /**
     * Bagian halaman yang sama untuk setiap alamat: isi <main>, tanpa token dan tanpa alamat itu
     * sendiri. Dipakai untuk membuktikan bahwa "tidak ada" dan "bukan hak Anda" dijawab sama.
     */
    protected static function inti(string $body, string $jalur): string
    {
        $inti = preg_match('#<main.*?</main>#s', $body, $m) === 1 ? $m[0] : $body;

        return str_replace($jalur, '', (string) preg_replace('/(csrf|nonce)[^"]*"[^"]*"/', '', $inti));
    }

    /**
     * Nilai sebuah isian form menurut id elemennya, sudah diurai dari HTML (atribut ditulis
     * dengan esc(…, 'attr'), yang menyandikan juga spasi dan titik dua).
     */
    protected static function nilai(string $body, string $id): ?string
    {
        return preg_match('/<input[^>]*\bid="' . preg_quote($id, '/') . '"[^>]*\bvalue="([^"]*)"/', $body, $m) === 1
            ? html_entity_decode($m[1], ENT_QUOTES | ENT_HTML5, 'UTF-8') : null;
    }

    /**
     * Baris log audit LokaKelas menurut aksi, terlama lebih dulu, dengan sebelum/sesudah terurai.
     *
     * @return list<array<string, mixed>>
     */
    protected function audit(string $aksi): array
    {
        $baris = $this->db->query("SELECT * FROM log_audit WHERE aksi = '" . $this->db->real_escape_string($aksi) . "' ORDER BY id")->fetch_all(MYSQLI_ASSOC);
        foreach ($baris as &$b) {
            $b['sebelum'] = $b['sebelum'] === null ? null : json_decode((string) $b['sebelum'], true);
            $b['sesudah'] = $b['sesudah'] === null ? null : json_decode((string) $b['sesudah'], true);
        }

        return $baris;
    }

    /**
     * Menyiapkan satu mata kuliah-tahun LANGSUNG di lokakelas_test (bukan lewat aplikasi): untuk
     * tahun yang tidak aktif, yang lewat aplikasi memang tidak bisa ditulis. Judul pertemuan n
     * adalah "{$awalan} n".
     */
    protected function isiLangsung(int $matkul, int $tahun, string $awalan, string $oleh = 'tes'): void
    {
        Fixtures::insert($this->db, 'matkul_tahun', ['course_id' => $matkul, 'academic_year_id' => $tahun, 'disiapkan_oleh' => $oleh, 'disiapkan_pada' => gmdate('Y-m-d H:i:s')]);
        for ($n = 1; $n <= 16; $n++) {
            Fixtures::insert($this->db, 'pertemuan', [
                'course_id' => $matkul, 'academic_year_id' => $tahun, 'nomor' => $n, 'jenis' => $n === 7 ? 'UTS' : ($n === 15 ? 'UAS' : 'BIASA'),
                'judul' => "{$awalan} {$n}", 'diubah_oleh' => $oleh, 'diubah_pada' => gmdate('Y-m-d H:i:s'),
            ]);
        }
    }

    /**
     * Roster uji: dua mata kuliah (X dan Y) dengan pengampu berbeda; tiga tahun (lama yang
     * diarsipkan, aktif, dan tahun depan yang belum diaktifkan); kelas XA dan XB dengan pengajar
     * berbeda; mahasiswa di tiap kelas, dan yang tidak lagi berhak (mundur, kelas arsip, tahun lama).
     *
     * @return array<string, mixed>
     */
    protected function dunia(): array
    {
        $d = [
            'superadmin' => $this->user('superadmin', 'Admin Uji'),
            'pengampuX'  => $this->user('dosen', 'Pengampu Xaverius'),
            'pengampuY'  => $this->user('dosen', 'Pengampu Yohana'),
            'pengajarA'  => $this->user('dosen', 'Pengajar Aminah'),
            'pengajarB'  => $this->user('dosen', 'Pengajar Bambang'),
            'dosenLuar'  => $this->user('dosen', 'Dosen Tanpakelas'),
            'mhsA'       => $this->user('mahasiswa', 'Mahasiswa Ani'),
            'mhsB'       => $this->user('mahasiswa', 'Mahasiswa Budi'),
            'mhsY'       => $this->user('mahasiswa', 'Mahasiswa Yudi'),
            'mhsMundur'  => $this->user('mahasiswa', 'Mahasiswa Mundur'),
            'mhsArsip'   => $this->user('mahasiswa', 'Mahasiswa Kelasarsip'),
            'mhsLama'    => $this->user('mahasiswa', 'Mahasiswa Tahunlama'),
        ];
        $r = $this->roster;
        $d['tahun']      = RosterFixtures::tahun($r, ['label' => '2026/2027 Ganjil']);
        $d['tahunLama']  = RosterFixtures::tahun($r, ['label' => '2025/2026 Genap', 'status' => 'archived', 'starts_on' => '2026-02-01', 'ends_on' => '2026-07-31']);
        $d['tahunDepan'] = RosterFixtures::tahun($r, ['label' => '2026/2027 Genap', 'status' => 'archived', 'starts_on' => '2027-02-01', 'ends_on' => '2027-07-31']);
        $d['matkulX']    = RosterFixtures::matkul($r, (string) $d['pengampuX']['id'], ['code' => 'UJX101', 'name' => 'Uji Kelas X']);
        $d['matkulY']    = RosterFixtures::matkul($r, (string) $d['pengampuY']['id'], ['code' => 'UJY201', 'name' => 'Uji Kelas Y']);
        $d['kelasXA']    = RosterFixtures::kelas($r, $d['matkulX'], $d['tahun'], ['name' => 'XA']);
        $d['kelasXB']    = RosterFixtures::kelas($r, $d['matkulX'], $d['tahun'], ['name' => 'XB']);
        $d['kelasYA']    = RosterFixtures::kelas($r, $d['matkulY'], $d['tahun'], ['name' => 'YA']);
        $d['kelasXArsip'] = RosterFixtures::kelas($r, $d['matkulX'], $d['tahun'], ['name' => 'XZ-arsip', 'archived_at' => gmdate('Y-m-d H:i:s')]);
        $d['kelasXLama']  = RosterFixtures::kelas($r, $d['matkulX'], $d['tahunLama'], ['name' => 'XL-lama']);
        RosterFixtures::pengajar($r, $d['kelasXA'], (string) $d['pengajarA']['id']);
        RosterFixtures::pengajar($r, $d['kelasXB'], (string) $d['pengajarB']['id']);
        RosterFixtures::pengajar($r, $d['kelasXLama'], (string) $d['pengajarA']['id']);
        RosterFixtures::daftar($r, $d['kelasXA'], (string) $d['mhsA']['id']);
        RosterFixtures::daftar($r, $d['kelasXB'], (string) $d['mhsB']['id']);
        RosterFixtures::daftar($r, $d['kelasYA'], (string) $d['mhsY']['id']);
        RosterFixtures::daftar($r, $d['kelasXA'], (string) $d['mhsMundur']['id'], ['status' => 'MENGUNDURKAN_DIRI']);
        RosterFixtures::daftar($r, $d['kelasXArsip'], (string) $d['mhsArsip']['id']);
        RosterFixtures::daftar($r, $d['kelasXLama'], (string) $d['mhsLama']['id']);

        return $d;
    }
}
