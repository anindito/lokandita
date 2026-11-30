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
    protected const TABEL = ['jadwal_pertemuan', 'pertemuan', 'matkul_tahun', 'log_audit'];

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
