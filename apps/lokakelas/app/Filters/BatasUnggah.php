<?php

declare(strict_types=1);

namespace App\Filters;

use CodeIgniter\Filters\FilterInterface;
use CodeIgniter\HTTP\RequestInterface;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\Locale;
use Lokandita\Auth\Log;

/**
 * Lapisan PHP dari batas unggah (KONTRAK.md §10 "Upload limits").
 *
 * Bila badan permintaan melebihi `post_max_size`, PHP membuang SELURUH isian form — termasuk
 * token CSRF — sehingga tanpa filter ini pengguna hanya mendapat "403" dari filter CSRF tanpa
 * penjelasan. Filter ini berjalan SEBELUM CSRF dan menjawab dengan kalimat yang sama dengan
 * penolakan aplikasi: berkas terlalu besar, bagikan sebagai tautan.
 *
 * Tidak ada data yang dibaca dan tidak ada yang berubah; jawabannya sama untuk siapa pun.
 */
final class BatasUnggah implements FilterInterface
{
    public function before(RequestInterface $request, $arguments = null)
    {
        if (strtoupper($request->getMethod()) !== 'POST') {
            return null;
        }
        $panjang = (int) ($_SERVER['CONTENT_LENGTH'] ?? 0);
        $batas   = self::byte((string) ini_get('post_max_size'));
        if ($batas <= 0 || $panjang <= $batas) {
            return null;
        }
        Locale::apply($request);
        Log::event('unggah.melebihi_php', ['content_length' => $panjang, 'path' => $request->getUri()->getPath()]);

        // Bahasa pengguna baru diketahui sesudah filter `masuk`, yang belum berjalan: kalimatnya
        // ditampilkan dalam ketiga bahasa.
        return service('response')->setStatusCode(413)->setHeader('Cache-Control', 'no-store')
            ->setBody(view('unggah_terlalu_besar', ['maksMb' => intdiv(\App\Libraries\Berkas\Unggah::MAKS_MATERI, 1024 * 1024)]));
    }

    public function after(RequestInterface $request, ResponseInterface $response, $arguments = null)
    {
        return null;
    }

    /** "128M" -> byte. */
    private static function byte(string $nilai): int
    {
        $n = (int) $nilai;

        return match (strtoupper(substr(trim($nilai), -1))) {
            'G'     => $n * 1024 ** 3,
            'M'     => $n * 1024 ** 2,
            'K'     => $n * 1024,
            default => $n,
        };
    }
}
