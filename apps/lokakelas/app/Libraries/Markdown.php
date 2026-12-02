<?php

declare(strict_types=1);

namespace App\Libraries;

use League\CommonMark\Environment\Environment;
use League\CommonMark\Extension\CommonMark\CommonMarkCoreExtension;
use League\CommonMark\Extension\ExternalLink\ExternalLinkExtension;
use League\CommonMark\MarkdownConverter;

/**
 * Teks materi adalah Markdown (SPEC-LOKAKELAS.md §6), diolah seperti di LokaUjian.
 *
 * HTML mentah di dalamnya TIDAK dijalankan: ia ditampilkan sebagai teks. Tautan berbahaya
 * (javascript:, data:, vbscript:, file:) dibuang. Setiap tautan dibuka di tab baru dengan
 * rel="noopener noreferrer". Teksnya ditulis dosen dan dibaca mahasiswa, jadi diperlakukan
 * sebagai masukan yang tidak dipercaya. CSP tidak diubah: gambar dari host lain tidak dimuat.
 */
final class Markdown
{
    /** "Teks singkat": paling banyak sekian karakter. */
    public const MAKS = 20000;

    private static ?MarkdownConverter $pengubah = null;

    /**
     * HTML yang aman untuk ditampilkan (tidak perlu di-escape lagi).
     */
    public static function html(string $teks): string
    {
        if (self::$pengubah === null) {
            $lingkungan = new Environment([
                'html_input'         => 'escape',
                'allow_unsafe_links' => false,
                'max_nesting_level'  => 20,
                'external_link'      => [
                    // Tanpa host internal: SETIAP tautan diperlakukan sebagai tautan keluar.
                    'internal_hosts'     => [],
                    'open_in_new_window' => true,
                    'noopener'           => 'external',
                    'noreferrer'         => 'external',
                    'nofollow'           => 'external',
                ],
            ]);
            $lingkungan->addExtension(new CommonMarkCoreExtension());
            $lingkungan->addExtension(new ExternalLinkExtension());
            self::$pengubah = new MarkdownConverter($lingkungan);
        }

        return self::$pengubah->convert($teks)->getContent();
    }
}
