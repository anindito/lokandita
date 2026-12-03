<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Waktu;

/**
 * Materi LokaKelas (SPEC-LOKAKELAS.md §6; KONTRAK.md §26): berkas, tautan atau teks, pada tingkat
 * mata kuliah (class_id NULL — berlaku untuk semua kelas mata kuliah itu pada tahun itu) atau
 * tingkat kelas, menempel ke satu pertemuan atau umum.
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI, tetapi LINGKUP selalu ikut di kueri: setiap fungsi menerima
 * id mata kuliah, tahun dan kelas yang SUDAH dibaca pemanggil dari roster dengan syarat
 * App\Policy\Akses, dan tidak ada fungsi yang mengambil materi, versi atau dokumen hanya
 * berdasarkan id-nya. Materi di luar lingkup itu tidak pernah terbaca.
 *
 * Lingkup:
 *   $kelasId === null  hanya materi tingkat mata kuliah dari mata kuliah-tahun itu (halaman mata kuliah);
 *   $kelasId diisi     materi tingkat mata kuliah itu DAN materi milik kelas itu (halaman kelas).
 *
 * Mahasiswa hanya pernah dilayani dengan $hanyaTerlihat = true: syarat TERLIHAT ada di kueri.
 */
final class Materi
{
    public const JENIS = ['BERKAS', 'TAUTAN', 'TEKS'];

    public const JUDUL_MAKS = 190;

    public const TAUTAN_MAKS = 2000;

    /**
     * Satu-satunya aturan "terlihat oleh mahasiswa": sudah terbit, dan waktu terbitnya sudah tiba
     * menurut jam SERVER (MySQL). Draf, arsip dan materi terjadwal yang belum waktunya tidak lolos.
     */
    public const TERLIHAT = "m.status = 'TERBIT' AND m.terbit_pada <= UTC_TIMESTAMP()";

    private const PILIH = '
        SELECT m.id, m.course_id, m.academic_year_id, m.class_id, m.pertemuan_id, m.jenis, m.judul, m.tautan, m.teks,
               m.status, m.terbit_pada, m.dibuat_oleh, m.dibuat_pada, m.diubah_pada,
               (m.status = \'TERBIT\' AND m.terbit_pada > UTC_TIMESTAMP()) AS terjadwal,
               p.nomor AS pertemuan_nomor,
               v.versi, d.tipe, d.byte, d.nama_asli, d.kunci, d.sha256
        FROM materi m
        LEFT JOIN pertemuan p ON p.id = m.pertemuan_id
        LEFT JOIN materi_versi v ON v.materi_id = m.id
             AND v.versi = (SELECT MAX(vx.versi) FROM materi_versi vx WHERE vx.materi_id = m.id)
        LEFT JOIN dokumen d ON d.id = v.dokumen_id';

    /**
     * @return array{0: string, 1: list<int>}
     */
    private static function lingkup(int $matkulId, int $tahunId, ?int $kelasId): array
    {
        return $kelasId === null
            ? ['m.course_id = ? AND m.academic_year_id = ? AND m.class_id IS NULL', [$matkulId, $tahunId]]
            : ['m.course_id = ? AND m.academic_year_id = ? AND (m.class_id IS NULL OR m.class_id = ?)', [$matkulId, $tahunId, $kelasId]];
    }

    /**
     * Materi dalam lingkup, urut pertemuan (yang umum di akhir) lalu urutan dibuat.
     *
     * @return list<array<string, mixed>>
     */
    public static function daftar(int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE {$di}{$terlihat} ORDER BY (p.nomor IS NULL), p.nomor, m.id", $ikat)->getResultArray();
    }

    /**
     * Satu materi dalam lingkup.
     *
     * @return array<string, mixed>|null null bila tidak ada, di luar lingkup, atau (untuk mahasiswa) tidak terlihat
     */
    public static function satu(int $id, int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): ?array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE m.id = ? AND {$di}{$terlihat}", [$id, ...$ikat])->getRowArray();
    }

    /**
     * Semua versi berkas satu materi (yang SUDAH dibaca lewat satu()), terbaru lebih dulu.
     *
     * @return list<array<string, mixed>>
     */
    public static function versi(int $materiId): array
    {
        return db_connect()->query('
            SELECT v.versi, v.dibuat_oleh, v.dibuat_pada, d.tipe, d.byte, d.nama_asli, d.kunci, d.sha256
            FROM materi_versi v JOIN dokumen d ON d.id = v.dokumen_id
            WHERE v.materi_id = ? ORDER BY v.versi DESC', [$materiId])->getResultArray();
    }

    /**
     * Tautan yang boleh disimpan (SPEC-LOKAKELAS.md §6, §17 butir 9): skema persis https, ada host,
     * tanpa nama pengguna atau kata sandi di dalamnya, tanpa spasi atau karakter kendali. Dengan
     * begitu javascript:, data:, http: dan skema lain tidak pernah tersimpan.
     */
    public static function tautanSah(string $tautan): bool
    {
        if ($tautan === '' || strlen($tautan) > self::TAUTAN_MAKS || preg_match('/[\x00-\x20\x7F"<>\\\\^`{|}]/', $tautan) === 1) {
            return false;
        }
        if (preg_match('#^https://#i', $tautan) !== 1) {
            return false;
        }
        $u = parse_url($tautan);

        return is_array($u) && strtolower((string) ($u['scheme'] ?? '')) === 'https' && ($u['host'] ?? '') !== ''
            && ! isset($u['user']) && ! isset($u['pass']);
    }

    /**
     * id pertemuan bernomor $nomor pada mata kuliah-tahun itu; null bila tidak ada.
     */
    private static function pertemuanId(int $matkulId, int $tahunId, int $nomor): ?int
    {
        $p = db_connect()->query('SELECT id FROM pertemuan WHERE course_id = ? AND academic_year_id = ? AND nomor = ?', [$matkulId, $tahunId, $nomor])->getRowArray();

        return $p === null ? null : (int) $p['id'];
    }

    /**
     * Membuat materi baru sebagai DRAF.
     *
     * @param int|null                  $nomor  nomor pertemuan (1–16), null = umum
     * @param array<string, mixed>|null $berkas hasil Berkas\Unggah::terima, untuk jenis BERKAS
     *
     * @return int|null id materi; null bila mata kuliah belum disiapkan pada tahun itu atau nomor pertemuannya tidak ada
     */
    public static function buat(int $matkulId, int $tahunId, ?int $kelasId, string $jenis, string $judul, ?int $nomor, ?string $tautan, ?string $teks, ?array $berkas): ?int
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
            $db->query('INSERT INTO materi (course_id, academic_year_id, class_id, pertemuan_id, jenis, judul, tautan, teks, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, \'DRAF\', ?, ?, ?, ?)', [
                $matkulId, $tahunId, $kelasId, $pertemuanId, $jenis, $judul, $jenis === 'TAUTAN' ? $tautan : null, $jenis === 'TEKS' ? $teks : null,
                self::pelaku(), $kini, self::pelaku(), $kini,
            ]);
            $id = (int) $db->insertID();
            Audit::catat('materi.dibuat', 'materi', $id, null, [
                'jenis' => $jenis, 'judul' => $judul, 'tingkat' => $kelasId === null ? 'mata_kuliah' : 'kelas', 'pertemuan' => $nomor,
                'tautan' => $jenis === 'TAUTAN' ? $tautan : null, 'teks' => $jenis === 'TEKS' ? $teks : null,
            ], $matkulId, $tahunId, $kelasId);
            if ($jenis === 'BERKAS' && $berkas !== null) {
                self::tulisVersi($id, 1, $berkas, null, $matkulId, $tahunId, $kelasId);
            }
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $id;
    }

    /**
     * Mengubah judul, pertemuan, dan tautan atau teks sebuah materi. Jenisnya tidak bisa diubah.
     *
     * @param array<string, mixed> $m baris dari satu()
     *
     * @return bool|null true = berubah, false = isinya sudah sama, null = nomor pertemuan tidak ada
     */
    public static function ubah(array $m, string $judul, ?int $nomor, ?string $tautan, ?string $teks): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $pertemuanId = null;
            if ($nomor !== null && ($pertemuanId = self::pertemuanId((int) $m['course_id'], (int) $m['academic_year_id'], $nomor)) === null) {
                $db->transRollback();

                return null;
            }
            $lama    = $db->query('SELECT m.judul, m.tautan, m.teks, p.nomor FROM materi m LEFT JOIN pertemuan p ON p.id = m.pertemuan_id WHERE m.id = ? FOR UPDATE', [$m['id']])->getRowArray();
            $sebelum = ['judul' => $lama['judul'], 'pertemuan' => $lama['nomor'] === null ? null : (int) $lama['nomor'], 'tautan' => $lama['tautan'], 'teks' => $lama['teks']];
            $sesudah = ['judul' => $judul, 'pertemuan' => $nomor, 'tautan' => $m['jenis'] === 'TAUTAN' ? $tautan : null, 'teks' => $m['jenis'] === 'TEKS' ? $teks : null];
            if ($sebelum === $sesudah) {
                $db->transRollback();

                return false;
            }
            $db->query('UPDATE materi SET judul = ?, pertemuan_id = ?, tautan = ?, teks = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$judul, $pertemuanId, $sesudah['tautan'], $sesudah['teks'], self::pelaku(), Waktu::kini(), $m['id']]);
            Audit::catat('materi.diubah', 'materi', (int) $m['id'], $sebelum, $sesudah, (int) $m['course_id'], (int) $m['academic_year_id'], self::kelasDari($m));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Mengganti berkas: versi baru ditambahkan, versi lama TETAP ada. Mahasiswa sejak saat itu
     * mendapat versi baru.
     *
     * @param array<string, mixed> $m      baris dari satu(), jenis BERKAS
     * @param array<string, mixed> $berkas hasil Berkas\Unggah::terima
     *
     * @return int nomor versi yang baru
     */
    public static function tambahVersi(array $m, array $berkas): int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $db->query('SELECT id FROM materi WHERE id = ? FOR UPDATE', [$m['id']]);
            $lama = $db->query('SELECT v.versi, d.nama_asli, d.tipe, d.byte, d.sha256 FROM materi_versi v JOIN dokumen d ON d.id = v.dokumen_id WHERE v.materi_id = ? ORDER BY v.versi DESC LIMIT 1', [$m['id']])->getRowArray();
            $baru = $lama === null ? 1 : (int) $lama['versi'] + 1;
            self::tulisVersi((int) $m['id'], $baru, $berkas, $lama === null ? null : ['versi' => (int) $lama['versi'], 'nama' => $lama['nama_asli'], 'tipe' => $lama['tipe'], 'byte' => (int) $lama['byte'], 'sha256' => $lama['sha256']], (int) $m['course_id'], (int) $m['academic_year_id'], self::kelasDari($m));
            $db->query('UPDATE materi SET diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [self::pelaku(), Waktu::kini(), $m['id']]);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $baru;
    }

    /**
     * Baris dokumen dan baris versi, dengan baris auditnya. Dipanggil di dalam transaksi pemanggil.
     *
     * @param array<string, mixed>      $berkas
     * @param array<string, mixed>|null $sebelum versi yang digantikan
     */
    private static function tulisVersi(int $materiId, int $versi, array $berkas, ?array $sebelum, int $matkulId, int $tahunId, ?int $kelasId): void
    {
        $db   = db_connect();
        $kini = Waktu::kini();
        $db->query('INSERT INTO dokumen (kunci, byte, sha256, nama_asli, tipe, course_id, academic_year_id, class_id, diunggah_oleh, diunggah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', [
            $berkas['kunci'], $berkas['byte'], $berkas['sha256'], $berkas['nama_asli'], $berkas['tipe'], $matkulId, $tahunId, $kelasId, self::pelaku(), $kini,
        ]);
        $db->query('INSERT INTO materi_versi (materi_id, versi, dokumen_id, dibuat_oleh, dibuat_pada) VALUES (?, ?, ?, ?, ?)', [$materiId, $versi, (int) $db->insertID(), self::pelaku(), $kini]);
        Audit::catat('materi.versi_diunggah', 'materi', $materiId, $sebelum, [
            'versi' => $versi, 'nama' => $berkas['nama_asli'], 'tipe' => $berkas['tipe'], 'byte' => (int) $berkas['byte'], 'sha256' => $berkas['sha256'],
        ], $matkulId, $tahunId, $kelasId);
    }

    /**
     * Perubahan status dan jadwal terbit (SPEC-LOKAKELAS.md §6). Tidak ada penghapusan: yang
     * dibuang dari tampilan menjadi ARSIP.
     *
     *   terbitkan  DRAF, atau terjadwal yang belum tiba -> TERBIT sekarang
     *   jadwalkan  DRAF -> TERBIT pada $waktuUtc; terjadwal yang belum tiba -> waktunya diganti
     *   tarik      TERBIT (sudah tampil atau terjadwal) -> DRAF
     *   arsipkan   DRAF atau TERBIT -> ARSIP
     *   pulihkan   ARSIP -> DRAF
     *
     * @param array<string, mixed> $m        baris dari satu()
     * @param string|null          $waktuUtc 'Y-m-d H:i:s' UTC, hanya untuk jadwalkan
     *
     * @return string|null null = berhasil; atau kode penolakan: 'tindakan' (tidak berlaku pada
     *                     status sekarang), 'waktuLampau', 'sudahTampil' (menjadwalkan yang sudah tampil)
     */
    public static function ubahStatus(array $m, string $tindakan, ?string $waktuUtc = null): ?string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama = $db->query('SELECT status, terbit_pada, (terbit_pada > UTC_TIMESTAMP()) AS nanti, UTC_TIMESTAMP() AS kini FROM materi WHERE id = ? FOR UPDATE', [$m['id']])->getRowArray();
            $s    = (string) $lama['status'];
            $nanti = $s === 'TERBIT' && (int) $lama['nanti'] === 1;
            $kini  = (string) $lama['kini'];
            [$aksi, $status, $terbit, $tolak] = match ($tindakan) {
                'terbitkan' => ['materi.diterbitkan', 'TERBIT', $kini, $s === 'DRAF' || $nanti ? null : 'tindakan'],
                'jadwalkan' => [$nanti ? 'materi.jadwal_diubah' : 'materi.dijadwalkan', 'TERBIT', $waktuUtc,
                    $s === 'TERBIT' && ! $nanti ? 'sudahTampil' : ($s !== 'DRAF' && ! $nanti ? 'tindakan' : ($waktuUtc === null || $waktuUtc <= $kini ? 'waktuLampau' : null))],
                'tarik'     => ['materi.ditarik', 'DRAF', null, $s === 'TERBIT' ? null : 'tindakan'],
                'arsipkan'  => ['materi.diarsipkan', 'ARSIP', null, $s === 'ARSIP' ? 'tindakan' : null],
                'pulihkan'  => ['materi.dipulihkan', 'DRAF', null, $s === 'ARSIP' ? null : 'tindakan'],
                default     => ['', '', null, 'tindakan'],
            };
            if ($tolak !== null) {
                $db->transRollback();

                return $tolak;
            }
            $db->query('UPDATE materi SET status = ?, terbit_pada = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$status, $terbit, self::pelaku(), Waktu::kini(), $m['id']]);
            Audit::catat($aksi, 'materi', (int) $m['id'], ['status' => $s, 'terbit_pada' => $lama['terbit_pada']], ['status' => $status, 'terbit_pada' => $terbit, 'judul' => $m['judul']], (int) $m['course_id'], (int) $m['academic_year_id'], self::kelasDari($m));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return null;
    }

    /**
     * Jejak akses (SPEC-LOKAKELAS.md §6): mahasiswa $userId, sebagai mahasiswa kelas $kelasId,
     * membuka atau mengunduh materi itu sekarang. Waktu pertama tidak pernah ditimpa.
     */
    public static function catatAkses(int $materiId, string $userId, int $kelasId): void
    {
        db_connect()->query('
            INSERT INTO akses_materi (materi_id, user_id, class_id, pertama_dibuka, terakhir_dibuka)
            VALUES (?, ?, ?, UTC_TIMESTAMP(), UTC_TIMESTAMP())
            ON DUPLICATE KEY UPDATE terakhir_dibuka = UTC_TIMESTAMP(), class_id = VALUES(class_id)', [$materiId, $userId, $kelasId]);
    }

    /**
     * Dari mahasiswa $userIds (mahasiswa AKTIF sebuah kelas, dibaca pemanggil dari roster), siapa
     * yang sudah membuka materi itu.
     *
     * @param list<string> $userIds
     *
     * @return array<string, array{pertama: string, terakhir: string}> id pengguna => waktu (UTC)
     */
    public static function jejak(int $materiId, array $userIds): array
    {
        if ($userIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($userIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT user_id, pertama_dibuka, terakhir_dibuka FROM akses_materi WHERE materi_id = ? AND user_id IN ({$tanda})", [$materiId, ...$userIds])->getResultArray() as $b) {
            $hasil[(string) $b['user_id']] = ['pertama' => (string) $b['pertama_dibuka'], 'terakhir' => (string) $b['terakhir_dibuka']];
        }

        return $hasil;
    }

    /**
     * Untuk tiap materi, berapa dari mahasiswa $userIds yang sudah membukanya ("X dari Y").
     *
     * @param list<int>    $materiIds
     * @param list<string> $userIds
     *
     * @return array<int, int> id materi => jumlah
     */
    public static function hitungDibuka(array $materiIds, array $userIds): array
    {
        if ($materiIds === [] || $userIds === []) {
            return [];
        }
        $tm    = implode(',', array_fill(0, count($materiIds), '?'));
        $tu    = implode(',', array_fill(0, count($userIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT materi_id, COUNT(*) AS n FROM akses_materi WHERE materi_id IN ({$tm}) AND user_id IN ({$tu}) GROUP BY materi_id", [...$materiIds, ...$userIds])->getResultArray() as $b) {
            $hasil[(int) $b['materi_id']] = (int) $b['n'];
        }

        return $hasil;
    }

    /**
     * Materi tingkat mata kuliah yang ikut disalin dari tahun lain (SPEC-LOKAKELAS.md §5.3): yang
     * bukan ARSIP, dengan versi berkasnya yang sekarang.
     *
     * @return list<array<string, mixed>>
     */
    public static function untukDisalin(int $matkulId, int $tahunId): array
    {
        return array_values(array_filter(self::daftar($matkulId, $tahunId, null, false), static fn (array $m): bool => $m['status'] !== 'ARSIP'));
    }

    /**
     * Menyalin materi tingkat mata kuliah dari tahun $asalId ke $tujuanId sebagai DRAF. Berkasnya
     * tidak digandakan: versi 1 salinan menunjuk DOKUMEN YANG SAMA. Tanggal terbit, materi tingkat
     * kelas, versi lama dan jejak akses tidak ikut. Dipanggil Struktur::salin DI DALAM transaksinya.
     *
     * @return list<array{judul: string, jenis: string, pertemuan: int|null}> yang disalin, untuk baris audit
     */
    public static function salinTingkatMatkul(int $matkulId, int $asalId, int $tujuanId): array
    {
        $db      = db_connect();
        $kini    = Waktu::kini();
        $disalin = [];
        foreach (self::untukDisalin($matkulId, $asalId) as $m) {
            $nomor       = $m['pertemuan_nomor'] === null ? null : (int) $m['pertemuan_nomor'];
            $pertemuanId = $nomor === null ? null : self::pertemuanId($matkulId, $tujuanId, $nomor);
            $db->query('INSERT INTO materi (course_id, academic_year_id, class_id, pertemuan_id, jenis, judul, tautan, teks, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, NULL, ?, ?, ?, ?, ?, \'DRAF\', ?, ?, ?, ?)', [
                $matkulId, $tujuanId, $pertemuanId, $m['jenis'], $m['judul'], $m['tautan'], $m['teks'], self::pelaku(), $kini, self::pelaku(), $kini,
            ]);
            $baru = (int) $db->insertID();
            if ($m['jenis'] === 'BERKAS' && $m['versi'] !== null) {
                $db->query('INSERT INTO materi_versi (materi_id, versi, dokumen_id, dibuat_oleh, dibuat_pada) SELECT ?, 1, v.dokumen_id, ?, ? FROM materi_versi v WHERE v.materi_id = ? AND v.versi = ?', [$baru, self::pelaku(), $kini, $m['id'], $m['versi']]);
            }
            $disalin[] = ['judul' => (string) $m['judul'], 'jenis' => (string) $m['jenis'], 'pertemuan' => $nomor];
        }

        return $disalin;
    }

    /**
     * Apakah mata kuliah-tahun itu sudah punya materi (tingkat mana pun, status apa pun).
     */
    public static function ada(int $matkulId, int $tahunId): bool
    {
        return db_connect()->query('SELECT 1 FROM materi WHERE course_id = ? AND academic_year_id = ? LIMIT 1', [$matkulId, $tahunId])->getRowArray() !== null;
    }

    /**
     * @param array<string, mixed> $m
     */
    private static function kelasDari(array $m): ?int
    {
        return $m['class_id'] === null ? null : (int) $m['class_id'];
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
