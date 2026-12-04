<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Log;
use Lokandita\Auth\Waktu;

/**
 * Set kelompok, kelompok dan keanggotaannya (SPEC-LOKAKELAS.md §8; KONTRAK.md §29).
 *
 * HAK AKSES TIDAK DIPUTUSKAN DI SINI, tetapi LINGKUP selalu ikut di kueri: setiap fungsi menerima
 * id kelas yang SUDAH dibaca pemanggil dari roster dengan syarat App\Policy\Akses, atau baris set
 * dari set() — set yang sudah lolos lingkup kelas itu. Daftar `$aktif` adalah mahasiswa AKTIF
 * kelas itu menurut roster pada permintaan ini: anggota yang sudah pindah kelas atau keluar dari
 * roster tetap tercatat sebagai riwayat, tetapi tidak dihitung dan tidak ditampilkan sebagai anggota.
 *
 * Setiap perubahan mengunci baris set (FOR UPDATE) lebih dulu. Karena itu batas ukuran kelompok
 * dan batas jumlah kelompok tidak bisa dilampaui oleh dua permintaan yang datang bersamaan.
 *
 * Keanggotaan adalah riwayat: keluar atau dipindah MENUTUP satu baris dan membuka baris baru.
 * Tidak ada yang ditimpa dan tidak ada yang dihapus.
 */
final class Kelompok
{
    public const NAMA_SET_MAKS = 100;

    public const NAMA_MAKS = 60;

    public const UKURAN_MAKS = 50;

    public const JUMLAH_MAKS = 200;

    private const PILIH_SET = '
        SELECT s.id, s.course_id, s.academic_year_id, s.class_id, s.nama, s.ukuran_min, s.ukuran_maks, s.kelompok_maks,
               s.daftar_tutup_pada, s.dibuat_oleh, s.dibuat_pada,
               (s.daftar_tutup_pada IS NOT NULL AND s.daftar_tutup_pada > UTC_TIMESTAMP()) AS terbuka,
               (SELECT COUNT(*) FROM kelompok kx WHERE kx.set_id = s.id) AS jumlah_kelompok
        FROM set_kelompok s';

    /**
     * Set kelompok satu kelas, urut dibuat.
     *
     * @return list<array<string, mixed>>
     */
    public static function daftarSet(int $kelasId): array
    {
        return db_connect()->query(self::PILIH_SET . ' WHERE s.class_id = ? ORDER BY s.id', [$kelasId])->getResultArray();
    }

    /**
     * @return array<string, mixed>|null null bila tidak ada atau bukan milik kelas itu
     */
    public static function set(int $id, int $kelasId): ?array
    {
        return db_connect()->query(self::PILIH_SET . ' WHERE s.id = ? AND s.class_id = ?', [$id, $kelasId])->getRowArray();
    }

    /**
     * Kelompok sebuah set, urut dibuat.
     *
     * @return list<array<string, mixed>> id, nama, ketua_user_id
     */
    public static function grup(int $setId): array
    {
        return db_connect()->query('SELECT id, nama, ketua_user_id, dibuat_oleh, dibuat_pada FROM kelompok WHERE set_id = ? ORDER BY id', [$setId])->getResultArray();
    }

    /**
     * Anggota sekarang tiap kelompok sebuah set: keanggotaan yang masih terbuka, dan hanya
     * mahasiswa yang masih AKTIF di kelasnya.
     *
     * @param list<string> $aktif
     *
     * @return array<int, list<string>> id kelompok => id mahasiswa (urut masuk)
     */
    public static function anggota(int $setId, array $aktif): array
    {
        $hasil = [];
        foreach (db_connect()->query('SELECT kelompok_id, user_id FROM anggota_kelompok WHERE set_id = ? AND keluar_pada IS NULL ORDER BY id', [$setId])->getResultArray() as $b) {
            if (in_array((string) $b['user_id'], $aktif, true)) {
                $hasil[(int) $b['kelompok_id']][] = (string) $b['user_id'];
            }
        }

        return $hasil;
    }

    /**
     * Kelompok seorang mahasiswa di sebuah set sekarang; null bila tidak berkelompok.
     */
    public static function milik(int $setId, string $userId): ?int
    {
        $b = db_connect()->query('SELECT kelompok_id FROM anggota_kelompok WHERE set_id = ? AND user_id = ? AND keluar_pada IS NULL', [$setId, $userId])->getRowArray();

        return $b === null ? null : (int) $b['kelompok_id'];
    }

    /**
     * Riwayat keanggotaan sebuah set, terbaru lebih dulu — untuk staf.
     *
     * @return list<array<string, mixed>>
     */
    public static function riwayat(int $setId): array
    {
        return db_connect()->query('
            SELECT a.user_id, a.masuk_pada, a.masuk_oleh, a.keluar_pada, a.keluar_oleh, k.nama
            FROM anggota_kelompok a JOIN kelompok k ON k.id = a.kelompok_id
            WHERE a.set_id = ? ORDER BY a.id DESC LIMIT 500', [$setId])->getResultArray();
    }

    /**
     * Set baru untuk satu kelas, tanpa kelompok dan dengan pendaftaran tertutup.
     *
     * @return int|null id set; null bila nama itu sudah dipakai di kelas ini atau mata kuliahnya belum disiapkan
     */
    public static function buatSet(int $matkulId, int $tahunId, int $kelasId, string $nama): ?int
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            if (Struktur::disiapkan($matkulId, $tahunId) === null
                || $db->query('SELECT 1 FROM set_kelompok WHERE class_id = ? AND nama = ? FOR UPDATE', [$kelasId, $nama])->getRowArray() !== null) {
                $db->transRollback();

                return null;
            }
            $kini = Waktu::kini();
            $db->query('INSERT INTO set_kelompok (course_id, academic_year_id, class_id, nama, dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', [$matkulId, $tahunId, $kelasId, $nama, self::pelaku(), $kini, self::pelaku(), $kini]);
            $id = (int) $db->insertID();
            Audit::catat('kelompok.set_dibuat', 'set_kelompok', $id, null, ['nama' => $nama], $matkulId, $tahunId, $kelasId);
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $id;
    }

    /**
     * Nama set.
     *
     * @param array<string, mixed> $set baris dari set()
     *
     * @return string 'berubah', 'sama' atau 'nama' (sudah dipakai set lain kelas itu)
     */
    public static function ubahSet(array $set, string $nama): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $nama): string {
            if ((string) $kini['nama'] === $nama) {
                return 'sama';
            }
            if ($db->query('SELECT 1 FROM set_kelompok WHERE class_id = ? AND nama = ? AND id <> ?', [$set['class_id'], $nama, $set['id']])->getRowArray() !== null) {
                return 'nama';
            }
            $db->query('UPDATE set_kelompok SET nama = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$nama, self::pelaku(), Waktu::kini(), $set['id']]);
            self::audit('kelompok.set_diubah', $set, ['nama' => $kini['nama']], ['nama' => $nama]);

            return 'berubah';
        });
    }

    /**
     * Membuka pendaftaran oleh mahasiswa sampai $tutupUtc, dengan batasnya; atau ($tutupUtc null)
     * menutupnya sekarang. Sesudah waktu tutup set terkunci dengan sendirinya — tidak ada yang
     * perlu bertindak.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'ok', 'waktuLampau', 'sudahTutup'
     */
    public static function pendaftaran(array $set, ?string $tutupUtc, ?int $min = null, ?int $maks = null, ?int $jumlah = null): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $tutupUtc, $min, $maks, $jumlah): string {
            $sekarang = (string) $kini['kini'];
            $sebelum  = ['ukuran_min' => $kini['ukuran_min'], 'ukuran_maks' => $kini['ukuran_maks'], 'kelompok_maks' => $kini['kelompok_maks'], 'daftar_tutup_pada' => $kini['daftar_tutup_pada']];
            if ($tutupUtc === null) {
                if ((int) $kini['terbuka'] !== 1) {
                    return 'sudahTutup';
                }
                $db->query('UPDATE set_kelompok SET daftar_tutup_pada = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$sekarang, self::pelaku(), $sekarang, $set['id']]);
                self::audit('kelompok.pendaftaran_ditutup', $set, $sebelum, ['daftar_tutup_pada' => $sekarang, 'nama' => $set['nama']]);

                return 'ok';
            }
            if ($tutupUtc <= $sekarang) {
                return 'waktuLampau';
            }
            $db->query('UPDATE set_kelompok SET ukuran_min = ?, ukuran_maks = ?, kelompok_maks = ?, daftar_tutup_pada = ?, diubah_oleh = ?, diubah_pada = ? WHERE id = ?', [$min, $maks, $jumlah, $tutupUtc, self::pelaku(), $sekarang, $set['id']]);
            self::audit('kelompok.pendaftaran_dibuka', $set, $sebelum, ['ukuran_min' => $min, 'ukuran_maks' => $maks, 'kelompok_maks' => $jumlah, 'daftar_tutup_pada' => $tutupUtc, 'nama' => $set['nama']]);

            return 'ok';
        });
    }

    /**
     * STAF: menambah $jumlah kelompok kosong bernama "Kelompok N" (N melanjutkan yang sudah ada).
     *
     * @param array<string, mixed> $set
     *
     * @return list<int> id kelompok yang dibuat
     */
    public static function tambahGrup(array $set, int $jumlah): array
    {
        return self::dalamSet($set, static function ($db) use ($set, $jumlah): array {
            $ids = self::grupBaru($db, (int) $set['id'], $jumlah);
            self::audit('kelompok.dibuat', $set, null, ['jumlah' => $jumlah, 'kelompok' => $ids, 'nama' => $set['nama']]);

            return $ids;
        });
    }

    /**
     * STAF: nama kelompok.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'berubah', 'sama', 'nama' (sudah dipakai di set ini) atau 'tidakAda'
     */
    public static function ubahGrup(array $set, int $grupId, string $nama): string
    {
        return self::dalamSet($set, static function ($db) use ($set, $grupId, $nama): string {
            $g = $db->query('SELECT nama FROM kelompok WHERE id = ? AND set_id = ?', [$grupId, $set['id']])->getRowArray();
            if ($g === null) {
                return 'tidakAda';
            }
            if ((string) $g['nama'] === $nama) {
                return 'sama';
            }
            if ($db->query('SELECT 1 FROM kelompok WHERE set_id = ? AND nama = ? AND id <> ?', [$set['id'], $nama, $grupId])->getRowArray() !== null) {
                return 'nama';
            }
            $db->query('UPDATE kelompok SET nama = ? WHERE id = ?', [$nama, $grupId]);
            self::audit('kelompok.diubah', $set, ['kelompok' => $grupId, 'nama' => $g['nama']], ['kelompok' => $grupId, 'nama' => $nama]);

            return 'berubah';
        });
    }

    /**
     * STAF: menempatkan seorang mahasiswa ke sebuah kelompok, memindahkannya, atau ($grupId null)
     * mengeluarkannya. Staf tidak terikat batas ukuran pendaftaran dan boleh kapan saja, juga
     * sesudah set terkunci.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'berubah', 'sama' atau 'tidakAda' (kelompok itu bukan milik set ini)
     */
    public static function tempatkan(array $set, string $userId, ?int $grupId): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $userId, $grupId): string {
            if ($grupId !== null && $db->query('SELECT 1 FROM kelompok WHERE id = ? AND set_id = ?', [$grupId, $set['id']])->getRowArray() === null) {
                return 'tidakAda';
            }
            $lama = self::pindah($db, (int) $set['id'], $userId, $grupId, (string) $kini['kini']);
            if ($lama === $grupId) {
                return 'sama';
            }
            self::audit('kelompok.anggota_dipindah', $set, ['mahasiswa' => $userId, 'kelompok' => $lama], ['mahasiswa' => $userId, 'kelompok' => $grupId, 'set' => $set['nama']]);

            return 'berubah';
        });
    }

    /**
     * STAF: ketua kelompok (label saja); $userId null = tanpa ketua.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'berubah', 'sama' atau 'tidakAda' (kelompok bukan milik set, atau orang itu bukan anggotanya)
     */
    public static function aturKetua(array $set, int $grupId, ?string $userId): string
    {
        return self::dalamSet($set, static function ($db) use ($set, $grupId, $userId): string {
            $hasil = self::ketua($db, (int) $set['id'], $grupId, $userId);
            if ($hasil === 'berubah') {
                self::audit('kelompok.ketua_diubah', $set, null, ['kelompok' => $grupId, 'ketua' => $userId]);
            }

            return $hasil;
        });
    }

    /**
     * STAF: membagi acak mahasiswa $aktif yang BELUM berkelompok.
     *
     *   baru  ke kelompok BARU berukuran $ukuran; sisanya disebar ke kelompok-kelompok itu, tidak
     *         dijadikan kelompok kecil tersendiri (10 orang, ukuran 3 -> 4, 3, 3);
     *   ada   ke kelompok yang SUDAH ada, tiap orang ke kelompok yang saat itu paling sedikit anggotanya.
     *
     * @param array<string, mixed> $set
     * @param list<string>         $aktif
     *
     * @return int|string jumlah mahasiswa yang ditempatkan; 'kosong' (semua sudah berkelompok) atau 'tanpaKelompok' (cara "ada" tanpa kelompok)
     */
    public static function acak(array $set, string $cara, int $ukuran, array $aktif): int|string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $cara, $ukuran, $aktif): int|string {
            $sudah = array_map('strval', array_column($db->query('SELECT user_id FROM anggota_kelompok WHERE set_id = ? AND keluar_pada IS NULL', [$set['id']])->getResultArray(), 'user_id'));
            $belum = array_values(array_diff($aktif, $sudah));
            if ($belum === []) {
                return 'kosong';
            }
            shuffle($belum);
            if ($cara === 'baru') {
                $ids = self::grupBaru($db, (int) $set['id'], max(1, intdiv(count($belum), $ukuran)));
                foreach ($belum as $i => $u) {
                    self::pindah($db, (int) $set['id'], $u, $ids[$i % count($ids)], (string) $kini['kini']);
                }
            } else {
                $isi = [];
                foreach ($db->query('SELECT k.id, (SELECT COUNT(*) FROM anggota_kelompok a WHERE a.kelompok_id = k.id AND a.keluar_pada IS NULL) AS n FROM kelompok k WHERE k.set_id = ? ORDER BY k.id', [$set['id']])->getResultArray() as $b) {
                    $isi[(int) $b['id']] = (int) $b['n'];
                }
                if ($isi === []) {
                    return 'tanpaKelompok';
                }
                foreach ($belum as $u) {
                    $tuju = (int) array_search(min($isi), $isi, true);
                    self::pindah($db, (int) $set['id'], $u, $tuju, (string) $kini['kini']);
                    $isi[$tuju]++;
                }
            }
            self::audit('kelompok.diacak', $set, null, ['cara' => $cara, 'ukuran' => $ukuran, 'mahasiswa' => count($belum), 'set' => $set['nama']]);

            return count($belum);
        });
    }

    /**
     * MAHASISWA, selama pendaftaran terbuka: membuat kelompok baru dan langsung menjadi anggotanya.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'ok', 'tutup', 'sudahBerkelompok', 'nama' (sudah dipakai) atau 'penuh' (jumlah kelompok sudah maksimum)
     */
    public static function buatSendiri(array $set, string $userId, string $nama): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $userId, $nama): string {
            if ((int) $kini['terbuka'] !== 1) {
                return 'tutup';
            }
            if (self::milik((int) $set['id'], $userId) !== null) {
                return 'sudahBerkelompok';
            }
            if ($kini['kelompok_maks'] !== null && (int) $db->query('SELECT COUNT(*) AS n FROM kelompok WHERE set_id = ?', [$set['id']])->getRowArray()['n'] >= (int) $kini['kelompok_maks']) {
                return 'penuh';
            }
            if ($db->query('SELECT 1 FROM kelompok WHERE set_id = ? AND nama = ?', [$set['id'], $nama])->getRowArray() !== null) {
                return 'nama';
            }
            $db->query('INSERT INTO kelompok (set_id, nama, dibuat_oleh, dibuat_pada) VALUES (?, ?, ?, ?)', [$set['id'], $nama, $userId, $kini['kini']]);
            $grupId = (int) $db->insertID();
            self::pindah($db, (int) $set['id'], $userId, $grupId, (string) $kini['kini']);
            Log::event('kelompok.dibuat_mahasiswa', ['user' => $userId, 'set' => (int) $set['id'], 'kelompok' => $grupId]);

            return 'ok';
        });
    }

    /**
     * MAHASISWA, selama pendaftaran terbuka: bergabung ke kelompok yang belum penuh. Jumlah
     * anggota dihitung di dalam transaksi yang mengunci set, dan hanya anggota yang masih AKTIF
     * di kelas yang dihitung.
     *
     * @param array<string, mixed> $set
     * @param list<string>         $aktif
     *
     * @return string 'ok', 'tutup', 'sudahBerkelompok', 'tidakAda' atau 'penuh'
     */
    public static function gabung(array $set, string $userId, int $grupId, array $aktif): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $userId, $grupId, $aktif): string {
            if ((int) $kini['terbuka'] !== 1) {
                return 'tutup';
            }
            if ($db->query('SELECT 1 FROM kelompok WHERE id = ? AND set_id = ?', [$grupId, $set['id']])->getRowArray() === null) {
                return 'tidakAda';
            }
            if (self::milik((int) $set['id'], $userId) !== null) {
                return 'sudahBerkelompok';
            }
            if ($kini['ukuran_maks'] !== null && count(self::anggota((int) $set['id'], $aktif)[$grupId] ?? []) >= (int) $kini['ukuran_maks']) {
                return 'penuh';
            }
            self::pindah($db, (int) $set['id'], $userId, $grupId, (string) $kini['kini']);
            Log::event('kelompok.bergabung', ['user' => $userId, 'set' => (int) $set['id'], 'kelompok' => $grupId]);

            return 'ok';
        });
    }

    /**
     * MAHASISWA, selama pendaftaran terbuka: keluar dari kelompoknya.
     *
     * @param array<string, mixed> $set
     *
     * @return string 'ok', 'tutup' atau 'tanpaKelompok'
     */
    public static function keluar(array $set, string $userId): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $userId): string {
            if ((int) $kini['terbuka'] !== 1) {
                return 'tutup';
            }
            if (self::pindah($db, (int) $set['id'], $userId, null, (string) $kini['kini']) === null) {
                return 'tanpaKelompok';
            }
            Log::event('kelompok.keluar', ['user' => $userId, 'set' => (int) $set['id']]);

            return 'ok';
        });
    }

    /**
     * MAHASISWA, selama pendaftaran terbuka: anggota memilih ketua kelompoknya sendiri ($ketua
     * null = tanpa ketua).
     *
     * @param array<string, mixed> $set
     *
     * @return string 'berubah', 'sama', 'tutup' atau 'tidakAda' (pemilih tidak berkelompok, atau calon bukan anggota kelompoknya)
     */
    public static function pilihKetua(array $set, string $userId, ?string $ketua): string
    {
        return self::dalamSet($set, static function ($db, array $kini) use ($set, $userId, $ketua): string {
            if ((int) $kini['terbuka'] !== 1) {
                return 'tutup';
            }
            $grupId = self::milik((int) $set['id'], $userId);

            return $grupId === null ? 'tidakAda' : self::ketua($db, (int) $set['id'], $grupId, $ketua);
        });
    }

    /**
     * Menjalankan $kerja di dalam satu transaksi yang lebih dulu MENGUNCI baris set. $kerja
     * menerima koneksi dan keadaan set saat itu (dengan `terbuka` dan `kini` dari jam MySQL).
     * Hasil berupa kata penolakan ('sama', 'tutup', 'penuh', …) membatalkan transaksinya.
     *
     * @param array<string, mixed> $set
     */
    private static function dalamSet(array $set, callable $kerja): mixed
    {
        $db = db_connect();
        $db->transException(true)->transBegin();
        try {
            $kini = $db->query('SELECT nama, ukuran_min, ukuran_maks, kelompok_maks, daftar_tutup_pada, UTC_TIMESTAMP() AS kini,
                (daftar_tutup_pada IS NOT NULL AND daftar_tutup_pada > UTC_TIMESTAMP()) AS terbuka FROM set_kelompok WHERE id = ? FOR UPDATE', [$set['id']])->getRowArray();
            $hasil = $kerja($db, $kini);
            if (is_string($hasil) && ! in_array($hasil, ['ok', 'berubah'], true)) {
                $db->transRollback();
            } else {
                $db->transCommit();
            }
        } catch (\Throwable $e) {
            $db->transRollback();

            throw $e;
        }

        return $hasil;
    }

    /**
     * Menutup keanggotaan terbuka $userId di set itu (bila ada) dan membuka yang baru di $grupId
     * (bila bukan null). Ketua yang keluar dari kelompoknya berhenti menjadi ketua.
     *
     * @return int|null kelompok SEBELUMNYA (null = tidak berkelompok); bila sama dengan $grupId tidak ada yang ditulis
     */
    private static function pindah($db, int $setId, string $userId, ?int $grupId, string $kini): ?int
    {
        $lama   = $db->query('SELECT id, kelompok_id FROM anggota_kelompok WHERE set_id = ? AND user_id = ? AND keluar_pada IS NULL FOR UPDATE', [$setId, $userId])->getRowArray();
        $lamaId = $lama === null ? null : (int) $lama['kelompok_id'];
        if ($lamaId === $grupId) {
            return $lamaId;
        }
        $oleh = self::pelaku();
        if ($lama !== null) {
            $db->query('UPDATE anggota_kelompok SET keluar_pada = ?, keluar_oleh = ? WHERE id = ?', [$kini, $oleh, $lama['id']]);
            $db->query('UPDATE kelompok SET ketua_user_id = NULL WHERE id = ? AND ketua_user_id = ?', [$lamaId, $userId]);
        }
        if ($grupId !== null) {
            $db->query('INSERT INTO anggota_kelompok (set_id, kelompok_id, user_id, masuk_pada, masuk_oleh) VALUES (?, ?, ?, ?, ?)', [$setId, $grupId, $userId, $kini, $oleh]);
        }

        return $lamaId;
    }

    private static function ketua($db, int $setId, int $grupId, ?string $userId): string
    {
        $g = $db->query('SELECT ketua_user_id FROM kelompok WHERE id = ? AND set_id = ?', [$grupId, $setId])->getRowArray();
        if ($g === null || ($userId !== null && $db->query('SELECT 1 FROM anggota_kelompok WHERE kelompok_id = ? AND user_id = ? AND keluar_pada IS NULL', [$grupId, $userId])->getRowArray() === null)) {
            return 'tidakAda';
        }
        if ($g['ketua_user_id'] === $userId) {
            return 'sama';
        }
        $db->query('UPDATE kelompok SET ketua_user_id = ? WHERE id = ?', [$userId, $grupId]);

        return 'berubah';
    }

    /**
     * $jumlah kelompok kosong "Kelompok N", N melanjutkan angka terbesar yang sudah dipakai nama seperti itu.
     *
     * @return list<int>
     */
    private static function grupBaru($db, int $setId, int $jumlah): array
    {
        $nama = array_map('strval', array_column($db->query('SELECT nama FROM kelompok WHERE set_id = ?', [$setId])->getResultArray(), 'nama'));
        $n    = 0;
        foreach ($nama as $x) {
            if (preg_match('/^Kelompok (\d+)$/', $x, $m) === 1) {
                $n = max($n, (int) $m[1]);
            }
        }
        $ids = [];
        for ($i = 0; $i < $jumlah; $i++) {
            $db->query('INSERT INTO kelompok (set_id, nama, dibuat_oleh, dibuat_pada) VALUES (?, ?, ?, ?)', [$setId, 'Kelompok ' . (++$n), self::pelaku(), Waktu::kini()]);
            $ids[] = (int) $db->insertID();
        }

        return $ids;
    }

    /**
     * @param array<string, mixed>      $set
     * @param array<string, mixed>|null $sebelum
     * @param array<string, mixed>|null $sesudah
     */
    private static function audit(string $aksi, array $set, ?array $sebelum, ?array $sesudah): void
    {
        Audit::catat($aksi, 'set_kelompok', (int) $set['id'], $sebelum, $sesudah, (int) $set['course_id'], (int) $set['academic_year_id'], (int) $set['class_id']);
    }

    private static function pelaku(): string
    {
        return Current::identity()?->userId ?? throw new \LogicException('Perubahan tanpa pelaku: rute ini tidak dipasangi filter masuk.');
    }
}
