<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Waktu;

/**
 * Pengumuman LokaKelas (SPEC-LOKAKELAS.md §9; KONTRAK.md §28): judul dan isi Markdown, dengan
 * lampiran opsional. Sasarannya:
 *
 *   class_id NULL                 semua kelas mata kuliah itu pada tahun itu (tingkat mata kuliah);
 *   class_id diisi                satu kelas;
 *   class_id dan pertemuan_id     satu pertemuan kelas itu.
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI, tetapi LINGKUP selalu ikut di kueri: setiap fungsi menerima
 * id mata kuliah, tahun dan kelas yang SUDAH dibaca pemanggil dari roster dengan syarat
 * App\Policy\Akses, dan tidak ada fungsi yang mengambil pengumuman atau lampiran hanya
 * berdasarkan id-nya. Pengumuman di luar lingkup itu tidak pernah terbaca.
 *
 * Lingkup:
 *   $kelasId === null  hanya pengumuman tingkat mata kuliah dari mata kuliah-tahun itu;
 *   $kelasId diisi     pengumuman tingkat mata kuliah itu DAN pengumuman milik kelas itu.
 *
 * Mahasiswa hanya pernah dilayani dengan $hanyaTerlihat = true: syarat TERLIHAT ada di kueri —
 * di daftar, di halaman, di lampiran, di lencana dan di hitungan.
 */
final class Pengumuman
{
    public const JUDUL_MAKS = 190;

    /** Lampiran yang terpasang pada satu pengumuman, paling banyak. */
    public const LAMPIRAN_MAKS = 5;

    /** Pengumuman yang disematkan, paling banyak: per kelas, dan per mata kuliah-tahun. */
    public const SEMAT_MAKS = 3;

    /**
     * Satu-satunya aturan "terlihat oleh mahasiswa": sudah terbit, dan waktu terbitnya sudah tiba
     * menurut jam SERVER (MySQL). Draf, arsip dan yang terjadwal tetapi belum waktunya tidak lolos.
     */
    public const TERLIHAT = "n.status = 'TERBIT' AND n.terbit_pada <= UTC_TIMESTAMP()";

    private const PILIH = '
        SELECT n.id, n.course_id, n.academic_year_id, n.class_id, n.pertemuan_id, n.judul, n.isi,
               n.status, n.terbit_pada, n.disematkan, n.disunting_pada, n.dibuat_oleh, n.dibuat_pada, n.diubah_pada,
               (n.status = \'TERBIT\' AND n.terbit_pada > UTC_TIMESTAMP()) AS terjadwal,
               p.nomor AS pertemuan_nomor,
               (SELECT COUNT(*) FROM pengumuman_lampiran lx WHERE lx.pengumuman_id = n.id AND lx.dilepas_pada IS NULL) AS jumlah_lampiran
        FROM pengumuman n
        LEFT JOIN pertemuan p ON p.id = n.pertemuan_id';

    /**
     * @return array{0: string, 1: list<int>}
     */
    private static function lingkup(int $matkulId, int $tahunId, ?int $kelasId): array
    {
        return $kelasId === null
            ? ['n.course_id = ? AND n.academic_year_id = ? AND n.class_id IS NULL', [$matkulId, $tahunId]]
            : ['n.course_id = ? AND n.academic_year_id = ? AND (n.class_id IS NULL OR n.class_id = ?)', [$matkulId, $tahunId, $kelasId]];
    }

    /**
     * Pengumuman dalam lingkup: yang disematkan lebih dulu, lalu yang terbaru; arsip di akhir.
     *
     * @return list<array<string, mixed>>
     */
    public static function daftar(int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE {$di}{$terlihat}
            ORDER BY (n.status = 'ARSIP'), n.disematkan DESC, COALESCE(n.terbit_pada, n.dibuat_pada) DESC, n.id DESC", $ikat)->getResultArray();
    }

    /**
     * Satu pengumuman dalam lingkup.
     *
     * @return array<string, mixed>|null null bila tidak ada, di luar lingkup, atau (untuk mahasiswa) tidak terlihat
     */
    public static function satu(int $id, int $matkulId, int $tahunId, ?int $kelasId, bool $hanyaTerlihat): ?array
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);
        $terlihat    = $hanyaTerlihat ? ' AND ' . self::TERLIHAT : '';

        return db_connect()->query(self::PILIH . " WHERE n.id = ? AND {$di}{$terlihat}", [$id, ...$ikat])->getRowArray();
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
     * Membuat pengumuman baru sebagai DRAF, dengan paling banyak satu lampiran pertama.
     *
     * @param int|null                  $nomor  nomor pertemuan (1–16) — hanya untuk pengumuman kelas; null = seluruh kelas
     * @param array<string, mixed>|null $berkas hasil Berkas\Unggah::terima
     *
     * @return int|null id pengumuman; null bila mata kuliah belum disiapkan pada tahun itu, nomor
     *                  pertemuannya tidak ada, atau pertemuan diminta untuk pengumuman tingkat mata kuliah
     */
    public static function buat(int $matkulId, int $tahunId, ?int $kelasId, string $judul, string $isi, ?int $nomor, ?array $berkas): ?int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $pertemuanId = null;
            if (Struktur::disiapkan($matkulId, $tahunId) === null || ($nomor !== null && ($kelasId === null || ($pertemuanId = self::pertemuanId($matkulId, $tahunId, $nomor)) === null))) {
                $db->transRollback();

                return null;
            }
            $kini = Waktu::kini();
            $db->query('INSERT INTO pengumuman (course_id, academic_year_id, class_id, pertemuan_id, judul, isi, status, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, \'DRAF\', ?, ?, ?, ?)', [
                $matkulId, $tahunId, $kelasId, $pertemuanId, $judul, $isi, self::pelaku(), $kini, self::pelaku(), $kini,
            ]);
            $id = (int) $db->insertID();
            Audit::catat('pengumuman.dibuat', 'pengumuman', $id, null, [
                'judul' => $judul, 'isi' => $isi, 'sasaran' => self::sasaran($kelasId, $nomor), 'pertemuan' => $nomor,
            ], $matkulId, $tahunId, $kelasId);
            if ($berkas !== null) {
                self::tulisLampiran($id, 1, $berkas, $matkulId, $tahunId, $kelasId);
            }
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $id;
    }

    /**
     * Mengubah judul, isi dan — untuk pengumuman kelas — pertemuannya. Teks sebelumnya masuk ke
     * baris audit (SPEC-LOKAKELAS.md §9). Bila pengumumannya sedang terlihat mahasiswa dan judul
     * atau isinya berubah, `disunting_pada` diisi: mahasiswa melihat tanda "diubah". Catatan baca
     * tidak disentuh — suntingan tidak membuat pengumuman menjadi belum dibaca lagi.
     *
     * @param array<string, mixed> $n baris dari satu()
     *
     * @return bool|null true = berubah, false = isinya sudah sama, null = nomor pertemuan tidak berlaku
     */
    public static function ubah(array $n, string $judul, string $isi, ?int $nomor): ?bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $pertemuanId = null;
            if ($nomor !== null && ($n['class_id'] === null || ($pertemuanId = self::pertemuanId((int) $n['course_id'], (int) $n['academic_year_id'], $nomor)) === null)) {
                $db->transRollback();

                return null;
            }
            $lama = $db->query('SELECT n.judul, n.isi, p.nomor, (' . self::TERLIHAT . ') AS tampil FROM pengumuman n LEFT JOIN pertemuan p ON p.id = n.pertemuan_id WHERE n.id = ? FOR UPDATE', [$n['id']])->getRowArray();
            $sebelum = ['judul' => $lama['judul'], 'isi' => $lama['isi'], 'pertemuan' => $lama['nomor'] === null ? null : (int) $lama['nomor']];
            $sesudah = ['judul' => $judul, 'isi' => $isi, 'pertemuan' => $nomor];
            if ($sebelum === $sesudah) {
                $db->transRollback();

                return false;
            }
            $kini   = Waktu::kini();
            $tampil = (int) $lama['tampil'] === 1;
            $teks   = $sebelum['judul'] !== $judul || $sebelum['isi'] !== $isi;
            $db->query('UPDATE pengumuman SET judul = ?, isi = ?, pertemuan_id = ?, disunting_pada = IF(?, ?, disunting_pada), diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [
                $judul, $isi, $pertemuanId, $tampil && $teks ? 1 : 0, $kini, self::pelaku(), $kini, $n['id'],
            ]);
            Audit::catat('pengumuman.diubah', 'pengumuman', (int) $n['id'], $sebelum, $sesudah + ['sudah_tampil' => $tampil], (int) $n['course_id'], (int) $n['academic_year_id'], self::kelasDari($n));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * Perubahan status, jadwal terbit dan sematan. Tidak ada penghapusan: yang dibuang dari
     * tampilan menjadi ARSIP.
     *
     *   terbitkan    DRAF, atau terjadwal yang belum tiba -> TERBIT sekarang
     *   jadwalkan    DRAF -> TERBIT pada $waktuUtc; terjadwal yang belum tiba -> waktunya diganti
     *   tarik        TERBIT (sudah tampil atau terjadwal) -> DRAF
     *   arsipkan     DRAF atau TERBIT -> ARSIP; sematannya dilepas
     *   pulihkan     ARSIP -> DRAF
     *   sematkan     bukan ARSIP dan belum disematkan -> disematkan; paling banyak SEMAT_MAKS per
     *                kelas (pengumuman kelas) dan per mata kuliah-tahun (pengumuman mata kuliah)
     *   lepas_semat  disematkan -> tidak
     *
     * @param array<string, mixed> $n        baris dari satu()
     * @param string|null          $waktuUtc 'Y-m-d H:i:s' UTC, hanya untuk jadwalkan
     *
     * @return string|null null = berhasil; atau kode penolakan: 'tindakan' (tidak berlaku pada
     *                     keadaan sekarang), 'waktuLampau', 'sudahTampil', 'sematPenuh'
     */
    public static function ubahStatus(array $n, string $tindakan, ?string $waktuUtc = null): ?string
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $lama  = $db->query('SELECT status, terbit_pada, disematkan, (terbit_pada > UTC_TIMESTAMP()) AS nanti, UTC_TIMESTAMP() AS kini FROM pengumuman WHERE id = ? FOR UPDATE', [$n['id']])->getRowArray();
            $s     = (string) $lama['status'];
            $nanti = $s === 'TERBIT' && (int) $lama['nanti'] === 1;
            $kini  = (string) $lama['kini'];
            $semat = (int) $lama['disematkan'];
            $tetap = [$s, $lama['terbit_pada']];
            [$aksi, $status, $terbit, $sematBaru, $tolak] = match ($tindakan) {
                'terbitkan' => ['pengumuman.diterbitkan', 'TERBIT', $kini, $semat, $s === 'DRAF' || $nanti ? null : 'tindakan'],
                'jadwalkan' => [$nanti ? 'pengumuman.jadwal_diubah' : 'pengumuman.dijadwalkan', 'TERBIT', $waktuUtc, $semat,
                    $s === 'TERBIT' && ! $nanti ? 'sudahTampil' : ($s !== 'DRAF' && ! $nanti ? 'tindakan' : ($waktuUtc === null || $waktuUtc <= $kini ? 'waktuLampau' : null))],
                'tarik'       => ['pengumuman.ditarik', 'DRAF', null, $semat, $s === 'TERBIT' ? null : 'tindakan'],
                'arsipkan'    => ['pengumuman.diarsipkan', 'ARSIP', null, 0, $s === 'ARSIP' ? 'tindakan' : null],
                'pulihkan'    => ['pengumuman.dipulihkan', 'DRAF', null, 0, $s === 'ARSIP' ? null : 'tindakan'],
                'sematkan'    => ['pengumuman.disematkan', $tetap[0], $tetap[1], 1, $s === 'ARSIP' || $semat === 1 ? 'tindakan' : null],
                'lepas_semat' => ['pengumuman.semat_dilepas', $tetap[0], $tetap[1], 0, $semat === 1 ? null : 'tindakan'],
                default       => ['', '', null, 0, 'tindakan'],
            };
            if ($tolak === null && $tindakan === 'sematkan') {
                // Baris-baris yang sudah disematkan dalam sasaran yang sama dikunci, supaya dua
                // permintaan bersamaan tidak sama-sama mengisi tempat terakhir.
                $sudah = $n['class_id'] === null
                    ? $db->query("SELECT id FROM pengumuman WHERE course_id = ? AND academic_year_id = ? AND class_id IS NULL AND disematkan = 1 AND status <> 'ARSIP' FOR UPDATE", [$n['course_id'], $n['academic_year_id']])
                    : $db->query("SELECT id FROM pengumuman WHERE class_id = ? AND disematkan = 1 AND status <> 'ARSIP' FOR UPDATE", [$n['class_id']]);
                if (count($sudah->getResultArray()) >= self::SEMAT_MAKS) {
                    $tolak = 'sematPenuh';
                }
            }
            if ($tolak !== null) {
                $db->transRollback();

                return $tolak;
            }
            $db->query('UPDATE pengumuman SET status = ?, terbit_pada = ?, disematkan = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$status, $terbit, $sematBaru, self::pelaku(), Waktu::kini(), $n['id']]);
            Audit::catat($aksi, 'pengumuman', (int) $n['id'],
                ['status' => $s, 'terbit_pada' => $lama['terbit_pada'], 'disematkan' => $semat === 1],
                ['status' => $status, 'terbit_pada' => $terbit, 'disematkan' => $sematBaru === 1, 'judul' => $n['judul']],
                (int) $n['course_id'], (int) $n['academic_year_id'], self::kelasDari($n));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return null;
    }

    /**
     * Lampiran satu pengumuman (yang SUDAH dibaca lewat satu()), urut nomor.
     *
     * @param bool $denganDilepas true (staf): termasuk yang sudah dilepas; false: hanya yang terpasang
     *
     * @return list<array<string, mixed>>
     */
    public static function lampiran(int $pengumumanId, bool $denganDilepas): array
    {
        $syarat = $denganDilepas ? '' : ' AND l.dilepas_pada IS NULL';

        return db_connect()->query("
            SELECT l.nomor, l.dibuat_oleh, l.dibuat_pada, l.dilepas_pada, d.tipe, d.byte, d.nama_asli, d.kunci, d.sha256
            FROM pengumuman_lampiran l JOIN dokumen d ON d.id = l.dokumen_id
            WHERE l.pengumuman_id = ?{$syarat} ORDER BY l.nomor", [$pengumumanId])->getResultArray();
    }

    /**
     * Menambah satu lampiran. Berkasnya sudah tersimpan di volume (pemanggil).
     *
     * @param array<string, mixed> $n      baris dari satu()
     * @param array<string, mixed> $berkas hasil Berkas\Unggah::terima
     *
     * @return int|null nomor lampiran yang baru; null bila sudah LAMPIRAN_MAKS lampiran terpasang
     */
    public static function tambahLampiran(array $n, array $berkas): ?int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $db->query('SELECT id FROM pengumuman WHERE id = ? FOR UPDATE', [$n['id']]);
            $ada = $db->query('SELECT COALESCE(MAX(nomor), 0) AS akhir, COALESCE(SUM(dilepas_pada IS NULL), 0) AS terpasang FROM pengumuman_lampiran WHERE pengumuman_id = ?', [$n['id']])->getRowArray();
            if ((int) $ada['terpasang'] >= self::LAMPIRAN_MAKS) {
                $db->transRollback();

                return null;
            }
            $nomor = (int) $ada['akhir'] + 1;
            self::tulisLampiran((int) $n['id'], $nomor, $berkas, (int) $n['course_id'], (int) $n['academic_year_id'], self::kelasDari($n));
            $db->query('UPDATE pengumuman SET diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [self::pelaku(), Waktu::kini(), $n['id']]);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $nomor;
    }

    /**
     * Baris dokumen dan baris lampiran, dengan baris auditnya. Dipanggil di dalam transaksi pemanggil.
     *
     * @param array<string, mixed> $berkas
     */
    private static function tulisLampiran(int $pengumumanId, int $nomor, array $berkas, int $matkulId, int $tahunId, ?int $kelasId): void
    {
        $db   = db_connect();
        $kini = Waktu::kini();
        $db->query('INSERT INTO dokumen (kunci, byte, sha256, nama_asli, tipe, course_id, academic_year_id, class_id, diunggah_oleh, diunggah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', [
            $berkas['kunci'], $berkas['byte'], $berkas['sha256'], $berkas['nama_asli'], $berkas['tipe'], $matkulId, $tahunId, $kelasId, self::pelaku(), $kini,
        ]);
        $db->query('INSERT INTO pengumuman_lampiran (pengumuman_id, nomor, dokumen_id, dibuat_oleh, dibuat_pada) VALUES (?, ?, ?, ?, ?)', [$pengumumanId, $nomor, (int) $db->insertID(), self::pelaku(), $kini]);
        Audit::catat('pengumuman.lampiran_ditambah', 'pengumuman', $pengumumanId, null, [
            'nomor' => $nomor, 'nama' => $berkas['nama_asli'], 'tipe' => $berkas['tipe'], 'byte' => (int) $berkas['byte'], 'sha256' => $berkas['sha256'],
        ], $matkulId, $tahunId, $kelasId);
    }

    /**
     * Melepas satu lampiran: ia tidak tampil lagi bagi mahasiswa. Baris dan berkasnya TETAP ada —
     * tidak ada yang dihapus.
     *
     * @param array<string, mixed> $n baris dari satu()
     *
     * @return bool false bila nomor itu tidak ada pada pengumuman ini atau sudah dilepas
     */
    public static function lepasLampiran(array $n, int $nomor): bool
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $l = $db->query('
                SELECT l.id, d.nama_asli, d.tipe, d.byte, d.sha256 FROM pengumuman_lampiran l JOIN dokumen d ON d.id = l.dokumen_id
                WHERE l.pengumuman_id = ? AND l.nomor = ? AND l.dilepas_pada IS NULL FOR UPDATE', [$n['id'], $nomor])->getRowArray();
            if ($l === null) {
                $db->transRollback();

                return false;
            }
            $kini = Waktu::kini();
            $db->query('UPDATE pengumuman_lampiran SET dilepas_oleh = ?, dilepas_pada = ? WHERE id = ?', [self::pelaku(), $kini, $l['id']]);
            $db->query('UPDATE pengumuman SET diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [self::pelaku(), $kini, $n['id']]);
            Audit::catat('pengumuman.lampiran_dilepas', 'pengumuman', (int) $n['id'],
                ['nomor' => $nomor, 'nama' => $l['nama_asli'], 'tipe' => $l['tipe'], 'byte' => (int) $l['byte'], 'sha256' => $l['sha256']], ['nomor' => $nomor, 'dilepas' => true],
                (int) $n['course_id'], (int) $n['academic_year_id'], self::kelasDari($n));
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return true;
    }

    /**
     * "Dibaca" (SPEC-LOKAKELAS.md §9): mahasiswa $userId, sebagai mahasiswa kelas $kelasId, membuka
     * pengumuman itu sekarang. Hanya pembukaan PERTAMA yang tercatat; baris tidak pernah ditimpa.
     */
    public static function catatBaca(int $pengumumanId, string $userId, int $kelasId): void
    {
        db_connect()->query('INSERT IGNORE INTO pengumuman_baca (pengumuman_id, user_id, class_id, dibaca_pada) VALUES (?, ?, ?, UTC_TIMESTAMP())', [$pengumumanId, $userId, $kelasId]);
    }

    /**
     * Dari mahasiswa $userIds (mahasiswa AKTIF sebuah kelas, dibaca pemanggil dari roster), siapa
     * yang sudah membaca pengumuman itu.
     *
     * @param list<string> $userIds
     *
     * @return array<string, string> id pengguna => waktu baca pertama (UTC)
     */
    public static function pembaca(int $pengumumanId, array $userIds): array
    {
        if ($userIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($userIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT user_id, dibaca_pada FROM pengumuman_baca WHERE pengumuman_id = ? AND user_id IN ({$tanda})", [$pengumumanId, ...$userIds])->getResultArray() as $b) {
            $hasil[(string) $b['user_id']] = (string) $b['dibaca_pada'];
        }

        return $hasil;
    }

    /**
     * Untuk tiap pengumuman, berapa dari mahasiswa $userIds yang sudah membacanya ("X dari Y").
     *
     * @param list<int>    $ids
     * @param list<string> $userIds
     *
     * @return array<int, int> id pengumuman => jumlah
     */
    public static function hitungDibaca(array $ids, array $userIds): array
    {
        if ($ids === [] || $userIds === []) {
            return [];
        }
        $ti    = implode(',', array_fill(0, count($ids), '?'));
        $tu    = implode(',', array_fill(0, count($userIds), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT pengumuman_id, COUNT(*) AS n FROM pengumuman_baca WHERE pengumuman_id IN ({$ti}) AND user_id IN ({$tu}) GROUP BY pengumuman_id", [...$ids, ...$userIds])->getResultArray() as $b) {
            $hasil[(int) $b['pengumuman_id']] = (int) $b['n'];
        }

        return $hasil;
    }

    /**
     * Dari pengumuman $ids (yang SUDAH dibaca lewat daftar()), mana yang sudah dibaca pengguna ini.
     *
     * @param list<int> $ids
     *
     * @return array<int, true>
     */
    public static function sudahDibaca(array $ids, string $userId): array
    {
        if ($ids === []) {
            return [];
        }
        $ti    = implode(',', array_fill(0, count($ids), '?'));
        $hasil = [];
        foreach (db_connect()->query("SELECT pengumuman_id FROM pengumuman_baca WHERE user_id = ? AND pengumuman_id IN ({$ti})", [$userId, ...$ids])->getResultArray() as $b) {
            $hasil[(int) $b['pengumuman_id']] = true;
        }

        return $hasil;
    }

    /**
     * Lencana (SPEC-LOKAKELAS.md §9): berapa pengumuman yang TERLIHAT bagi mahasiswa kelas itu dan
     * belum dibacanya. Lingkup dan syarat TERLIHAT sama dengan daftar(): pengumuman kelas lain,
     * draf, arsip dan yang belum waktunya tidak pernah terhitung.
     */
    public static function belumDibaca(int $matkulId, int $tahunId, int $kelasId, string $userId): int
    {
        [$di, $ikat] = self::lingkup($matkulId, $tahunId, $kelasId);

        return (int) db_connect()->query('
            SELECT COUNT(*) AS n FROM pengumuman n
            WHERE ' . $di . ' AND ' . self::TERLIHAT . '
              AND NOT EXISTS (SELECT 1 FROM pengumuman_baca b WHERE b.pengumuman_id = n.id AND b.user_id = ?)', [...$ikat, $userId])->getRowArray()['n'];
    }

    /**
     * Kata untuk sasaran di baris audit dan ekspor.
     */
    public static function sasaran(?int $kelasId, ?int $nomor): string
    {
        return $kelasId === null ? 'mata_kuliah' : ($nomor === null ? 'kelas' : 'pertemuan');
    }

    /**
     * @param array<string, mixed> $n
     */
    private static function kelasDari(array $n): ?int
    {
        return $n['class_id'] === null ? null : (int) $n['class_id'];
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
