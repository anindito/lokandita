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

    /**
     * Apakah permintaan ini membawa berkas di medan $medan (berhasil ATAU gagal diunggah).
     */
    public static function ada(string $medan): bool
    {
        return isset($_FILES[$medan]) && is_array($_FILES[$medan]) && ! is_array($_FILES[$medan]['error'] ?? [])
            && (int) ($_FILES[$medan]['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE;
    }

    /**
     * @return array{kunci: string, byte: int, sha256: string, tipe: string, nama_asli: string}|string
     *         data berkas yang sudah tersimpan, atau kode galat: kosong, terlalu_besar, gagal,
     *         office_lama, makro, gif, tidak_dikenal, terlalu_banyak_piksel, tidak_terbaca
     */
    public static function terima(string $medan, int $maks = self::MAKS_MATERI): array|string
    {
        if (! self::ada($medan)) {
            return 'kosong';
        }
        $f     = $_FILES[$medan];
        $galat = (int) $f['error'];
        if ($galat === UPLOAD_ERR_INI_SIZE || $galat === UPLOAD_ERR_FORM_SIZE) {
            return 'terlalu_besar';
        }
        $sumber = (string) ($f['tmp_name'] ?? '');
        if ($galat !== UPLOAD_ERR_OK || $sumber === '' || ! is_uploaded_file($sumber)) {
            Log::event('unggah.gagal', ['php_error' => $galat]);

            return 'gagal';
        }
        $byte = (int) @filesize($sumber);
        if ($byte === 0) {
            return 'kosong';
        }
        if ($byte > $maks) {
            return 'terlalu_besar';
        }
        $tipe = Jenis::dari($sumber);
        if ($tipe[0] === '!') {
            return substr($tipe, 1);
        }
        $hasil = null;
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
