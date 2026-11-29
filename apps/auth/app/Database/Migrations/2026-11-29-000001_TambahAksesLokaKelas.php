<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * `app_access.app` mendapat nilai `lokakelas` (KONTRAK.md §3; LokaKelas tahap K1).
 *
 * Nilai baru ditambahkan DI UJUNG daftar: urutan nilai yang ada tidak berubah, jadi baris yang
 * ada tidak tersentuh dan MySQL tidak perlu menyusun ulang tabelnya. Migrasi ini tidak memberi
 * akses kepada siapa pun.
 */
final class TambahAksesLokaKelas extends Migration
{
    public function up(): void
    {
        $this->db->query("ALTER TABLE app_access MODIFY app ENUM('portal','lokakode','lokaujian','lokasiber','lokakelas') NOT NULL");
    }

    public function down(): void
    {
        // Mengecilkan ENUM selagi ada baris `lokakelas` akan merusak baris itu: ditolak.
        $ada = (int) $this->db->query("SELECT COUNT(*) AS n FROM app_access WHERE app = 'lokakelas'")->getRow()->n;
        if ($ada > 0) {
            throw new \RuntimeException("Masih ada {$ada} baris app_access dengan app = lokakelas; migrasi ini tidak dibatalkan.");
        }
        $this->db->query("ALTER TABLE app_access MODIFY app ENUM('portal','lokakode','lokaujian','lokasiber') NOT NULL");
    }
}
