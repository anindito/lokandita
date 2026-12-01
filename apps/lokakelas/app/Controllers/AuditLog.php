<?php

declare(strict_types=1);

namespace App\Controllers;

use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Halaman log audit (SPEC-LOKAKELAS.md §13), hanya superadmin (filter rute). Hanya MEMBACA:
 * tidak ada rute yang mengubah atau menghapus baris audit.
 */
final class AuditLog extends BaseController
{
    private const PER_HALAMAN = 50;

    public function daftar(): ResponseInterface
    {
        $db     = db_connect();
        $syarat = ['1 = 1'];
        $ikat   = [];
        $aksi   = trim((string) $this->request->getGet('aksi'));
        if (preg_match('/^[a-z_.]{1,60}$/', $aksi) === 1) {
            $syarat[] = 'aksi = ?';
            $ikat[]   = $aksi;
        } else {
            $aksi = '';
        }
        $di     = implode(' AND ', $syarat);
        $jumlah = (int) $db->query("SELECT COUNT(*) AS n FROM log_audit WHERE {$di}", $ikat)->getRowArray()['n'];
        $akhir  = (int) ceil(max(1, $jumlah) / self::PER_HALAMAN);
        $hal    = max(1, min((int) $this->request->getGet('hal'), $akhir));
        $baris  = $db->query("SELECT * FROM log_audit WHERE {$di} ORDER BY id DESC LIMIT " . self::PER_HALAMAN . ' OFFSET ' . (($hal - 1) * self::PER_HALAMAN), $ikat)->getResultArray();

        return $this->halaman('audit_daftar', [
            'judul'   => lang('Kelas.audit.judul'),
            'baris'   => $baris,
            'jumlah'  => $jumlah,
            'hal'     => $hal,
            'akhir'   => $akhir,
            'dipilih' => $aksi,
            'aksi'    => array_column($db->query('SELECT DISTINCT aksi FROM log_audit ORDER BY aksi')->getResultArray(), 'aksi'),
            'orang'   => UserDirectory::byIds(array_values(array_unique(array_map(static fn (array $b): string => (string) $b['pelaku_id'], $baris)))),
        ]);
    }
}
