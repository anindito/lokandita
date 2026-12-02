<?php

declare(strict_types=1);

namespace App\Libraries\Berkas;

/**
 * Jalur unggah gambar yang aman untuk LokaKelas (SPEC-LOKAKELAS.md §11): salinan ketiga dari
 * App\Libraries\Gambar milik Portal dan LokaUjian (KONTRAK.md §16, §20), sengaja TIDAK dipindah
 * ke paket bersama supaya image kedua aplikasi itu tidak berubah (DECISIONS.md, K3).
 *
 * Gambar kiriman TIDAK PERNAH disimpan. Ia dibaca menjadi piksel, lalu ditulis ulang sebagai
 * satu berkas baru dengan jenis yang sama, pada ukuran piksel ASLINYA (tidak diperkecil: materi
 * kuliah bisa berupa diagram rinci). Karena yang ditulis hanya piksel, semua metadata (EXIF,
 * GPS, komentar, profil warna) dan apa pun yang ditempelkan di belakang gambar ikut hilang.
 * Orientasi EXIF sebuah JPEG diterapkan pada pikselnya lebih dulu.
 */
final class Gambar
{
    /** Diperiksa dari kepala berkas, sebelum gambar dibuka: GD memakai sekitar 5 byte memori per piksel. */
    public const MAKS_PIKSEL = 30_000_000;

    /**
     * Menulis ulang $berkas (tipe 'jpeg', 'png' atau 'webp' menurut Jenis::dari) ke berkas
     * sementara yang baru.
     *
     * @return string jalur berkas hasil (pemanggil menghapusnya), atau kode galat berawalan "!":
     *                !terlalu_banyak_piksel, !tidak_terbaca
     */
    public static function tulisUlang(string $berkas, string $tipe): string
    {
        $kepala = @getimagesize($berkas);
        if ($kepala === false || $kepala[0] < 1 || $kepala[1] < 1) {
            return '!tidak_terbaca';
        }
        if ($kepala[0] * $kepala[1] > self::MAKS_PIKSEL) {
            return '!terlalu_banyak_piksel';
        }
        // 30 juta piksel memerlukan sekitar 150 MB untuk gambar asal dan sebanyak itu lagi untuk
        // kanvasnya; batas bawaan 128 MB tidak cukup. Hanya permintaan unggah gambar yang menaikkannya.
        ini_set('memory_limit', '512M');
        // JPEG yang terpotong atau rusak ditolak, bukan dibuka sebisanya dengan sisa bidang abu-abu.
        ini_set('gd.jpeg_ignore_warning', '0');
        $asal = match ($tipe) {
            'jpeg'  => @imagecreatefromjpeg($berkas),
            'png'   => @imagecreatefrompng($berkas),
            'webp'  => @imagecreatefromwebp($berkas),
            default => false,
        };
        if ($asal === false) {
            return '!tidak_terbaca';
        }
        if ($tipe === 'jpeg') {
            $asal = self::tegakkan($asal, self::orientasi($berkas));
        }
        [$lebar, $tinggi] = [imagesx($asal), imagesy($asal)];
        $kanvas           = imagecreatetruecolor($lebar, $tinggi);
        if ($kanvas === false) {
            return '!tidak_terbaca';
        }
        if ($tipe === 'jpeg') {
            imagefill($kanvas, 0, 0, (int) imagecolorallocate($kanvas, 255, 255, 255));
        } else {
            // PNG dan WebP tetap tembus pandang di tempat yang tembus pandang.
            imagealphablending($kanvas, false);
            imagesavealpha($kanvas, true);
            imagefill($kanvas, 0, 0, (int) imagecolorallocatealpha($kanvas, 0, 0, 0, 127));
        }
        imagecopy($kanvas, $asal, 0, 0, 0, 0, $lebar, $tinggi);
        unset($asal);

        $tujuan = tempnam(sys_get_temp_dir(), 'gbr');
        if ($tujuan === false) {
            return '!tidak_terbaca';
        }
        $jadi = match ($tipe) {
            'jpeg' => @imagejpeg($kanvas, $tujuan, 90),
            'png'  => @imagepng($kanvas, $tujuan, 9),
            'webp' => @imagewebp($kanvas, $tujuan, 90),
        };
        if (! $jadi || (int) @filesize($tujuan) === 0) {
            @unlink($tujuan);

            return '!tidak_terbaca';
        }

        return $tujuan;
    }

    /** Orientasi EXIF sebuah JPEG (1–8); 1 bila tidak ada. */
    private static function orientasi(string $berkas): int
    {
        $exif = function_exists('exif_read_data') ? @exif_read_data($berkas) : false;
        $o    = is_array($exif) ? (int) ($exif['Orientation'] ?? 1) : 1;

        return $o >= 1 && $o <= 8 ? $o : 1;
    }

    /** Menerapkan orientasi EXIF pada pikselnya, karena hasilnya tidak membawa EXIF lagi. */
    private static function tegakkan(\GdImage $g, int $orientasi): \GdImage
    {
        // imagerotate memutar berlawanan arah jarum jam.
        $putar = [3 => 180, 4 => 180, 5 => 270, 6 => 270, 7 => 90, 8 => 90][$orientasi] ?? 0;
        if ($putar !== 0) {
            $g = imagerotate($g, $putar, 0) ?: $g;
        }
        if (in_array($orientasi, [2, 4, 5, 7], true)) {
            imageflip($g, IMG_FLIP_HORIZONTAL);
        }

        return $g;
    }
}
