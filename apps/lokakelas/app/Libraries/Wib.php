<?php

declare(strict_types=1);

namespace App\Libraries;

/**
 * Waktu yang diketik pengguna selalu Asia/Jakarta (WIB); yang disimpan selalu UTC.
 */
final class Wib
{
    /**
     * Tanggal ('Y-m-d') dan jam ('H:i') Asia/Jakarta menjadi DATETIME UTC; null bila tidak sah.
     */
    public static function keUtc(string $tanggal, string $jam): ?string
    {
        $t = \DateTimeImmutable::createFromFormat('!Y-m-d H:i', $tanggal . ' ' . $jam, new \DateTimeZone('Asia/Jakarta'));
        if ($t === false || $t->format('Y-m-d H:i') !== $tanggal . ' ' . $jam) {
            return null;
        }

        return $t->setTimezone(new \DateTimeZone('UTC'))->format('Y-m-d H:i:s');
    }

    /**
     * DATETIME UTC menjadi teks Asia/Jakarta dengan format $format; '' bila null.
     */
    public static function dariUtc(?string $utc, string $format): string
    {
        return $utc === null || $utc === '' ? '' : (new \DateTimeImmutable($utc, new \DateTimeZone('UTC')))->setTimezone(new \DateTimeZone('Asia/Jakarta'))->format($format);
    }
}
