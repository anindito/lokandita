<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Waktu;

/**
 * Struktur LokaKelas (SPEC-LOKAKELAS.md §5): pertemuan 1–16 satu mata kuliah PADA SATU tahun
 * akademik, jadwal tiap pertemuan per kelas, dan penyalinan dari tahun sebelumnya.
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI. Setiap fungsi menerima id mata kuliah, tahun dan kelas
 * yang SUDAH dibaca pemanggil dari roster dengan syarat App\Policy\Akses (App\Libraries\Roster);
 * kelas ini tidak pernah menerima id langsung dari URL dan tidak pernah membaca roster.
 *
 * Setiap perubahan dan baris auditnya ditulis dalam satu transaksi. DBDebug menyala, jadi
 * pernyataan yang gagal melempar galat dan transaksinya dibatalkan — tidak ada "berhasil" palsu.
 */
final class Struktur
{
    public const JUMLAH = 16;

    public const JENIS = ['BIASA', 'UTS', 'UAS'];

    /** Jenis bawaan (SPEC-LOKAKELAS.md §5.1): pertemuan 8 UTS, 16 UAS, lainnya BIASA. */
    public static function jenisBawaan(int $nomor): string
    {
        return match ($nomor) {
            8       => 'UTS',
            16      => 'UAS',
            default => 'BIASA',
        };
    }

    /**
     * @return array<string, mixed>|null null = mata kuliah ini belum disiapkan pada tahun itu
     */
    public static function disiapkan(int $matkulId, int $tahunId): ?array
    {
        return db_connect()->query('SELECT * FROM matkul_tahun WHERE course_id = ? AND academic_year_id = ?', [$matkulId, $tahunId])->getRowArray();
    }

    /**
     * Dari daftar id mata kuliah, mana yang sudah disiapkan pada tahun itu.
     *
     * @param list<int> $matkulIds
     *
     * @return array<int, true>
     */
    public static function disiapkanDari(array $matkulIds, int $tahunId): array
    {
        if ($matkulIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($matkulIds), '?'));
        $baris = db_connect()->query("SELECT course_id FROM matkul_tahun WHERE academic_year_id = ? AND course_id IN ({$tanda})", [$tahunId, ...$matkulIds])->getResultArray();

        return array_fill_keys(array_map('intval', array_column($baris, 'course_id')), true);
    }

    /**
     * @return list<array<string, mixed>> pertemuan menurut nomor; kosong bila belum disiapkan
     */
    public static function pertemuan(int $matkulId, int $tahunId): array
    {
        return db_connect()->query('SELECT id, nomor, jenis, judul FROM pertemuan WHERE course_id = ? AND academic_year_id = ? ORDER BY nomor', [$matkulId, $tahunId])->getResultArray();
    }

    /**
     * Apakah mata kuliah ini pada tahun itu sudah berisi materi atau tugas. Penyalinan hanya
     * boleh selama belum, supaya salinan tidak pernah menggandakan isi.
     *
     * Materi (sejak K3) atau tugas (sejak K4) apa pun pada mata kuliah-tahun itu — tingkat mata
     * kuliah atau kelas, status apa pun, termasuk ARSIP.
     */
    public static function punyaIsi(int $matkulId, int $tahunId): bool
    {
        return Materi::ada($matkulId, $tahunId) || Tugas::ada($matkulId, $tahunId);
    }

    /**
     * "Mulai kosong": 16 pertemuan dengan jenis bawaan dan judul kosong.
     *
     * @return bool false bila sudah disiapkan (tidak ada yang berubah)
     */
    public static function siapkan(int $matkulId, int $tahunId): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            if (! self::kunciMatkulTahun($matkulId, $tahunId, null)) {
                $db->transRollback();

                return false;
            }
            self::buatPertemuan($matkulId, $tahunId, []);
            Audit::catat('matkul.disiapkan', 'matkul_tahun', $matkulId . ':' . $tahunId, null, ['cara' => 'kosong', 'pertemuan' => self::JUMLAH], $matkulId, $tahunId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Mengubah jenis dan judul satu pertemuan.
     *
     * @return bool|null true = berubah, false = isinya sudah sama, null = pertemuan itu tidak ada
     */
    public static function ubahPertemuan(int $matkulId, int $tahunId, int $nomor, string $jenis, string $judul): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama = $db->query('SELECT id, jenis, judul FROM pertemuan WHERE course_id = ? AND academic_year_id = ? AND nomor = ? FOR UPDATE', [$matkulId, $tahunId, $nomor])->getRowArray();
            if ($lama === null || ($lama['jenis'] === $jenis && $lama['judul'] === $judul)) {
                $db->transRollback();

                return $lama === null ? null : false;
            }
            $db->query('UPDATE pertemuan SET jenis = ?, judul = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$jenis, $judul, self::pelaku(), Waktu::kini(), $lama['id']]);
            Audit::catat('pertemuan.diubah', 'pertemuan', (int) $lama['id'], ['nomor' => $nomor, 'jenis' => $lama['jenis'], 'judul' => $lama['judul']], ['nomor' => $nomor, 'jenis' => $jenis, 'judul' => $judul], $matkulId, $tahunId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Dari daftar id tahun, mana yang mata kuliah ini sudah disiapkan di sana — sumber yang
     * bisa disalin.
     *
     * @param list<int> $tahunIds
     *
     * @return list<int>
     */
    public static function tahunBerisi(int $matkulId, array $tahunIds): array
    {
        if ($tahunIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($tahunIds), '?'));
        $baris = db_connect()->query("SELECT academic_year_id FROM matkul_tahun WHERE course_id = ? AND academic_year_id IN ({$tanda})", [$matkulId, ...$tahunIds])->getResultArray();

        return array_map('intval', array_column($baris, 'academic_year_id'));
    }

    /**
     * Menyalin isi tingkat mata kuliah dari tahun $asalId ke tahun $tujuanId, mata kuliah yang
     * SAMA (SPEC-LOKAKELAS.md §5.3): nomor, jenis dan judul pertemuan (K2) dan materi tingkat
     * mata kuliah — versi sekarang, bukan ARSIP, tiba sebagai DRAF, menunjuk dokumen yang sama
     * (K3, Materi::salinTingkatMatkul) dan tugas tingkat mata kuliah — bukan ARSIP, tiba sebagai
     * DRAF, tanpa waktu untuk kelas mana pun (K4, Tugas::salinTingkatMatkul).
     *
     * TIDAK PERNAH disalin: jadwal dan tanggal apa pun, isi tingkat kelas, kiriman, nilai,
     * kelompok, perpanjangan, presensi, pengumuman, jejak akses.
     *
     * Sumbernya hanya dibaca. Bila tujuan sudah disiapkan, jenis dan judul pertemuannya ditimpa
     * dan nilai lamanya masuk ke baris audit.
     *
     * @return string|null null = berhasil; atau kode penolakan: 'sumber' (tahun asal belum
     *                     disiapkan), 'berisi' (tujuan sudah punya materi atau tugas)
     */
    public static function salin(int $matkulId, int $asalId, int $tujuanId): ?string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $sumber = self::pertemuan($matkulId, $asalId);
            if ($asalId === $tujuanId || count($sumber) !== self::JUMLAH) {
                $db->transRollback();

                return 'sumber';
            }
            $baru = self::kunciMatkulTahun($matkulId, $tujuanId, $asalId);
            if (self::punyaIsi($matkulId, $tujuanId)) {
                $db->transRollback();

                return 'berisi';
            }
            $ringkas = static fn (array $daftar): array => array_map(static fn (array $p): array => ['nomor' => (int) $p['nomor'], 'jenis' => $p['jenis'], 'judul' => $p['judul']], $daftar);
            $sebelum = null;
            if ($baru) {
                self::buatPertemuan($matkulId, $tujuanId, $sumber);
            } else {
                $sebelum = ['asal' => self::disiapkan($matkulId, $tujuanId)['asal_academic_year_id'], 'pertemuan' => $ringkas(self::pertemuan($matkulId, $tujuanId))];
                foreach ($sumber as $p) {
                    $db->query('UPDATE pertemuan SET jenis = ?, judul = ?, diubah_oleh = ?, diubah_pada = ? WHERE course_id = ? AND academic_year_id = ? AND nomor = ?', [$p['jenis'], $p['judul'], self::pelaku(), Waktu::kini(), $matkulId, $tujuanId, $p['nomor']]);
                }
                $db->query('UPDATE matkul_tahun SET asal_academic_year_id = ? WHERE course_id = ? AND academic_year_id = ?', [$asalId, $matkulId, $tujuanId]);
            }
            // Tujuan dijamin belum punya materi dan tugas (punyaIsi di atas), jadi salinan tidak menggandakan apa pun.
            $materi = Materi::salinTingkatMatkul($matkulId, $asalId, $tujuanId);
            $tugas  = Tugas::salinTingkatMatkul($matkulId, $asalId, $tujuanId);
            Audit::catat('matkul.disalin', 'matkul_tahun', $matkulId . ':' . $tujuanId, $sebelum, ['asal' => $asalId, 'pertemuan' => $ringkas($sumber), 'materi' => $materi, 'tugas' => $tugas], $matkulId, $tujuanId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return null;
    }

    /**
     * Pertemuan satu mata kuliah-tahun dengan jadwalnya untuk SATU kelas.
     *
     * @return list<array<string, mixed>>
     */
    public static function jadwalKelas(int $matkulId, int $tahunId, int $kelasId): array
    {
        return db_connect()->query('
            SELECT p.id, p.nomor, p.jenis, p.judul, j.mulai, j.selesai, j.ruang
            FROM pertemuan p LEFT JOIN jadwal_pertemuan j ON j.pertemuan_id = p.id AND j.class_id = ?
            WHERE p.course_id = ? AND p.academic_year_id = ?
            ORDER BY p.nomor', [$kelasId, $matkulId, $tahunId])->getResultArray();
    }

    /**
     * Menyimpan jadwal satu pertemuan untuk satu kelas. $mulai dan $selesai dalam UTC
     * ('Y-m-d H:i:s'), atau keduanya null untuk mengosongkan tanggalnya.
     *
     * @return bool|null true = berubah, false = isinya sudah sama, null = pertemuan itu tidak ada
     */
    public static function simpanJadwal(int $matkulId, int $tahunId, int $kelasId, int $nomor, ?string $mulai, ?string $selesai, string $ruang): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $p = $db->query('SELECT id FROM pertemuan WHERE course_id = ? AND academic_year_id = ? AND nomor = ? FOR UPDATE', [$matkulId, $tahunId, $nomor])->getRowArray();
            if ($p === null) {
                $db->transRollback();

                return null;
            }
            $lama    = $db->query('SELECT id, mulai, selesai, ruang FROM jadwal_pertemuan WHERE pertemuan_id = ? AND class_id = ?', [$p['id'], $kelasId])->getRowArray();
            $sesudah = ['nomor' => $nomor, 'mulai' => $mulai, 'selesai' => $selesai, 'ruang' => $ruang];
            $sebelum = $lama === null ? null : ['nomor' => $nomor, 'mulai' => $lama['mulai'], 'selesai' => $lama['selesai'], 'ruang' => $lama['ruang']];
            if ($sebelum === $sesudah || ($lama === null && $mulai === null && $ruang === '')) {
                $db->transRollback();

                return false;
            }
            if ($lama === null) {
                $db->query('INSERT INTO jadwal_pertemuan (pertemuan_id, class_id, mulai, selesai, ruang, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, ?)', [$p['id'], $kelasId, $mulai, $selesai, $ruang, self::pelaku(), Waktu::kini()]);
            } else {
                $db->query('UPDATE jadwal_pertemuan SET mulai = ?, selesai = ?, ruang = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$mulai, $selesai, $ruang, self::pelaku(), Waktu::kini(), $lama['id']]);
            }
            Audit::catat('jadwal.diubah', 'pertemuan', (int) $p['id'], $sebelum, $sesudah, $matkulId, $tahunId, $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Membuat baris matkul_tahun bila belum ada, dan menguncinya sampai transaksi selesai.
     * INSERT IGNORE pada kunci utama: dua permintaan bersamaan tidak bisa sama-sama "yang pertama".
     *
     * @return bool true bila baris itu baru dibuat oleh panggilan ini
     */
    private static function kunciMatkulTahun(int $matkulId, int $tahunId, ?int $asalId): bool
    {
        $db = db_connect();
        $db->query('INSERT IGNORE INTO matkul_tahun (course_id, academic_year_id, asal_academic_year_id, disiapkan_oleh, disiapkan_pada) VALUES (?, ?, ?, ?, ?)', [$matkulId, $tahunId, $asalId, self::pelaku(), Waktu::kini()]);
        $baru = $db->affectedRows() === 1;
        $db->query('SELECT course_id FROM matkul_tahun WHERE course_id = ? AND academic_year_id = ? FOR UPDATE', [$matkulId, $tahunId]);

        return $baru;
    }

    /**
     * @param list<array<string, mixed>> $contoh pertemuan sumber; kosong = jenis bawaan, judul kosong
     */
    private static function buatPertemuan(int $matkulId, int $tahunId, array $contoh): void
    {
        $dari = array_column($contoh, null, 'nomor');
        for ($n = 1; $n <= self::JUMLAH; $n++) {
            db_connect()->query('INSERT INTO pertemuan (course_id, academic_year_id, nomor, jenis, judul, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, ?)', [
                $matkulId, $tahunId, $n, $dari[$n]['jenis'] ?? self::jenisBawaan($n), $dari[$n]['judul'] ?? '', self::pelaku(), Waktu::kini(),
            ]);
        }
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
