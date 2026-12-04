<?php

declare(strict_types=1);

namespace App\Libraries;

use App\Libraries\Berkas\Jenis;
use CodeIgniter\Database\Exceptions\DatabaseException;
use Lokandita\Auth\Current;
use Lokandita\Auth\Log;
use Lokandita\Auth\Waktu;

/**
 * Tugas perorangan LokaKelas (SPEC-LOKAKELAS.md §7; KONTRAK.md §27): tugas pada tingkat mata
 * kuliah (class_id NULL) atau tingkat kelas, waktu buka dan tenggat PER KELAS, perpanjangan per
 * mahasiswa, kiriman berversi, nilai dan rilisnya.
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI, tetapi LINGKUP selalu ikut di kueri, seperti
 * App\Libraries\Materi: setiap fungsi menerima id mata kuliah, tahun dan kelas yang SUDAH dibaca
 * pemanggil dari roster dengan syarat App\Policy\Akses. Fungsi yang menerima `$g` menerima baris
 * dari satu() — tugas yang sudah lolos lingkup itu.
 *
 * Mahasiswa hanya pernah dilayani dengan $hanyaTerlihat = true (syarat TERLIHAT di kueri), dan
 * kiriman serta nilainya selalu dibaca TERIKAT ke id penggunanya sendiri.
 */
final class Tugas
{
    public const BENTUK = ['BERKAS', 'TEKS', 'KEDUANYA'];

    public const JUDUL_MAKS = 190;

    public const BERKAS_MAKS = 5;

    public const SKOR_MAKS = 1000;

    public const ALASAN_MAKS = 500;

    public const UMPAN_MAKS = 5000;

    /**
     * Satu-satunya aturan "terlihat oleh mahasiswa kelas itu": tugasnya terbit, kelasnya sudah
     * diberi waktu buka, dan waktu itu sudah tiba menurut jam SERVER (MySQL). Alias `tk` adalah
     * baris tugas_kelas milik kelas mahasiswa itu.
     */
    public const TERLIHAT = "g.status = 'TERBIT' AND tk.buka_pada IS NOT NULL AND tk.buka_pada <= UTC_TIMESTAMP()";

    private const PILIH = '
        SELECT g.id, g.course_id, g.academic_year_id, g.class_id, g.pertemuan_id, g.judul, g.petunjuk, g.mode, g.bentuk,
               g.tipe_boleh, g.maks_berkas, g.skor_maks, g.terima_terlambat, g.status, g.dibuat_oleh, g.dibuat_pada, g.diubah_pada,
               p.nomor AS pertemuan_nomor,
               tk.buka_pada, tk.tenggat, tk.batas_akhir, tk.dirilis_pada,
               (tk.buka_pada IS NOT NULL AND tk.buka_pada > UTC_TIMESTAMP()) AS belum_buka,
               EXISTS (SELECT 1 FROM kiriman kx WHERE kx.tugas_id = g.id) AS ada_kiriman
        FROM tugas g
        LEFT JOIN pertemuan p ON p.id = g.pertemuan_id
        LEFT JOIN tugas_kelas tk ON tk.tugas_id = g.id AND tk.class_id = ?';

    /**
     * @return array{0: string, 1: list<int|null>}
     */
    private static function lingkup(int $matkulId, int $tahunId, ?int $kelasId): array
    {
        return $kelasId === null
            ? ['g.course_id = ? AND g.academic_year_id = ? AND g.class_id IS NULL', [null, $matkulId, $tahunId]]
            : ['g.course_id = ? AND g.academic_year_id = ? AND (g.class_id IS NULL OR g.class_id = ?)', [$kelasId, $matkulId, $tahunId, $kelasId]];
    }

    /**
     * Tugas dalam lingkup, urut pertemuan (yang umum di akhir) lalu urutan dibuat. Dengan $kelasId
     * tiap baris membawa waktu kelas itu (buka_pada, tenggat, batas_akhir, dirilis_pada).
     *
     * @return list<array<string, mixed>>
     */
    public static function daftar(int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE {$di}{$terlihat} ORDER BY (p.nomor IS NULL), p.nomor, g.id", $ikat)->getResultArray();
    }

    /**
     * @return array<string, mixed>|null null bila tidak ada, di luar lingkup, atau (untuk mahasiswa) tidak terlihat
     */
    public static function satu(int $id, int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): ?array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE g.id = ? AND {$di}{$terlihat}", [$ikat[0], $id, ...array_slice($ikat, 1)])->getRowArray();
    }

    /**
     * @param array<string, mixed> $g
     *
     * @return list<string> tipe berkas yang boleh dikirim untuk tugas itu
     */
    public static function tipeBoleh(array $g): array
    {
        return array_values(array_intersect(array_keys(Jenis::TIPE), explode(',', (string) $g['tipe_boleh'])));
    }

    /** Skor untuk dibaca: paling banyak dua desimal, tanpa nol di belakang. */
    public static function tampilSkor(string|float|int|null $skor): string
    {
        if ($skor === null || $skor === '') {
            return '';
        }

        return rtrim(rtrim(number_format((float) $skor, 2, '.', ''), '0'), '.');
    }

    private static function pertemuanId(int $matkulId, int $tahunId, int $nomor): ?int
    {
        $p = db_connect()->query('SELECT id FROM pertemuan WHERE course_id = ? AND academic_year_id = ? AND nomor = ?', [$matkulId, $tahunId, $nomor])->getRowArray();

        return $p === null ? null : (int) $p['id'];
    }

    /**
     * Membuat tugas baru sebagai DRAF, tanpa waktu untuk kelas mana pun.
     *
     * @param array{judul: string, petunjuk: string, bentuk: string, tipe_boleh: list<string>, maks_berkas: int, skor_maks: int, terima_terlambat: bool} $isi
     * @param int|null $nomor nomor pertemuan (1–16), null = umum
     *
     * @return int|null id tugas; null bila mata kuliah belum disiapkan pada tahun itu atau nomor pertemuannya tidak ada
     */
    public static function buat(int $matkulId, int $tahunId, ?int $kelasId, array $isi, ?int $nomor): ?int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $pertemuanId = null;
            if (Struktur::disiapkan($matkulId, $tahunId) === null || ($nomor !== null && ($pertemuanId = self::pertemuanId($matkulId, $tahunId, $nomor)) === null)) {
                $db->transRollback();

                return null;
            }
            $kini = Waktu::kini();
            $db->query('INSERT INTO tugas (course_id, academic_year_id, class_id, pertemuan_id, judul, petunjuk, mode, bentuk, tipe_boleh, maks_berkas, skor_maks, terima_terlambat, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, \'INDIVIDU\', ?, ?, ?, ?, ?, \'DRAF\', ?, ?, ?, ?)', [
                $matkulId, $tahunId, $kelasId, $pertemuanId, $isi['judul'], $isi['petunjuk'], $isi['bentuk'], implode(',', $isi['tipe_boleh']),
                $isi['maks_berkas'], $isi['skor_maks'], $isi['terima_terlambat'] ? 1 : 0, self::pelaku(), $kini, self::pelaku(), $kini,
            ]);
            $id = (int) $db->insertID();
            Audit::catat('tugas.dibuat', 'tugas', $id, null, self::ringkas($isi, $nomor) + ['tingkat' => $kelasId === null ? 'mata_kuliah' : 'kelas'], $matkulId, $tahunId, $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $id;
    }

    /**
     * Mengubah sebuah tugas. Begitu ada kiriman pertama, bentuk kiriman, tipe berkas, jumlah
     * berkas dan skala nilainya terkunci (SPEC-LOKAKELAS.md §7); judul, petunjuk, pertemuan dan
     * kebijakan terlambat tetap bisa diubah.
     *
     * @param array<string, mixed> $g baris dari satu()
     * @param array{judul: string, petunjuk: string, bentuk: string, tipe_boleh: list<string>, maks_berkas: int, skor_maks: int, terima_terlambat: bool} $isi
     *
     * @return string 'berubah', 'sama', 'pertemuan' (nomor tidak ada) atau 'terkunci'
     */
    public static function ubah(array $g, array $isi, ?int $nomor): string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $pertemuanId = null;
            if ($nomor !== null && ($pertemuanId = self::pertemuanId((int) $g['course_id'], (int) $g['academic_year_id'], $nomor)) === null) {
                $db->transRollback();

                return 'pertemuan';
            }
            $lama    = $db->query('SELECT g.judul, g.petunjuk, g.bentuk, g.tipe_boleh, g.maks_berkas, g.skor_maks, g.terima_terlambat, p.nomor, EXISTS (SELECT 1 FROM kiriman kx WHERE kx.tugas_id = g.id) AS ada_kiriman FROM tugas g LEFT JOIN pertemuan p ON p.id = g.pertemuan_id WHERE g.id = ? FOR UPDATE', [$g['id']])->getRowArray();
            $sebelum = self::ringkas([
                'judul' => (string) $lama['judul'], 'petunjuk' => (string) $lama['petunjuk'], 'bentuk' => (string) $lama['bentuk'], 'tipe_boleh' => self::tipeBoleh($lama),
                'maks_berkas' => (int) $lama['maks_berkas'], 'skor_maks' => (int) $lama['skor_maks'], 'terima_terlambat' => (int) $lama['terima_terlambat'] === 1,
            ], $lama['nomor'] === null ? null : (int) $lama['nomor']);
            $sesudah = self::ringkas($isi, $nomor);
            if ($sebelum === $sesudah) {
                $db->transRollback();

                return 'sama';
            }
            if ((int) $lama['ada_kiriman'] === 1) {
                foreach (['bentuk', 'tipe_boleh', 'maks_berkas', 'skor_maks'] as $kunci) {
                    if ($sebelum[$kunci] !== $sesudah[$kunci]) {
                        $db->transRollback();

                        return 'terkunci';
                    }
                }
            }
            $db->query('UPDATE tugas SET judul = ?, petunjuk = ?, pertemuan_id = ?, bentuk = ?, tipe_boleh = ?, maks_berkas = ?, skor_maks = ?, terima_terlambat = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [
                $isi['judul'], $isi['petunjuk'], $pertemuanId, $isi['bentuk'], implode(',', $isi['tipe_boleh']), $isi['maks_berkas'], $isi['skor_maks'], $isi['terima_terlambat'] ? 1 : 0,
                self::pelaku(), Waktu::kini(), $g['id'],
            ]);
            Audit::catat('tugas.diubah', 'tugas', (int) $g['id'], $sebelum, $sesudah, (int) $g['course_id'], (int) $g['academic_year_id'], self::kelasDari($g));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return 'berubah';
    }

    /**
     * @param array<string, mixed> $isi
     *
     * @return array<string, mixed>
     */
    private static function ringkas(array $isi, ?int $nomor): array
    {
        $tipe = array_values($isi['tipe_boleh']);
        sort($tipe);

        return [
            'judul' => $isi['judul'], 'petunjuk' => $isi['petunjuk'], 'pertemuan' => $nomor, 'bentuk' => $isi['bentuk'], 'tipe_boleh' => $tipe,
            'maks_berkas' => (int) $isi['maks_berkas'], 'skor_maks' => (int) $isi['skor_maks'], 'terima_terlambat' => (bool) $isi['terima_terlambat'],
        ];
    }

    /**
     * Status tugas. Tidak ada penghapusan: yang dibuang dari tampilan menjadi ARSIP.
     *
     *   terbitkan  DRAF -> TERBIT (mahasiswa sebuah kelas baru melihatnya pada waktu buka kelasnya)
     *   tarik      TERBIT -> DRAF
     *   arsipkan   DRAF atau TERBIT -> ARSIP
     *   pulihkan   ARSIP -> DRAF
     *
     * @param array<string, mixed> $g
     *
     * @return bool false bila tindakan itu tidak berlaku pada status sekarang
     */
    public static function ubahStatus(array $g, string $tindakan): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $s = (string) $db->query('SELECT status FROM tugas WHERE id = ? FOR UPDATE', [$g['id']])->getRowArray()['status'];
            [$aksi, $status, $boleh] = match ($tindakan) {
                'terbitkan' => ['tugas.diterbitkan', 'TERBIT', $s === 'DRAF'],
                'tarik'     => ['tugas.ditarik', 'DRAF', $s === 'TERBIT'],
                'arsipkan'  => ['tugas.diarsipkan', 'ARSIP', $s !== 'ARSIP'],
                'pulihkan'  => ['tugas.dipulihkan', 'DRAF', $s === 'ARSIP'],
                default     => ['', '', false],
            };
            if (! $boleh) {
                $db->transRollback();

                return false;
            }
            $db->query('UPDATE tugas SET status = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$status, self::pelaku(), Waktu::kini(), $g['id']]);
            Audit::catat($aksi, 'tugas', (int) $g['id'], ['status' => $s], ['status' => $status, 'judul' => $g['judul']], (int) $g['course_id'], (int) $g['academic_year_id'], self::kelasDari($g));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Waktu buka, tenggat dan batas akhir kiriman terlambat sebuah tugas UNTUK SATU KELAS (UTC).
     * Ketiganya null mengosongkan waktunya — tugas tertutup lagi bagi kelas itu — dan itu ditolak
     * begitu kelas itu punya kiriman.
     *
     * @param array<string, mixed> $g
     *
     * @return string 'berubah', 'sama' atau 'adaKiriman'
     */
    public static function aturWaktu(array $g, int $kelasId, ?string $buka, ?string $tenggat, ?string $batasAkhir): string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama    = $db->query('SELECT buka_pada, tenggat, batas_akhir FROM tugas_kelas WHERE tugas_id = ? AND class_id = ? FOR UPDATE', [$g['id'], $kelasId])->getRowArray();
            $sebelum = ['buka_pada' => $lama['buka_pada'] ?? null, 'tenggat' => $lama['tenggat'] ?? null, 'batas_akhir' => $lama['batas_akhir'] ?? null];
            $sesudah = ['buka_pada' => $buka, 'tenggat' => $tenggat, 'batas_akhir' => $batasAkhir];
            if ($sebelum === $sesudah) {
                $db->transRollback();

                return 'sama';
            }
            if ($buka === null && $db->query('SELECT 1 FROM kiriman WHERE tugas_id = ? AND class_id = ? LIMIT 1', [$g['id'], $kelasId])->getRowArray() !== null) {
                $db->transRollback();

                return 'adaKiriman';
            }
            $db->query('INSERT INTO tugas_kelas (tugas_id, class_id, buka_pada, tenggat, batas_akhir, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON DUPLICATE KEY UPDATE buka_pada = VALUES(buka_pada), tenggat = VALUES(tenggat), batas_akhir = VALUES(batas_akhir), diubah_oleh = VALUES(diubah_oleh), diubah_pada = VALUES(diubah_pada)',
                [$g['id'], $kelasId, $buka, $tenggat, $batasAkhir, self::pelaku(), Waktu::kini()]);
            Audit::catat('tugas.waktu_diubah', 'tugas', (int) $g['id'], $sebelum, $sesudah + ['judul' => $g['judul']], (int) $g['course_id'], (int) $g['academic_year_id'], $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return 'berubah';
    }

    /**
     * Merilis nilai sebuah tugas untuk satu kelas, atau menarik rilisnya.
     *
     * @param array<string, mixed> $g
     *
     * @return bool false bila keadaannya sudah demikian
     */
    public static function rilis(array $g, int $kelasId, bool $rilis): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama  = $db->query('SELECT dirilis_pada FROM tugas_kelas WHERE tugas_id = ? AND class_id = ? FOR UPDATE', [$g['id'], $kelasId])->getRowArray();
            $sudah = ($lama['dirilis_pada'] ?? null) !== null;
            if ($sudah === $rilis) {
                $db->transRollback();

                return false;
            }
            $kini = Waktu::kini();
            $db->query('INSERT INTO tugas_kelas (tugas_id, class_id, dirilis_pada, dirilis_oleh, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?)
                ON DUPLICATE KEY UPDATE dirilis_pada = VALUES(dirilis_pada), dirilis_oleh = VALUES(dirilis_oleh)',
                [$g['id'], $kelasId, $rilis ? $kini : null, $rilis ? self::pelaku() : null, self::pelaku(), $kini]);
            $jumlah = (int) $db->query('SELECT COUNT(*) AS n FROM nilai WHERE tugas_id = ? AND class_id = ?', [$g['id'], $kelasId])->getRowArray()['n'];
            Audit::catat($rilis ? 'nilai.dirilis' : 'nilai.rilis_ditarik', 'tugas', (int) $g['id'], ['dirilis_pada' => $lama['dirilis_pada'] ?? null], ['dirilis_pada' => $rilis ? $kini : null, 'judul' => $g['judul'], 'jumlah_nilai' => $jumlah], (int) $g['course_id'], (int) $g['academic_year_id'], $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Perpanjangan tenggat untuk satu mahasiswa. Hanya menambah baris; yang terbaru yang berlaku.
     * Tenggat barunya harus sesudah tenggat kelas, jadi perpanjangan tidak pernah memendekkan.
     *
     * @param array<string, mixed> $g
     *
     * @return string 'ok', 'belumAdaTenggat' (kelas belum diberi waktu) atau 'lebihAwal'
     */
    public static function perpanjang(array $g, int $kelasId, string $userId, string $tenggatUtc, string $alasan): string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $tk = $db->query('SELECT tenggat FROM tugas_kelas WHERE tugas_id = ? AND class_id = ? FOR UPDATE', [$g['id'], $kelasId])->getRowArray();
            if (($tk['tenggat'] ?? null) === null) {
                $db->transRollback();

                return 'belumAdaTenggat';
            }
            if ($tenggatUtc <= (string) $tk['tenggat']) {
                $db->transRollback();

                return 'lebihAwal';
            }
            $lama = $db->query('SELECT tenggat, alasan FROM perpanjangan WHERE tugas_id = ? AND user_id = ? ORDER BY id DESC LIMIT 1', [$g['id'], $userId])->getRowArray();
            $db->query('INSERT INTO perpanjangan (tugas_id, class_id, user_id, tenggat, alasan, dibuat_oleh, dibuat_pada) VALUES (?, ?, ?, ?, ?, ?, ?)', [$g['id'], $kelasId, $userId, $tenggatUtc, $alasan, self::pelaku(), Waktu::kini()]);
            Audit::catat('perpanjangan.diberikan', 'tugas', (int) $g['id'], $lama === null ? null : ['tenggat' => $lama['tenggat'], 'alasan' => $lama['alasan']],
                ['mahasiswa' => $userId, 'tenggat' => $tenggatUtc, 'alasan' => $alasan, 'tenggat_kelas' => $tk['tenggat'], 'judul' => $g['judul']], (int) $g['course_id'], (int) $g['academic_year_id'], $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return 'ok';
    }

    /**
     * SATU-SATUNYA aturan "bolehkah mahasiswa ini mengirim sekarang" (SPEC-LOKAKELAS.md §7),
     * dihitung dari jam MySQL pada saat ditanya — bukan jam peramban dan bukan jam PHP:
     *
     *   tutup      tugasnya tidak terbit, kelasnya belum diberi waktu, atau waktu bukanya belum tiba
     *   tepat      sebelum tenggat yang berlaku baginya: tenggat kelas, atau perpanjangannya bila lebih akhir
     *   terlambat  tenggat itu sudah lewat, tugasnya menerima kiriman terlambat, dan batas akhir kelas belum lewat
     *   lewat      selain itu: tidak diterima lagi
     *
     * @return array{keadaan: string, tenggat_berlaku: string|null, perpanjangan: string|null, batas_akhir: string|null, kini: string}
     */
    public static function keadaan(int $tugasId, int $kelasId, string $userId): array
    {
        $b = db_connect()->query('
            SELECT g.status, g.terima_terlambat, tk.buka_pada, tk.tenggat, tk.batas_akhir, UTC_TIMESTAMP() AS kini,
                   (SELECT px.tenggat FROM perpanjangan px WHERE px.tugas_id = g.id AND px.user_id = ? ORDER BY px.id DESC LIMIT 1) AS perpanjangan
            FROM tugas g LEFT JOIN tugas_kelas tk ON tk.tugas_id = g.id AND tk.class_id = ?
            WHERE g.id = ?', [$userId, $kelasId, $tugasId])->getRowArray();
        $kini    = (string) ($b['kini'] ?? Waktu::kini());
        $tenggat = $b['tenggat'] ?? null;
        $panjang = $tenggat !== null && ($b['perpanjangan'] ?? null) !== null && $b['perpanjangan'] > $tenggat ? (string) $b['perpanjangan'] : null;
        $berlaku = $panjang ?? $tenggat;
        $akhir   = $b !== null && (int) $b['terima_terlambat'] === 1 && $b['batas_akhir'] !== null && $b['batas_akhir'] > $berlaku ? (string) $b['batas_akhir'] : null;
        $keadaan = match (true) {
            $b === null || $b['status'] !== 'TERBIT' || $b['buka_pada'] === null || $b['buka_pada'] > $kini => 'tutup',
            $kini < $berlaku                   => 'tepat',
            $akhir !== null && $kini < $akhir  => 'terlambat',
            default                            => 'lewat',
        };

        return ['keadaan' => $keadaan, 'tenggat_berlaku' => $berlaku, 'perpanjangan' => $panjang, 'batas_akhir' => $akhir, 'kini' => $kini];
    }

    /**
     * Menerima satu kiriman sebagai VERSI BARU. Berkasnya sudah tersimpan di volume (pemanggil);
     * baris dokumen, kiriman dan kiriman_berkas ditulis dalam satu transaksi, sesudah aturan
     * keadaan() ditanya lagi di dalamnya. Versi sebelumnya tidak disentuh.
     *
     * @param array<string, mixed>       $g      baris dari satu() dengan syarat TERLIHAT
     * @param list<array<string, mixed>> $berkas hasil Berkas\Unggah::terimaBanyak
     *
     * @return array{versi: int, terlambat: bool}|string hasilnya, atau 'tutup' / 'lewat'
     */
    public static function kirim(array $g, int $kelasId, string $userId, ?string $teks, ?string $tautan, array $berkas): array|string
    {
        $db = db_connect();
        for ($coba = 1; ; $coba++) {
            $db->transException(true)->transBegin();
            try {
                $k = self::keadaan((int) $g['id'], $kelasId, $userId);
                if ($k['keadaan'] === 'tutup' || $k['keadaan'] === 'lewat') {
                    $db->transRollback();

                    return $k['keadaan'];
                }
                $versi = 1 + (int) $db->query('SELECT COALESCE(MAX(versi), 0) AS v FROM kiriman WHERE tugas_id = ? AND user_id = ?', [$g['id'], $userId])->getRowArray()['v'];
                $db->query('INSERT INTO kiriman (tugas_id, class_id, user_id, versi, teks, tautan, terlambat, tenggat_berlaku, dikirim_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)', [
                    $g['id'], $kelasId, $userId, $versi, $teks, $tautan, $k['keadaan'] === 'terlambat' ? 1 : 0, $k['tenggat_berlaku'], $k['kini'],
                ]);
                $kirimanId = (int) $db->insertID();
                foreach (array_values($berkas) as $i => $b) {
                    $db->query('INSERT INTO dokumen (kunci, byte, sha256, nama_asli, tipe, course_id, academic_year_id, class_id, diunggah_oleh, diunggah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', [
                        $b['kunci'], $b['byte'], $b['sha256'], $b['nama_asli'], $b['tipe'], $g['course_id'], $g['academic_year_id'], $kelasId, $userId, $k['kini'],
                    ]);
                    $db->query('INSERT INTO kiriman_berkas (kiriman_id, urutan, dokumen_id) VALUES (?, ?, ?)', [$kirimanId, $i + 1, (int) $db->insertID()]);
                }
                $db->transCommit();
                Log::event('kiriman.diterima', ['user' => $userId, 'tugas' => (int) $g['id'], 'versi' => $versi, 'berkas' => count($berkas), 'terlambat' => $k['keadaan'] === 'terlambat']);

                return ['versi' => $versi, 'terlambat' => $k['keadaan'] === 'terlambat'];
            } catch (DatabaseException $e) {
                $db->transRollback();
                // Dua kiriman orang yang sama pada saat yang sama berebut nomor versi: yang kalah mencoba lagi.
                // transException(true) di atas yang membuat kueri gagal DI DALAM transaksi melempar galat:
                // tanpa itu CodeIgniter mengembalikan false dan kiriman yang kalah dilaporkan diterima.
                if ($coba >= 3 || (int) $e->getCode() !== 1062) {
                    throw $e;
                }
            } catch (\Throwable $e) {
                $db->transRollback();

                throw $e;
            }
        }
    }

    /**
     * Semua versi kiriman SATU mahasiswa untuk satu tugas, terbaru lebih dulu, dengan berkasnya.
     *
     * @return list<array<string, mixed>> tiap baris: versi, teks, tautan, terlambat, tenggat_berlaku, dikirim_pada, class_id, berkas (list)
     */
    public static function kirimanMilik(int $tugasId, string $userId): array
    {
        $db    = db_connect();
        $versi = $db->query('SELECT id, versi, class_id, teks, tautan, terlambat, tenggat_berlaku, dikirim_pada FROM kiriman WHERE tugas_id = ? AND user_id = ? ORDER BY versi DESC', [$tugasId, $userId])->getResultArray();
        if ($versi === []) {
            return [];
        }
        $berkas = [];
        foreach ($db->query('
            SELECT kb.kiriman_id, kb.urutan, d.tipe, d.byte, d.nama_asli, d.kunci, d.sha256
            FROM kiriman k JOIN kiriman_berkas kb ON kb.kiriman_id = k.id JOIN dokumen d ON d.id = kb.dokumen_id
            WHERE k.tugas_id = ? AND k.user_id = ? ORDER BY kb.kiriman_id, kb.urutan', [$tugasId, $userId])->getResultArray() as $b) {
            $berkas[(int) $b['kiriman_id']][] = $b;
        }
        foreach ($versi as &$v) {
            $v['berkas'] = $berkas[(int) $v['id']] ?? [];
        }

        return $versi;
    }

    /**
     * Untuk tiap mahasiswa $userIds: kiriman TERAKHIR-nya, nilainya dan perpanjangannya pada tugas itu.
     *
     * @param list<string> $userIds
     *
     * @return array<string, array{kiriman: array<string, mixed>|null, nilai: array<string, mixed>|null, perpanjangan: array<string, mixed>|null}>
     */
    public static function ringkasan(int $tugasId, array $userIds): array
    {
        $hasil = [];
        foreach ($userIds as $u) {
            $hasil[$u] = ['kiriman' => null, 'nilai' => null, 'perpanjangan' => null];
        }
        if ($userIds === []) {
            return $hasil;
        }
        $db    = db_connect();
        $tanda = implode(',', array_fill(0, count($userIds), '?'));
        foreach ($db->query("
            SELECT k.id, k.user_id, k.versi, k.class_id, k.teks, k.tautan, k.terlambat, k.dikirim_pada,
                   (SELECT COUNT(*) FROM kiriman_berkas kb WHERE kb.kiriman_id = k.id) AS jumlah_berkas
            FROM kiriman k
            WHERE k.tugas_id = ? AND k.user_id IN ({$tanda})
              AND k.versi = (SELECT MAX(kx.versi) FROM kiriman kx WHERE kx.tugas_id = k.tugas_id AND kx.user_id = k.user_id)", [$tugasId, ...$userIds])->getResultArray() as $b) {
            $hasil[(string) $b['user_id']]['kiriman'] = $b;
        }
        foreach ($db->query("
            SELECT n.user_id, n.skor, n.umpan_balik, n.versi_dinilai, n.dinilai_oleh, n.dinilai_pada, n.dokumen_id, d.nama_asli, d.tipe, d.byte, d.kunci
            FROM nilai n LEFT JOIN dokumen d ON d.id = n.dokumen_id
            WHERE n.tugas_id = ? AND n.user_id IN ({$tanda})", [$tugasId, ...$userIds])->getResultArray() as $b) {
            $hasil[(string) $b['user_id']]['nilai'] = $b;
        }
        foreach ($db->query("
            SELECT px.user_id, px.tenggat, px.alasan, px.dibuat_oleh, px.dibuat_pada FROM perpanjangan px
            WHERE px.tugas_id = ? AND px.user_id IN ({$tanda})
              AND px.id = (SELECT MAX(py.id) FROM perpanjangan py WHERE py.tugas_id = px.tugas_id AND py.user_id = px.user_id)", [$tugasId, ...$userIds])->getResultArray() as $b) {
            $hasil[(string) $b['user_id']]['perpanjangan'] = $b;
        }

        return $hasil;
    }

    /**
     * Orang yang punya kiriman atau nilai pada tugas itu DARI kelas ini tetapi tidak ada di
     * $aktif — mahasiswa yang sudah pindah kelas atau keluar dari roster. Kirimannya tetap ada
     * (SPEC-LOKAKELAS.md §18 butir 7).
     *
     * @param list<string> $aktif
     *
     * @return list<string>
     */
    public static function mantan(int $tugasId, int $kelasId, array $aktif): array
    {
        $baris = db_connect()->query('
            SELECT user_id FROM kiriman WHERE tugas_id = ? AND class_id = ?
            UNION SELECT user_id FROM nilai WHERE tugas_id = ? AND class_id = ?', [$tugasId, $kelasId, $tugasId, $kelasId])->getResultArray();

        return array_values(array_diff(array_map('strval', array_column($baris, 'user_id')), $aktif));
    }

    /**
     * Untuk tiap tugas, berapa dari mahasiswa $userIds yang sudah mengirim.
     *
     * @param list<int>    $tugasIds
     * @param list<string> $userIds
     *
     * @return array<int, int>
     */
    public static function hitungKiriman(array $tugasIds, array $userIds): array
    {
        if ($tugasIds === [] || $userIds === []) {
            return [];
        }
        $tt    = implode(',', array_fill(0, count($tugasIds), '?'));
        $tu    = implode(',', array_fill(0, count($userIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT tugas_id, COUNT(DISTINCT user_id) AS n FROM kiriman WHERE tugas_id IN ({$tt}) AND user_id IN ({$tu}) GROUP BY tugas_id", [...$tugasIds, ...$userIds])->getResultArray() as $b) {
            $hasil[(int) $b['tugas_id']] = (int) $b['n'];
        }

        return $hasil;
    }

    /**
     * Untuk halaman kelas mahasiswa: kiriman terakhir MILIKNYA per tugas.
     *
     * @param list<int> $tugasIds
     *
     * @return array<int, array<string, mixed>> id tugas => [versi, terlambat, dikirim_pada]
     */
    public static function kirimanSaya(array $tugasIds, string $userId): array
    {
        if ($tugasIds === []) {
            return [];
        }
        $tt    = implode(',', array_fill(0, count($tugasIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("
            SELECT k.tugas_id, k.versi, k.terlambat, k.dikirim_pada FROM kiriman k
            WHERE k.user_id = ? AND k.tugas_id IN ({$tt})
              AND k.versi = (SELECT MAX(kx.versi) FROM kiriman kx WHERE kx.tugas_id = k.tugas_id AND kx.user_id = k.user_id)", [$userId, ...$tugasIds])->getResultArray() as $b) {
            $hasil[(int) $b['tugas_id']] = $b;
        }

        return $hasil;
    }

    /**
     * Lencana di daftar kelas mahasiswa (SPEC-LOKAKELAS.md §9): berapa tugas yang terlihat bagi
     * kelas itu, BELUM dikirimnya, dan masih menerima kiriman darinya sekarang (tepat waktu atau
     * terlambat, perpanjangannya ikut dihitung). Tidak ada aturan baru di sini: yang terlihat
     * diputuskan daftar() dengan syarat TERLIHAT, dan yang masih diterima diputuskan keadaan().
     */
    public static function belumDikumpulkan(int $matkulId, int $tahunId, int $kelasId, string $userId): int
    {
        $ids = array_map(static fn (array $g): int => (int) $g['id'], self::daftar($matkulId, $tahunId, $kelasId, true));
        $ada = self::kirimanSaya($ids, $userId);
        $n   = 0;
        foreach ($ids as $id) {
            if (! isset($ada[$id]) && in_array(self::keadaan($id, $kelasId, $userId)['keadaan'], ['tepat', 'terlambat'], true)) {
                $n++;
            }
        }

        return $n;
    }

    /**
     * Nilai seorang mahasiswa SEPERTI YANG BOLEH DILIHATNYA: hanya bila nilai tugas itu sudah
     * dirilis untuk kelas $kelasId. Syaratnya ada di kueri.
     *
     * @return array<string, mixed>|null
     */
    public static function nilaiDirilis(int $tugasId, int $kelasId, string $userId): ?array
    {
        return db_connect()->query('
            SELECT n.skor, n.umpan_balik, n.versi_dinilai, n.dinilai_pada, n.dokumen_id, d.nama_asli, d.tipe, d.byte, d.kunci
            FROM nilai n
            JOIN tugas_kelas tk ON tk.tugas_id = n.tugas_id AND tk.class_id = ? AND tk.dirilis_pada IS NOT NULL
            LEFT JOIN dokumen d ON d.id = n.dokumen_id
            WHERE n.tugas_id = ? AND n.user_id = ?', [$kelasId, $tugasId, $userId])->getRowArray();
    }

    /**
     * Memberi atau mengubah nilai seorang mahasiswa. Nilai milik mahasiswa dan tugasnya, bukan
     * milik satu versi kiriman: boleh diberikan tanpa kiriman. Versi terakhir saat itu dicatat.
     * Mengubah nilai sesudah dirilis diperbolehkan; nilai lama dan baru masuk log audit.
     *
     * @param array<string, mixed>      $g
     * @param array<string, mixed>|null $berkas berkas umpan balik baru (hasil Unggah::terima); null = yang lama tetap
     *
     * @return bool false bila tidak ada yang berubah
     */
    public static function beriNilai(array $g, int $kelasId, string $userId, string $skor, string $umpanBalik, ?array $berkas): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama = $db->query('SELECT n.skor, n.umpan_balik, n.versi_dinilai, n.dokumen_id, d.nama_asli, d.sha256 FROM nilai n LEFT JOIN dokumen d ON d.id = n.dokumen_id WHERE n.tugas_id = ? AND n.user_id = ? FOR UPDATE', [$g['id'], $userId])->getRowArray();
            $v    = $db->query('SELECT MAX(versi) AS v FROM kiriman WHERE tugas_id = ? AND user_id = ?', [$g['id'], $userId])->getRowArray()['v'];
            $v    = $v === null ? null : (int) $v;
            $skor = number_format((float) $skor, 2, '.', '');
            if ($lama !== null && $berkas === null && (string) $lama['skor'] === $skor && (string) $lama['umpan_balik'] === $umpanBalik
                && ($lama['versi_dinilai'] === null ? null : (int) $lama['versi_dinilai']) === $v) {
                $db->transRollback();

                return false;
            }
            $kini      = Waktu::kini();
            $dokumenId = $lama['dokumen_id'] ?? null;
            if ($berkas !== null) {
                $db->query('INSERT INTO dokumen (kunci, byte, sha256, nama_asli, tipe, course_id, academic_year_id, class_id, diunggah_oleh, diunggah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', [
                    $berkas['kunci'], $berkas['byte'], $berkas['sha256'], $berkas['nama_asli'], $berkas['tipe'], $g['course_id'], $g['academic_year_id'], $kelasId, self::pelaku(), $kini,
                ]);
                $dokumenId = (int) $db->insertID();
            }
            $db->query('INSERT INTO nilai (tugas_id, user_id, class_id, skor, umpan_balik, dokumen_id, versi_dinilai, dinilai_oleh, dinilai_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON DUPLICATE KEY UPDATE class_id = VALUES(class_id), skor = VALUES(skor), umpan_balik = VALUES(umpan_balik), dokumen_id = VALUES(dokumen_id), versi_dinilai = VALUES(versi_dinilai), dinilai_oleh = VALUES(dinilai_oleh), dinilai_pada = VALUES(dinilai_pada)',
                [$g['id'], $userId, $kelasId, $skor, $umpanBalik, $dokumenId, $v, self::pelaku(), $kini]);
            $dirilis = $db->query('SELECT dirilis_pada FROM tugas_kelas WHERE tugas_id = ? AND class_id = ?', [$g['id'], $kelasId])->getRowArray()['dirilis_pada'] ?? null;
            Audit::catat($lama === null ? 'nilai.diberikan' : 'nilai.diubah', 'tugas', (int) $g['id'],
                $lama === null ? null : ['skor' => (string) $lama['skor'], 'umpan_balik' => $lama['umpan_balik'], 'versi_dinilai' => $lama['versi_dinilai'] === null ? null : (int) $lama['versi_dinilai'], 'berkas' => $lama['nama_asli'], 'berkas_sha256' => $lama['sha256']],
                ['mahasiswa' => $userId, 'skor' => $skor, 'skor_maks' => (int) $g['skor_maks'], 'umpan_balik' => $umpanBalik, 'versi_dinilai' => $v,
                    'berkas' => $berkas['nama_asli'] ?? ($lama['nama_asli'] ?? null), 'berkas_sha256' => $berkas['sha256'] ?? ($lama['sha256'] ?? null), 'sudah_dirilis' => $dirilis !== null],
                (int) $g['course_id'], (int) $g['academic_year_id'], $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Tugas tingkat mata kuliah yang ikut disalin dari tahun lain (SPEC-LOKAKELAS.md §5.3): yang bukan ARSIP.
     *
     * @return list<array<string, mixed>>
     */
    public static function untukDisalin(int $matkulId, int $tahunId): array
    {
        return array_values(array_filter(self::daftar($matkulId, $tahunId, null, false), static fn (array $g): bool => $g['status'] !== 'ARSIP'));
    }

    /**
     * Menyalin tugas tingkat mata kuliah dari tahun $asalId ke $tujuanId sebagai DRAF, TANPA waktu
     * untuk kelas mana pun. Kiriman, nilai, perpanjangan dan tugas tingkat kelas tidak ikut.
     * Dipanggil Struktur::salin DI DALAM transaksinya.
     *
     * @return list<array{judul: string, bentuk: string, pertemuan: int|null}> yang disalin, untuk baris audit
     */
    public static function salinTingkatMatkul(int $matkulId, int $asalId, int $tujuanId): array
    {
        $db      = db_connect();
        $kini    = Waktu::kini();
        $disalin = [];
        foreach (self::untukDisalin($matkulId, $asalId) as $g) {
            $nomor       = $g['pertemuan_nomor'] === null ? null : (int) $g['pertemuan_nomor'];
            $pertemuanId = $nomor === null ? null : self::pertemuanId($matkulId, $tujuanId, $nomor);
            $db->query('INSERT INTO tugas (course_id, academic_year_id, class_id, pertemuan_id, judul, petunjuk, mode, bentuk, tipe_boleh, maks_berkas, skor_maks, terima_terlambat, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, NULL, ?, ?, ?, ?, ?, ?, ?, ?, ?, \'DRAF\', ?, ?, ?, ?)', [
                $matkulId, $tujuanId, $pertemuanId, $g['judul'], $g['petunjuk'], $g['mode'], $g['bentuk'], $g['tipe_boleh'], $g['maks_berkas'], $g['skor_maks'], $g['terima_terlambat'],
                self::pelaku(), $kini, self::pelaku(), $kini,
            ]);
            $disalin[] = ['judul' => (string) $g['judul'], 'bentuk' => (string) $g['bentuk'], 'pertemuan' => $nomor];
        }

        return $disalin;
    }

    /**
     * Apakah mata kuliah-tahun itu sudah punya tugas (tingkat mana pun, status apa pun).
     */
    public static function ada(int $matkulId, int $tahunId): bool
    {
        return db_connect()->query('SELECT 1 FROM tugas WHERE course_id = ? AND academic_year_id = ? LIMIT 1', [$matkulId, $tahunId])->getRowArray() !== null;
    }

    /**
     * @param array<string, mixed> $g
     */
    private static function kelasDari(array $g): ?int
    {
        return $g['class_id'] === null ? null : (int) $g['class_id'];
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
