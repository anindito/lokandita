<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Current;
use Lokandita\Auth\Log;
use Lokandita\Auth\Waktu;

/**
 * Log audit LokaKelas (SPEC-LOKAKELAS.md §13): hanya menambah baris. Kelas ini sengaja tidak
 * punya fungsi ubah atau hapus, dan tidak ada rute yang mengubah tabelnya.
 *
 * Dipanggil DI DALAM transaksi yang sama dengan perubahannya (koneksi yang sama), sehingga
 * perubahan tanpa baris audit tidak bisa terjadi. Setiap baris memuat nilai sebelum dan sesudah.
 *
 * Jangan pernah memasukkan kata sandi atau token ke $sebelum/$sesudah.
 */
final class Audit
{
    /**
     * @param array<string, mixed>|null $sebelum
     * @param array<string, mixed>|null $sesudah
     */
    public static function catat(
        string $aksi,
        string $targetTipe,
        int|string $targetId,
        ?array $sebelum,
        ?array $sesudah,
        ?int $matkulId = null,
        ?int $tahunId = null,
        ?int $kelasId = null,
    ): void {
        $pelakuId = Current::identity()?->userId;
        if ($pelakuId === null) {
            throw new \LogicException('Audit tanpa pelaku: rute ini tidak dipasangi filter masuk.');
        }
        $request = service('request');
        $ip      = $request->getIPAddress();
        $sandi   = static fn (?array $a): ?string => $a === null ? null : json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        db_connect()->table('log_audit')->insert([
            'pelaku_id'        => $pelakuId,
            'aksi'             => $aksi,
            'target_tipe'      => $targetTipe,
            'target_id'        => (string) $targetId,
            'course_id'        => $matkulId,
            'academic_year_id' => $tahunId,
            'class_id'         => $kelasId,
            'sebelum'          => $sandi($sebelum),
            'sesudah'          => $sandi($sesudah),
            'ip'               => $ip,
            'user_agent'       => substr((string) $request->getUserAgent(), 0, 255),
            'dibuat_pada'      => Waktu::kini(),
        ]);
        Log::event($aksi, ['actor' => $pelakuId, 'target' => $targetTipe . ':' . $targetId, 'ip' => $ip]);
    }
}
