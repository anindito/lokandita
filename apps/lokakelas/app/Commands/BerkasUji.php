<?php

declare(strict_types=1);

namespace App\Commands;

use App\Libraries\Berkas\Penyimpanan;
use CodeIgniter\CLI\BaseCommand;
use CodeIgniter\CLI\CLI;

/**
 * php spark berkas:uji
 *
 * Memastikan berkas uji pemulihan ada di volume berkas dan utuh (KONTRAK.md §11 "Backup
 * coverage"). Membuatnya bila belum ada; kalau sudah ada hanya memeriksa. Boleh dijalankan
 * berulang kali. Keluar 0 hanya bila berkasnya ada dengan isi yang ditetapkan.
 * Dipanggil infra/deploy.sh lokakelas dan infra/smoke.sh.
 */
final class BerkasUji extends BaseCommand
{
    protected $group       = 'LokaKelas';
    protected $name        = 'berkas:uji';
    protected $description = 'Memastikan berkas uji pemulihan ada di volume berkas dan utuh.';

    public function run(array $params): int
    {
        try {
            $hasil = (new Penyimpanan())->pastikanBerkasUji();
        } catch (\Throwable $e) {
            CLI::error('berkas:uji GAGAL: ' . $e->getMessage());

            return 1;
        }
        CLI::write(sprintf(
            'berkas:uji %s kunci=%s byte=%d sha256=%s',
            $hasil['baru'] ? 'DIBUAT' : 'ADA',
            $hasil['kunci'],
            $hasil['byte'],
            $hasil['sha256']
        ));

        return 0;
    }
}
