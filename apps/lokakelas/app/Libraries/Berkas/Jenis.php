<?php

declare(strict_types=1);

namespace App\Libraries\Berkas;

/**
 * Tipe sebuah berkas menurut ISI-nya (SPEC-LOKAKELAS.md §11, KONTRAK.md §26): `finfo` dan kepala
 * berkas itu sendiri harus sepakat. Nama berkas dan jenis kiriman peramban tidak pernah dibaca.
 *
 * Berkas Office (PPTX, DOCX, XLSX) adalah wadah ZIP: dikenali dari daftar isi wadahnya, tanpa
 * mengekstrak apa pun. Yang tidak ada di daftar putih ditolak dengan kode galat.
 */
final class Jenis
{
    /**
     * tipe => [jenis MIME jawaban, akhiran nama unduhan, tampil di peramban (bukan lampiran)].
     * Hanya PDF dan tiga jenis gambar yang tampil di peramban; SVG dan HTML tidak ada di sini
     * dan tidak pernah diterima.
     */
    public const TIPE = [
        'pdf'  => ['application/pdf', 'pdf', true],
        'pptx' => ['application/vnd.openxmlformats-officedocument.presentationml.presentation', 'pptx', false],
        'docx' => ['application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'docx', false],
        'xlsx' => ['application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'xlsx', false],
        'zip'  => ['application/zip', 'zip', false],
        'jpeg' => ['image/jpeg', 'jpg', true],
        'png'  => ['image/png', 'png', true],
        'webp' => ['image/webp', 'webp', true],
    ];

    public const GAMBAR = ['jpeg', 'png', 'webp'];

    /** Bagian utama tiap jenis Office di dalam wadahnya. */
    private const OFFICE = [
        'ppt/presentation.xml' => 'pptx',
        'word/document.xml'    => 'docx',
        'xl/workbook.xml'      => 'xlsx',
    ];

    /**
     * @return string tipe (kunci TIPE), atau kode galat berawalan "!":
     *                !kosong, !office_lama, !makro, !gif, !tidak_dikenal
     */
    public static function dari(string $berkas): string
    {
        $byte = @filesize($berkas);
        if ($byte === false || $byte === 0) {
            return '!kosong';
        }
        $kepala = (string) @file_get_contents($berkas, false, null, 0, 16);
        $mime   = (string) (new \finfo(FILEINFO_MIME_TYPE))->file($berkas);

        if (str_starts_with($kepala, '%PDF-')) {
            return $mime === 'application/pdf' ? 'pdf' : '!tidak_dikenal';
        }
        if (str_starts_with($kepala, "\xD0\xCF\x11\xE0\xA1\xB1\x1A\xE1")) {
            return '!office_lama'; // .ppt, .doc, .xls
        }
        if (str_starts_with($kepala, 'GIF87a') || str_starts_with($kepala, 'GIF89a')) {
            return '!gif';
        }
        if (str_starts_with($kepala, "PK\x03\x04")) {
            return self::wadahZip($berkas, $mime);
        }
        $gambar = @getimagesize($berkas);
        $kenal  = [IMAGETYPE_JPEG => 'jpeg', IMAGETYPE_PNG => 'png', IMAGETYPE_WEBP => 'webp'];
        if ($gambar !== false && isset($kenal[$gambar[2]]) && self::TIPE[$kenal[$gambar[2]]][0] === $mime) {
            return $kenal[$gambar[2]];
        }

        return '!tidak_dikenal';
    }

    private static function wadahZip(string $berkas, string $mime): string
    {
        $bolehMime = $mime === 'application/zip' || $mime === 'application/octet-stream'
            || str_starts_with($mime, 'application/vnd.openxmlformats-officedocument.')
            || str_starts_with($mime, 'application/vnd.ms-'); // finfo menyebut berkas bermakro demikian
        $zip = new \ZipArchive();
        if (! $bolehMime || $zip->open($berkas, \ZipArchive::RDONLY) !== true) {
            return '!tidak_dikenal';
        }
        try {
            $office = $zip->locateName('[Content_Types].xml') !== false;
            $tipe   = 'zip';
            if ($office) {
                foreach (self::OFFICE as $bagian => $t) {
                    if ($zip->locateName($bagian) !== false) {
                        $tipe = $t;
                        break;
                    }
                }
            }
            if ($tipe !== 'zip') {
                // Berkas bermakro (.pptm, .docm, .xlsm): proyek VBA di dalam wadah, atau jenis isi "macroEnabled".
                for ($i = 0; $i < $zip->numFiles; $i++) {
                    if (str_ends_with(strtolower((string) $zip->getNameIndex($i)), 'vbaproject.bin')) {
                        return '!makro';
                    }
                }
                $jenisIsi = $zip->getFromName('[Content_Types].xml', 1024 * 1024);
                if (is_string($jenisIsi) && stripos($jenisIsi, 'macroEnabled') !== false) {
                    return '!makro';
                }
            }

            return $tipe;
        } finally {
            $zip->close();
        }
    }
}
