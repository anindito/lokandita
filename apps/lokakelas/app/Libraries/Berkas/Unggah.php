<?php

declare(strict_types=1);

namespace App\Libraries\Berkas;

use Lokandita\Auth\Log;

/**
 * Satu berkas unggahan menjadi satu berkas di volume (SPEC-LOKAKELAS.md §11, KONTRAK.md §26).
 *
 * Urutannya: galat PHP dan ukuran -> tipe dari ISI -> gambar ditulis ulang -> Penyimpanan.
 * Yang dikembalikan belum menjadi baris `dokumen`: pemanggil menulis barisnya dalam transaksi
 * yang sama dengan materinya. Bila transaksi itu gagal, berkasnya tertinggal tanpa baris (berkas
 * tidak pernah dihapus) dan dicatat sebagai `berkas.yatim`.
 */
final class Unggah
{
    /** Batas materi (SPEC-LOKAKELAS.md §6): 50 MB per berkas. */
    public const MAKS_MATERI = 50 * 1024 * 1024;

    /** Paling banyak sekian unggahan per pengguna per jendela (SPEC-LOKAKELAS.md §14). */
    public const LAJU_MAKS = 60;

    public const LAJU_DETIK = 600;

    /** Batas kiriman dan berkas umpan balik (SPEC-LOKAKELAS.md §7): 20 MB per berkas. */
    public const MAKS_KIRIMAN = 20 * 1024 * 1024;

    /**
     * Apakah permintaan ini membawa berkas di medan $medan (berhasil ATAU gagal diunggah).
     */
    public static function ada(string $medan): bool
    {
        return isset($_FILES[$medan]) && is_array($_FILES[$medan]) && ! is_array($_FILES[$medan]['error'] ?? [])
            && (int) ($_FILES[$medan]['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE;
    }

    /**
     * Berapa berkas yang dibawa permintaan ini di medan `$medan[]` (berhasil atau gagal diunggah).
     */
    public static function jumlah(string $medan): int
    {
        $galat = $_FILES[$medan]['error'] ?? null;

        return is_array($galat) ? count(array_filter($galat, static fn ($g): bool => (int) $g !== UPLOAD_ERR_NO_FILE)) : 0;
    }

    /**
     * Satu berkas di medan $medan.
     *
     * @param list<string>|null $tipeBoleh daftar putih tipe (kunci Jenis::TIPE); null = semua yang dikenal
     *
     * @return array{kunci: string, byte: int, sha256: string, tipe: string, nama_asli: string}|string
     *         data berkas yang sudah tersimpan, atau kode galat: kosong, terlalu_besar, gagal,
     *         office_lama, makro, gif, tidak_dikenal, tipe_tidak_boleh, terlalu_banyak_piksel, tidak_terbaca
     */
    public static function terima(string $medan, int $maks = self::MAKS_MATERI, ?array $tipeBoleh = null): array|string
    {
        if (! self::ada($medan)) {
            return 'kosong';
        }
        $tipe = self::periksa($_FILES[$medan], $maks, $tipeBoleh);

        return $tipe[0] === '!' ? substr($tipe, 1) : self::simpan($_FILES[$medan], $tipe, $maks);
    }

    /**
     * Beberapa berkas di medan `$medan[]` (kiriman tugas). SEMUA berkas diperiksa lebih dulu —
     * ukuran dan tipe dari isinya — dan baru sesudah semuanya lolos ada yang disimpan: satu berkas
     * yang ditolak menolak seluruh kiriman, tanpa meninggalkan berkas di volume.
     *
     * @param list<string>|null $tipeBoleh
     *
     * @return list<array{kunci: string, byte: int, sha256: string, tipe: string, nama_asli: string}>|array{0: string, 1: string}
     *         berkas-berkas yang sudah tersimpan (kosong bila tidak ada yang dikirim), atau
     *         [kode galat, nama berkas yang ditolak]; kode tambahan: terlalu_banyak
     */
    public static function terimaBanyak(string $medan, int $maks, int $palingBanyak, ?array $tipeBoleh = null): array
    {
        $f = $_FILES[$medan] ?? null;
        if (! is_array($f) || ! is_array($f['error'] ?? null)) {
            return [];
        }
        $daftar = [];
        foreach ($f['error'] as $i => $galat) {
            if ((int) $galat === UPLOAD_ERR_NO_FILE) {
                continue;
            }
            $daftar[] = ['name' => $f['name'][$i] ?? '', 'tmp_name' => $f['tmp_name'][$i] ?? '', 'error' => $galat];
        }
        if (count($daftar) > $palingBanyak) {
            return ['terlalu_banyak', ''];
        }
        $tipe = [];
        foreach ($daftar as $i => $satu) {
            $tipe[$i] = self::periksa($satu, $maks, $tipeBoleh);
            if ($tipe[$i][0] === '!') {
                return [substr($tipe[$i], 1), self::namaAsli((string) $satu['name'])];
            }
        }
        $hasil = [];
        foreach ($daftar as $i => $satu) {
            $simpan = self::simpan($satu, $tipe[$i], $maks);
            if (is_string($simpan)) {
                foreach ($hasil as $yatim) {
                    Log::event('berkas.yatim', ['kunci' => $yatim['kunci'], 'byte' => $yatim['byte']]);
                }

                return [$simpan, self::namaAsli((string) $satu['name'])];
            }
            $hasil[] = $simpan;
        }

        return $hasil;
    }

    /**
     * Galat PHP, ukuran dan tipe dari ISI satu berkas unggahan. Tidak menyimpan apa pun.
     *
     * @param array<string, mixed> $f         satu entri $_FILES (name, tmp_name, error)
     * @param list<string>|null    $tipeBoleh
     *
     * @return string tipe (kunci Jenis::TIPE), atau kode galat berawalan "!"
     */
    private static function periksa(array $f, int $maks, ?array $tipeBoleh): string
    {
        $galat = (int) $f['error'];
        if ($galat === UPLOAD_ERR_INI_SIZE || $galat === UPLOAD_ERR_FORM_SIZE) {
            return '!terlalu_besar';
        }
        $sumber = (string) ($f['tmp_name'] ?? '');
        if ($galat !== UPLOAD_ERR_OK || $sumber === '' || ! is_uploaded_file($sumber)) {
            Log::event('unggah.gagal', ['php_error' => $galat]);

            return '!gagal';
        }
        $byte = (int) @filesize($sumber);
        if ($byte === 0) {
            return '!kosong';
        }
        if ($byte > $maks) {
            return '!terlalu_besar';
        }
        $tipe = Jenis::dari($sumber);
        if ($tipe[0] !== '!' && $tipeBoleh !== null && ! in_array($tipe, $tipeBoleh, true)) {
            return '!tipe_tidak_boleh';
        }

        return $tipe;
    }

    /**
     * Menyimpan satu berkas yang sudah lolos periksa(): gambar ditulis ulang, lalu Penyimpanan.
     *
     * @param array<string, mixed> $f
     *
     * @return array{kunci: string, byte: int, sha256: string, tipe: string, nama_asli: string}|string
     */
    private static function simpan(array $f, string $tipe, int $maks): array|string
    {
        $sumber = (string) $f['tmp_name'];
        $hasil  = null;
        try {
            if (in_array($tipe, Jenis::GAMBAR, true)) {
                $hasil = Gambar::tulisUlang($sumber, $tipe);
                if ($hasil[0] === '!') {
                    $kode  = substr($hasil, 1);
                    $hasil = null;

                    return $kode;
                }
                if ((int) filesize($hasil) > $maks) {
                    return 'terlalu_besar';
                }
                $sumber = $hasil;
            }
            $simpan = (new Penyimpanan())->simpan($sumber);
        } finally {
            if ($hasil !== null) {
                @unlink($hasil);
            }
        }

        return $simpan + ['tipe' => $tipe, 'nama_asli' => self::namaAsli((string) ($f['name'] ?? ''))];
    }

    /**
     * Nama asli hanya disimpan sebagai TEKS untuk ditampilkan dan untuk nama unduhan; tidak
     * pernah menjadi jalur di disk. Dibuang: jalur direktori, karakter kendali, dan kelebihan panjang.
     */
    public static function namaAsli(string $nama): string
    {
        $nama = str_replace('\\', '/', $nama);
        $nama = (string) preg_replace('/[\x00-\x1F\x7F]/u', '', mb_scrub(basename($nama), 'UTF-8'));
        $nama = trim($nama);

        return $nama === '' ? 'berkas' : mb_substr($nama, 0, 200);
    }

    /**
     * Nama berkas untuk Content-Disposition: batang nama asli, dengan akhiran yang SELALU berasal
     * dari tipe hasil pemeriksaan isi — "catatan.html" yang isinya PDF diunduh sebagai "catatan.pdf".
     */
    public static function namaUnduh(string $namaAsli, string $tipe): string
    {
        $batang = pathinfo($namaAsli, PATHINFO_FILENAME);
        $batang = trim((string) preg_replace('/[\/\\\\:*?"<>|\x00-\x1F\x7F]+/u', '_', $batang), " .\t");

        return ($batang === '' ? 'berkas' : mb_substr($batang, 0, 150)) . '.' . Jenis::TIPE[$tipe][1];
    }

    /** Ukuran untuk dibaca: "850 KB", "12.4 MB". */
    public static function ukuran(int $byte): string
    {
        return $byte < 1024 * 1024 ? max(1, (int) round($byte / 1024)) . ' KB' : number_format($byte / (1024 * 1024), 1, '.', '') . ' MB';
    }

    /**
     * Batas laju unggah per pengguna. Bila Redis tidak terjangkau unggahan diizinkan dan
     * kegagalannya dicatat: dosen tidak boleh terhalang mengunggah materi karena cache mati.
     */
    public static function bolehSekarang(string $userId): bool
    {
        try {
            $r     = self::redis();
            $kunci = 'unggah:' . $userId;
            $n     = (int) $r->incr($kunci);
            if ($n === 1) {
                $r->expire($kunci, self::LAJU_DETIK);
            }

            return $n <= self::LAJU_MAKS;
        } catch (\Throwable $e) {
            Log::event('unggah.laju_tidak_tersedia', ['user' => $userId, 'error' => $e::class]);

            return true;
        }
    }

    public static function redis(): \Redis
    {
        $u = parse_url((string) getenv('REDIS_URL'));
        $r = new \Redis();
        $r->connect((string) $u['host'], (int) ($u['port'] ?? 6379), 2.0);
        if (($u['pass'] ?? '') !== '') {
            $r->auth($u['pass']);
        }
        $r->select((int) ltrim((string) ($u['path'] ?? '/0'), '/'));

        return $r;
    }
}
