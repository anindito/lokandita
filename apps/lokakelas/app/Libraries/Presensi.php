<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Waktu;

/**
 * Presensi (SPEC-LOKAKELAS.md §10; KONTRAK.md §30): lembar per kelas per pertemuan, diisi dosen
 * dengan tangan; setiap perubahan tersimpan di presensi_riwayat; rekap per mahasiswa.
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI. Setiap fungsi menerima id mata kuliah, tahun dan kelas yang
 * SUDAH dibaca pemanggil dari roster dengan syarat App\Policy\Akses, dan lembar yang sudah dibaca
 * terikat ke kelas itu (lembar()). Siapa yang masih boleh mengisi sesudah jendela koreksi
 * diputuskan controller; di sini hanya dicatat ($setelahBatas).
 *
 * Tidak ada fungsi yang menghapus lembar, baris presensi atau riwayatnya.
 *
 * Setiap penulisan mengunci baris lembarnya lebih dulu (FOR UPDATE), sehingga dua permintaan untuk
 * lembar yang sama berjalan bergantian dan keduanya masuk ke riwayat.
 */
final class Presensi
{
    public const STATUS = ['HADIR', 'TERLAMBAT', 'IZIN', 'SAKIT', 'ALPA'];

    /** Yang dihitung hadir dalam persentase (keputusan pemilik, P2): Hadir dan Terlambat. */
    public const DIHITUNG_HADIR = ['HADIR', 'TERLAMBAT'];

    public const KETERANGAN_MAKS = 100;

    /** Pengajar boleh mengisi dan mengubah sampai akhir hari ke-7 sesudah tanggal lembar (WIB). */
    public const JENDELA_HARI = 7;

    /** Tanggal hari ini di Asia/Jakarta, 'Y-m-d'. */
    public static function hariIni(): string
    {
        return (new \DateTimeImmutable('now', new \DateTimeZone('Asia/Jakarta')))->format('Y-m-d');
    }

    /** 'Y-m-d' yang sah, atau null. */
    public static function tanggalSah(string $tanggal): ?string
    {
        $t = \DateTimeImmutable::createFromFormat('!Y-m-d', $tanggal);

        return $t !== false && $t->format('Y-m-d') === $tanggal ? $tanggal : null;
    }

    /** Hari terakhir (WIB) seorang pengajar masih boleh mengubah lembar bertanggal $tanggal. */
    public static function batasPengajar(string $tanggal): string
    {
        return (new \DateTimeImmutable($tanggal))->modify('+' . self::JENDELA_HARI . ' days')->format('Y-m-d');
    }

    public static function dalamJendela(string $tanggal): bool
    {
        return self::hariIni() <= self::batasPengajar($tanggal);
    }

    /**
     * Persentase kehadiran: (Hadir + Terlambat) dari 16 pertemuan (keputusan pemilik 2026-12-05).
     * Izin, Sakit, Alpa dan pertemuan yang belum diisi sama-sama tidak menambah.
     */
    public static function persen(int $hadir): float
    {
        return $hadir * 100 / Struktur::JUMLAH;
    }

    /** Di bawah ambang? Dihitung dengan bilangan bulat, tanpa pembulatan. Tanpa ambang: tidak. */
    public static function diBawah(int $hadir, ?int $ambang): bool
    {
        return $ambang !== null && $hadir * 100 < $ambang * Struktur::JUMLAH;
    }

    /** "81.25" → "81,25" untuk bahasa Indonesia; tanpa nol di belakang. */
    public static function tampilPersen(float $persen, string $locale = 'id'): string
    {
        $t = rtrim(rtrim(number_format($persen, 2, '.', ''), '0'), '.');

        return $locale === 'id' ? str_replace('.', ',', $t) : $t;
    }

    public static function ambang(int $matkulId, int $tahunId): ?int
    {
        $b = db_connect()->query('SELECT ambang_presensi FROM matkul_tahun WHERE course_id = ? AND academic_year_id = ?', [$matkulId, $tahunId])->getRowArray();

        return $b === null || $b['ambang_presensi'] === null ? null : (int) $b['ambang_presensi'];
    }

    /**
     * Ambang kehadiran mata kuliah pada tahun itu; null mengosongkannya.
     *
     * @return bool|null true = berubah, false = sudah sama, null = mata kuliah belum disiapkan
     */
    public static function simpanAmbang(int $matkulId, int $tahunId, ?int $ambang): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama = $db->query('SELECT ambang_presensi FROM matkul_tahun WHERE course_id = ? AND academic_year_id = ? FOR UPDATE', [$matkulId, $tahunId])->getRowArray();
            $dulu = $lama === null || $lama['ambang_presensi'] === null ? null : (int) $lama['ambang_presensi'];
            if ($lama === null || $dulu === $ambang) {
                $db->transRollback();

                return $lama === null ? null : false;
            }
            $db->query('UPDATE matkul_tahun SET ambang_presensi = ? WHERE course_id = ? AND academic_year_id = ?', [$ambang, $matkulId, $tahunId]);
            Audit::catat('presensi.ambang', 'matkul_tahun', $matkulId . ':' . $tahunId, ['ambang' => $dulu], ['ambang' => $ambang], $matkulId, $tahunId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Ke-16 pertemuan dengan jadwal kelas ini dan lembarnya (bila sudah dibuka): `lembar_id`,
     * `tanggal`, `terisi` (baris yang sudah berstatus) dan `baris` (jumlah baris lembar).
     *
     * @return list<array<string, mixed>>
     */
    public static function daftar(int $matkulId, int $tahunId, int $kelasId): array
    {
        return db_connect()->query('
            SELECT p.nomor, p.jenis, p.judul, j.mulai, l.id AS lembar_id, l.tanggal,
                   (SELECT COUNT(*) FROM presensi x WHERE x.lembar_id = l.id AND x.status IS NOT NULL) AS terisi,
                   (SELECT COUNT(*) FROM presensi x WHERE x.lembar_id = l.id) AS baris
            FROM pertemuan p
            LEFT JOIN jadwal_pertemuan j ON j.pertemuan_id = p.id AND j.class_id = ?
            LEFT JOIN lembar_presensi l ON l.pertemuan_id = p.id AND l.class_id = ?
            WHERE p.course_id = ? AND p.academic_year_id = ?
            ORDER BY p.nomor', [$kelasId, $kelasId, $matkulId, $tahunId])->getResultArray();
    }

    /**
     * Pertemuan nomor $nomor mata kuliah-tahun itu dengan jadwal kelas ini dan lembarnya.
     * `lembar_id` null = lembar belum dibuka.
     *
     * @return array<string, mixed>|null null = pertemuan itu tidak ada (nomor salah atau mata kuliah belum disiapkan)
     */
    public static function lembar(int $matkulId, int $tahunId, int $kelasId, int $nomor): ?array
    {
        return db_connect()->query('
            SELECT p.id AS pertemuan_id, p.nomor, p.jenis, p.judul, j.mulai,
                   l.id AS lembar_id, l.tanggal, l.dibuka_oleh, l.dibuka_pada,
                   p.course_id, p.academic_year_id, ? AS class_id
            FROM pertemuan p
            LEFT JOIN jadwal_pertemuan j ON j.pertemuan_id = p.id AND j.class_id = ?
            LEFT JOIN lembar_presensi l ON l.pertemuan_id = p.id AND l.class_id = ?
            WHERE p.course_id = ? AND p.academic_year_id = ? AND p.nomor = ?', [$kelasId, $kelasId, $kelasId, $matkulId, $tahunId, $nomor])->getRowArray();
    }

    /**
     * Membuka lembar: satu baris lembar dan satu baris presensi tanpa status untuk tiap mahasiswa
     * yang AKTIF di kelas itu sekarang ($aktif, dari roster).
     *
     * @param list<string> $aktif
     *
     * @return bool|null true = dibuka, false = sudah ada (tidak ada yang berubah), null = pertemuan tidak ada
     */
    public static function buka(int $matkulId, int $tahunId, int $kelasId, int $nomor, string $tanggal, array $aktif): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            // Kunci baris pertemuan: dua pembukaan bersamaan untuk kelas yang sama bergantian.
            $p = $db->query('SELECT id FROM pertemuan WHERE course_id = ? AND academic_year_id = ? AND nomor = ? FOR UPDATE', [$matkulId, $tahunId, $nomor])->getRowArray();
            if ($p === null || $db->query('SELECT id FROM lembar_presensi WHERE pertemuan_id = ? AND class_id = ?', [$p['id'], $kelasId])->getRowArray() !== null) {
                $db->transRollback();

                return $p === null ? null : false;
            }
            $db->query('INSERT INTO lembar_presensi (pertemuan_id, course_id, academic_year_id, class_id, tanggal, dibuka_oleh, dibuka_pada) VALUES (?, ?, ?, ?, ?, ?, ?)', [$p['id'], $matkulId, $tahunId, $kelasId, $tanggal, self::pelaku(), Waktu::kini()]);
            $id = (int) $db->insertID();
            foreach (array_values(array_unique($aktif)) as $u) {
                $db->query('INSERT INTO presensi (lembar_id, user_id) VALUES (?, ?)', [$id, $u]);
            }
            Audit::catat('presensi.dibuka', 'lembar_presensi', $id, null, ['nomor' => $nomor, 'tanggal' => $tanggal, 'mahasiswa' => count(array_unique($aktif))], $matkulId, $tahunId, $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Baris presensi satu lembar.
     *
     * @return array<string, array<string, mixed>> id pengguna => baris
     */
    public static function baris(int $lembarId): array
    {
        return array_column(db_connect()->query('SELECT id, user_id, status, keterangan, diubah_oleh, diubah_pada FROM presensi WHERE lembar_id = ?', [$lembarId])->getResultArray(), null, 'user_id');
    }

    /**
     * "Tandai semua Hadir": HADIR untuk mahasiswa aktif yang BELUM berstatus di lembar ini; status
     * yang sudah diisi tidak pernah ditimpa. Tiap mahasiswa mendapat baris riwayat; log audit
     * mendapat satu baris dengan jumlahnya.
     *
     * @param array<string, mixed> $lembar baris lembar()
     * @param list<string>         $aktif  mahasiswa aktif kelas itu sekarang
     *
     * @return int jumlah mahasiswa yang ditandai
     */
    public static function semuaHadir(array $lembar, array $aktif, bool $setelahBatas): int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $id = self::kunci($lembar);
            $ada = self::baris($id);
            $n   = 0;
            foreach (array_values(array_unique($aktif)) as $u) {
                if (($ada[$u]['status'] ?? null) !== null) {
                    continue;
                }
                self::tulis($id, $u, $ada[$u] ?? null, 'HADIR', (string) ($ada[$u]['keterangan'] ?? ''), $setelahBatas);
                $n++;
            }
            if ($n === 0) {
                $db->transRollback();

                return 0;
            }
            Audit::catat('presensi.semuaHadir', 'lembar_presensi', $id, null, ['nomor' => (int) $lembar['nomor'], 'ditandai' => $n, 'setelah_batas' => $setelahBatas], (int) $lembar['course_id'], (int) $lembar['academic_year_id'], (int) $lembar['class_id']);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $n;
    }

    /**
     * Status dan keterangan satu mahasiswa pada satu lembar. Untuk SAKIT keterangan tidak disimpan
     * (tanpa diagnosis, SPEC-LOKAKELAS.md §10). Setiap perubahan mendapat baris riwayat; mengubah
     * status yang SUDAH diisi adalah koreksi dan juga mendapat baris log audit.
     *
     * @param array<string, mixed> $lembar baris lembar()
     *
     * @return bool true = berubah, false = isinya sudah sama
     */
    public static function simpan(array $lembar, string $userId, string $status, string $keterangan, bool $setelahBatas): bool
    {
        if ($status === 'SAKIT') {
            $keterangan = '';
        }
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $id   = self::kunci($lembar);
            $lama = $db->query('SELECT id, status, keterangan FROM presensi WHERE lembar_id = ? AND user_id = ?', [$id, $userId])->getRowArray();
            if ($lama !== null && $lama['status'] === $status && $lama['keterangan'] === $keterangan) {
                $db->transRollback();

                return false;
            }
            $barisId = self::tulis($id, $userId, $lama, $status, $keterangan, $setelahBatas);
            if (($lama['status'] ?? null) !== null) {
                Audit::catat(
                    'presensi.dikoreksi',
                    'presensi',
                    $barisId,
                    ['nomor' => (int) $lembar['nomor'], 'user' => $userId, 'status' => $lama['status'], 'keterangan' => $lama['keterangan']],
                    ['nomor' => (int) $lembar['nomor'], 'user' => $userId, 'status' => $status, 'keterangan' => $keterangan, 'setelah_batas' => $setelahBatas],
                    (int) $lembar['course_id'],
                    (int) $lembar['academic_year_id'],
                    (int) $lembar['class_id'],
                );
            }
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Mengubah tanggal lembar (pengampu dan superadmin; diputuskan controller).
     *
     * @param array<string, mixed> $lembar baris lembar()
     */
    public static function ubahTanggal(array $lembar, string $tanggal): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $id   = self::kunci($lembar);
            $lama = (string) $db->query('SELECT tanggal FROM lembar_presensi WHERE id = ?', [$id])->getRowArray()['tanggal'];
            if ($lama === $tanggal) {
                $db->transRollback();

                return false;
            }
            $db->query('UPDATE lembar_presensi SET tanggal = ? WHERE id = ?', [$tanggal, $id]);
            Audit::catat('presensi.tanggal', 'lembar_presensi', $id, ['nomor' => (int) $lembar['nomor'], 'tanggal' => $lama], ['nomor' => (int) $lembar['nomor'], 'tanggal' => $tanggal], (int) $lembar['course_id'], (int) $lembar['academic_year_id'], (int) $lembar['class_id']);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Riwayat satu lembar, terbaru lebih dulu.
     *
     * @return list<array<string, mixed>>
     */
    public static function riwayat(int $lembarId): array
    {
        return db_connect()->query('
            SELECT r.id, pr.user_id, r.status_lama, r.status_baru, r.keterangan_lama, r.keterangan_baru, r.setelah_batas, r.oleh, r.pada
            FROM presensi_riwayat r JOIN presensi pr ON pr.id = r.presensi_id
            WHERE pr.lembar_id = ?
            ORDER BY r.id DESC', [$lembarId])->getResultArray();
    }

    /**
     * Mahasiswa yang punya baris di lembar mana pun kelas ini — termasuk yang sudah tidak aktif di
     * kelas itu (pindah atau keluar): barisnya tetap, dan staf tetap melihatnya.
     *
     * @return list<string>
     */
    public static function pernahDiKelas(int $kelasId): array
    {
        return array_map('strval', array_column(db_connect()->query('
            SELECT DISTINCT pr.user_id FROM presensi pr JOIN lembar_presensi l ON l.id = pr.lembar_id WHERE l.class_id = ?', [$kelasId])->getResultArray(), 'user_id'));
    }

    /**
     * Rekap per mahasiswa untuk SATU mata kuliah pada satu tahun, dilihat dari kelas $kelasId
     * (SPEC-LOKAKELAS.md §10): baris yang ditulis di kelas lama mata kuliah dan tahun yang sama
     * ikut dihitung. Tiap pertemuan dihitung SATU kali: baris kelas ini bila sudah berstatus,
     * kalau tidak baris kelas lain yang paling akhir diubah.
     *
     * @param list<string> $userIds
     *
     * @return array<string, array{per: array<int, array<string, mixed>>, jumlah: array<string, int>, hadir: int, persen: float}>
     */
    public static function rekap(int $matkulId, int $tahunId, int $kelasId, array $userIds): array
    {
        $userIds = array_values(array_unique($userIds));
        $kosong  = ['per' => [], 'jumlah' => array_fill_keys(self::STATUS, 0), 'hadir' => 0, 'persen' => 0.0];
        $hasil   = array_fill_keys($userIds, $kosong);
        if ($userIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($userIds), '?'));
        $baris = db_connect()->query("
            SELECT pr.user_id, p.nomor, l.class_id, l.tanggal, pr.status, pr.keterangan
            FROM presensi pr
            JOIN lembar_presensi l ON l.id = pr.lembar_id
            JOIN pertemuan p ON p.id = l.pertemuan_id
            WHERE l.course_id = ? AND l.academic_year_id = ? AND pr.status IS NOT NULL AND pr.user_id IN ({$tanda})
            ORDER BY (l.class_id = ?) DESC, pr.diubah_pada DESC, pr.id DESC", [$matkulId, $tahunId, ...$userIds, $kelasId])->getResultArray();
        foreach ($baris as $b) {
            $u = (string) $b['user_id'];
            $n = (int) $b['nomor'];
            // Urutan kueri: baris kelas ini lebih dulu, lalu yang paling akhir diubah. Yang pertama menang.
            if (isset($hasil[$u]['per'][$n])) {
                continue;
            }
            $hasil[$u]['per'][$n] = ['status' => $b['status'], 'keterangan' => $b['keterangan'], 'tanggal' => $b['tanggal'], 'kelas_lain' => (int) $b['class_id'] !== $kelasId];
            $hasil[$u]['jumlah'][$b['status']]++;
        }
        foreach ($hasil as $u => $r) {
            $hadir               = array_sum(array_intersect_key($r['jumlah'], array_flip(self::DIHITUNG_HADIR)));
            $hasil[$u]['hadir']  = $hadir;
            $hasil[$u]['persen'] = self::persen($hadir);
        }

        return $hasil;
    }

    /**
     * Mengunci baris lembar sampai transaksi selesai dan mengembalikan id-nya.
     *
     * @param array<string, mixed> $lembar
     */
    private static function kunci(array $lembar): int
    {
        $b = db_connect()->query('SELECT id FROM lembar_presensi WHERE id = ? AND class_id = ? FOR UPDATE', [(int) $lembar['lembar_id'], (int) $lembar['class_id']])->getRowArray();
        if ($b === null) {
            throw new \LogicException('Lembar presensi tidak ada: pemanggil harus membacanya lewat Presensi::lembar().');
        }

        return (int) $b['id'];
    }

    /**
     * Menulis status baru dan baris riwayatnya. Dipanggil di dalam transaksi yang sudah mengunci lembar.
     *
     * @param array<string, mixed>|null $lama baris presensi sekarang, atau null bila belum ada (mahasiswa yang masuk sesudah lembar dibuka)
     *
     * @return int id baris presensi
     */
    private static function tulis(int $lembarId, string $userId, ?array $lama, string $status, string $keterangan, bool $setelahBatas): int
    {
        $db   = db_connect();
        $kini = Waktu::kini();
        if ($lama === null) {
            $db->query('INSERT INTO presensi (lembar_id, user_id, status, keterangan, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?)', [$lembarId, $userId, $status, $keterangan, self::pelaku(), $kini]);
            $id = (int) $db->insertID();
        } else {
            $id = (int) $lama['id'];
            $db->query('UPDATE presensi SET status = ?, keterangan = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$status, $keterangan, self::pelaku(), $kini, $id]);
        }
        $db->query('INSERT INTO presensi_riwayat (presensi_id, status_lama, status_baru, keterangan_lama, keterangan_baru, setelah_batas, oleh, pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', [
            $id, $lama['status'] ?? null, $status, (string) ($lama['keterangan'] ?? ''), $keterangan, $setelahBatas ? 1 : 0, self::pelaku(), $kini,
        ]);

        return $id;
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
