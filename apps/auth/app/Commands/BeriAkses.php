<?php

declare(strict_types=1);

namespace App\Commands;

use App\Libraries\Audit;
use App\Libraries\Clock;
use App\Libraries\UserAdmin;
use App\Libraries\Users;
use CodeIgniter\CLI\BaseCommand;
use CodeIgniter\CLI\CLI;

/**
 * Memberi akses satu aplikasi kepada SETIAP akun yang belum punya baris akses untuk aplikasi
 * itu (KONTRAK.md §13). Dibuat untuk LokaKelas tahap K2: pemilik memutuskan bahwa setiap akun
 * — superadmin, dosen, mahasiswa — mendapat akses `lokakelas`.
 *
 *   docker exec auth php spark akses:beri lokakelas --oleh <nomor induk>              pratinjau saja
 *   docker exec auth php spark akses:beri lokakelas --oleh <nomor induk> --jalankan
 *
 * Yang ditulis, dalam SATU transaksi: satu baris app_access per akun yang belum punya baris
 * untuk aplikasi itu, dan satu baris audit `access.granted` per akun — baris audit yang sama
 * dengan tindakan di layar pengguna, bertanda `lewat: cli`.
 *
 * Yang TIDAK disentuh: baris yang sudah ada, termasuk akses yang sengaja dimatikan
 * (enabled = 0); baris aplikasi lain; tabel users. Boleh diulang: kali kedua menulis 0 baris.
 * Keluaran hanya berisi jumlah, tidak ada nama atau nomor induk.
 */
final class BeriAkses extends BaseCommand
{
    protected $group = 'Lokandita';

    protected $name = 'akses:beri';

    protected $description = 'Memberi akses satu aplikasi kepada setiap akun yang belum punya baris akses untuk aplikasi itu.';

    protected $usage = 'akses:beri <aplikasi> --oleh <nomor induk superadmin> [--jalankan]';

    protected $arguments = ['aplikasi' => 'Nama aplikasi di app_access, misalnya lokakelas (wajib).'];

    protected $options = [
        '--oleh'     => 'Nomor induk superadmin yang aktif; tercatat sebagai pemberi akses (wajib).',
        '--jalankan' => 'Menulis baris aksesnya. Tanpa ini hanya pratinjau.',
    ];

    /** Pernyataan yang dijalankan; tanda tanya diisi: aplikasi, id superadmin, waktu (UTC), aplikasi. */
    public const SQL = 'INSERT INTO app_access (user_id, app, enabled, granted_by, granted_at)
SELECT u.id, ?, 1, ?, ?
FROM users u
WHERE NOT EXISTS (SELECT 1 FROM app_access a WHERE a.user_id = u.id AND a.app = ?)';

    public function run(array $params)
    {
        $app   = strtolower((string) ($params[0] ?? ''));
        $oleh  = (string) (CLI::getOption('oleh') ?? '');
        $tulis = CLI::getOption('jalankan') !== null;
        if (! in_array($app, UserAdmin::APPS, true) || $oleh === '' || $oleh === '1') {
            return $this->gagal('pemakaian: ' . $this->usage . ' — aplikasi yang dikenal: ' . implode(', ', UserAdmin::APPS));
        }
        $pelaku = Users::findByNomorInduk($oleh);
        if ($pelaku === null || $pelaku['status'] !== 'active' || $pelaku['global_role'] !== 'superadmin') {
            return $this->gagal("--oleh {$oleh} bukan superadmin yang aktif");
        }

        $db = db_connect();
        $this->hitung('SEBELUM', $app);
        $belum = (int) $db->query('SELECT COUNT(*) AS n FROM users u WHERE NOT EXISTS (SELECT 1 FROM app_access a WHERE a.user_id = u.id AND a.app = ?)', [$app])->getRow()->n;
        CLI::write("akun yang akan mendapat baris akses {$app}: {$belum}");
        CLI::write('pernyataan (tanda tanya: aplikasi, id superadmin pemberi, waktu UTC, aplikasi):');
        CLI::write(self::SQL);
        CLI::write("ditambah satu baris audit access.granted per akun: {$belum}");

        if (! $tulis) {
            CLI::write('PRATINJAU: tidak ada yang ditulis. Ulangi dengan --jalankan untuk menulis.');

            return EXIT_SUCCESS;
        }

        $kini = Clock::now();
        $db->transBegin();
        try {
            // Akun yang belum punya baris: daftar inilah yang mendapat baris audit. Tanpa kunci
            // baris (tabel users dipakai setiap login); bila ada akun yang dibuat di antara dua
            // pernyataan ini, jumlahnya tidak cocok dan semuanya dibatalkan.
            $ids = array_column($db->query('SELECT u.id FROM users u WHERE NOT EXISTS (SELECT 1 FROM app_access a WHERE a.user_id = u.id AND a.app = ?) ORDER BY u.id', [$app])->getResultArray(), 'id');
            $db->query(self::SQL, [$app, (string) $pelaku['id'], $kini, $app]);
            $ditulis = $db->affectedRows();
            if ($ditulis !== count($ids)) {
                $db->transRollback();

                return $this->gagal('jumlah baris yang ditulis (' . $ditulis . ') tidak sama dengan jumlah akun yang dihitung (' . count($ids) . '); semuanya dibatalkan');
            }
            foreach ($ids as $id) {
                Audit::log('access.granted', (string) $pelaku['id'], (string) $id, ['app' => $app, 'lewat' => 'cli']);
            }
            $db->transCommit();
        } catch (\Throwable $e) {
            $db->transRollback();

            return $this->gagal('basis data menolak perubahan: ' . $e->getMessage());
        }

        CLI::write("DITULIS: {$ditulis} baris akses {$app}, {$ditulis} baris audit.");
        $this->hitung('SESUDAH', $app);

        return EXIT_SUCCESS;
    }

    /**
     * Jumlah baris app_access per aplikasi, dan sidik baris aplikasi LAIN: sidik itu harus sama
     * sebelum dan sesudah, sebagai bukti bahwa tidak ada baris aplikasi lain yang tersentuh.
     */
    private function hitung(string $kapan, string $app): void
    {
        $db = db_connect();
        CLI::write("{$kapan}: akun " . (int) $db->query('SELECT COUNT(*) AS n FROM users')->getRow()->n
            . ' · baris app_access ' . (int) $db->query('SELECT COUNT(*) AS n FROM app_access')->getRow()->n);
        foreach ($db->query('SELECT app, SUM(enabled = 1) AS nyala, SUM(enabled = 0) AS mati FROM app_access GROUP BY app ORDER BY app')->getResultArray() as $b) {
            CLI::write(sprintf('  %-10s menyala %d · dimatikan %d', $b['app'], $b['nyala'], $b['mati']));
        }
        $sidik = $db->query("SELECT COUNT(*) AS n, COALESCE(SUM(CRC32(CONCAT_WS('|', user_id, app, enabled, COALESCE(granted_by, ''), granted_at))), 0) AS s FROM app_access WHERE app <> ?", [$app])->getRow();
        CLI::write("  sidik baris aplikasi selain {$app}: {$sidik->n} baris, {$sidik->s}");
        CLI::write('  baris audit_log: ' . (int) $db->query('SELECT COUNT(*) AS n FROM audit_log')->getRow()->n);
    }

    private function gagal(string $pesan): int
    {
        CLI::write('akses:beri GAGAL: ' . $pesan . '. Tidak ada yang ditulis.');

        return EXIT_ERROR;
    }
}
