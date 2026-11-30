<?php

declare(strict_types=1);

namespace Tests\Admin;

use Tests\Support\AuthCase;

/**
 * `akses:beri` (KONTRAK.md §13): memberi akses satu aplikasi kepada setiap akun yang belum punya
 * baris akses untuk aplikasi itu — pratinjau dulu, tulis hanya dengan --jalankan, dalam satu
 * transaksi dengan baris auditnya, dan boleh diulang. Dipakai LokaKelas tahap K2.
 *
 * Juga di sini: akun BARU mendapat `lokakelas` lewat setiap jalur pembuatan akun.
 */
final class BeriAksesCliTest extends AuthCase
{
    /**
     * @param list<string> $argumen
     *
     * @return array{0: int, 1: string} kode keluar, stdout + stderr
     */
    private function spark(array $argumen): array
    {
        $proses = proc_open(['php', 'spark', ...$argumen, '--no-header'], [0 => ['pipe', 'r'], 1 => ['pipe', 'w'], 2 => ['pipe', 'w']], $pipa, ROOTPATH);
        fclose($pipa[0]);
        $keluar = stream_get_contents($pipa[1]) . stream_get_contents($pipa[2]);

        return [proc_close($proses), (string) $keluar];
    }

    private function n(string $sql): int
    {
        return (int) $this->row($sql)['n'];
    }

    private function sidikLain(): string
    {
        return json_encode($this->db->query("SELECT user_id, CAST(app AS CHAR) AS app, enabled, granted_by, granted_at FROM app_access WHERE app <> 'lokakelas' ORDER BY user_id, app")->fetch_all(MYSQLI_ASSOC));
    }

    public function testPratinjauLaluJalankanMemberiSetiapAkunDanUlanganTidakMengubah(): void
    {
        [, $admin] = $this->admin();
        $oleh      = (string) $admin['nomor_induk'];
        // Akun dari setiap peran dan status; satu sudah punya akses, satu aksesnya sengaja dimatikan.
        $dosen   = $this->user(['global_role' => 'dosen', 'apps' => ['portal', 'lokakode', 'lokaujian']]);
        $mhs     = $this->user(['global_role' => 'mahasiswa', 'apps' => ['portal', 'lokakode']]);
        $beku    = $this->user(['global_role' => 'mahasiswa', 'status' => 'suspended', 'apps' => ['portal']]);
        $tanpa   = $this->user(['global_role' => 'mahasiswa', 'apps' => []]);
        $punya   = $this->user(['global_role' => 'mahasiswa', 'apps' => ['portal', 'lokakelas']]);
        $dicabut = $this->user(['global_role' => 'mahasiswa', 'apps' => ['portal', 'lokakelas']]);
        $this->db->query("UPDATE app_access SET enabled = 0 WHERE user_id = '{$dicabut['id']}' AND app = 'lokakelas'");
        $lamaPunya   = $this->row("SELECT * FROM app_access WHERE user_id = '{$punya['id']}' AND app = 'lokakelas'");
        $lamaDicabut = $this->row("SELECT * FROM app_access WHERE user_id = '{$dicabut['id']}' AND app = 'lokakelas'");

        $akun     = $this->n('SELECT COUNT(*) n FROM users');
        $belum    = $this->n("SELECT COUNT(*) n FROM users u WHERE NOT EXISTS (SELECT 1 FROM app_access a WHERE a.user_id = u.id AND a.app = 'lokakelas')");
        $baris    = $this->n('SELECT COUNT(*) n FROM app_access');
        $audit    = $this->n('SELECT COUNT(*) n FROM audit_log');
        $lain     = $this->sidikLain();
        $pengguna = $this->row('CHECKSUM TABLE users')['Checksum'];
        $this->assertGreaterThanOrEqual(5, $belum);

        // Pratinjau: jumlah dan pernyataannya, tidak ada yang ditulis, tidak ada nama atau nomor induk.
        [$kode, $keluar] = $this->spark(['akses:beri', 'lokakelas', '--oleh', $oleh]);
        $this->assertSame(0, $kode, $keluar);
        $this->assertStringContainsString("akun yang akan mendapat baris akses lokakelas: {$belum}", $keluar);
        $this->assertStringContainsString('INSERT INTO app_access (user_id, app, enabled, granted_by, granted_at)', $keluar);
        $this->assertStringContainsString('PRATINJAU', $keluar);
        $this->assertStringNotContainsString('SESUDAH', $keluar);
        foreach ([$mhs, $dosen, $admin] as $u) {
            $this->assertStringNotContainsString((string) $u['nomor_induk'], str_replace("--oleh {$oleh}", '', $keluar));
            $this->assertStringNotContainsString((string) $u['nama'], $keluar);
        }
        $this->assertSame($baris, $this->n('SELECT COUNT(*) n FROM app_access'));
        $this->assertSame($audit, $this->n('SELECT COUNT(*) n FROM audit_log'));

        // Jalankan.
        [$kode, $keluar] = $this->spark(['akses:beri', 'lokakelas', '--oleh', $oleh, '--jalankan']);
        $this->assertSame(0, $kode, $keluar);
        $this->assertStringContainsString("DITULIS: {$belum} baris akses lokakelas, {$belum} baris audit.", $keluar);
        $this->assertSame($baris + $belum, $this->n('SELECT COUNT(*) n FROM app_access'));
        $this->assertSame($audit + $belum, $this->n('SELECT COUNT(*) n FROM audit_log'));
        // Setiap akun sekarang punya baris; yang baru: menyala, diberi oleh superadmin itu.
        $this->assertSame($akun, $this->n("SELECT COUNT(*) n FROM app_access WHERE app = 'lokakelas'"));
        foreach ([$dosen, $mhs, $beku, $tanpa, $admin] as $u) {
            $b = $this->row("SELECT * FROM app_access WHERE user_id = '{$u['id']}' AND app = 'lokakelas'");
            $this->assertSame(['1', $admin['id']], [(string) $b['enabled'], $b['granted_by']]);
            $catatan = $this->lastAudit('access.granted', (string) $u['id']);
            $this->assertSame($admin['id'], $catatan['actor_id']);
            $this->assertEquals(['app' => 'lokakelas', 'lewat' => 'cli'], $catatan['detail']);
        }
        // Yang sudah ada tidak disentuh — termasuk akses yang sengaja dimatikan.
        $this->assertSame($lamaPunya, $this->row("SELECT * FROM app_access WHERE user_id = '{$punya['id']}' AND app = 'lokakelas'"));
        $this->assertSame($lamaDicabut, $this->row("SELECT * FROM app_access WHERE user_id = '{$dicabut['id']}' AND app = 'lokakelas'"));
        $this->assertNull($this->lastAudit('access.granted', (string) $punya['id']));
        // Baris aplikasi lain dan tabel users tidak berubah.
        $this->assertSame($lain, $this->sidikLain());
        $this->assertSame($pengguna, $this->row('CHECKSUM TABLE users')['Checksum']);

        // Ulangan: 0 baris, tidak ada audit baru.
        [$kode, $keluar] = $this->spark(['akses:beri', 'lokakelas', '--oleh', $oleh, '--jalankan']);
        $this->assertSame(0, $kode, $keluar);
        $this->assertStringContainsString('DITULIS: 0 baris akses lokakelas, 0 baris audit.', $keluar);
        $this->assertSame($baris + $belum, $this->n('SELECT COUNT(*) n FROM app_access'));
        $this->assertSame($audit + $belum, $this->n('SELECT COUNT(*) n FROM audit_log'));
    }

    public function testDitolakTanpaSuperadminAktifAtauDenganAplikasiTidakDikenal(): void
    {
        [, $admin] = $this->admin();
        $dosen     = $this->user(['global_role' => 'dosen']);
        $mati      = $this->user(['global_role' => 'superadmin', 'status' => 'disabled']);
        $this->user(['global_role' => 'mahasiswa', 'apps' => ['portal']]);
        $baris = $this->n('SELECT COUNT(*) n FROM app_access');
        $audit = $this->n('SELECT COUNT(*) n FROM audit_log');
        foreach ([
            ['akses:beri', 'lokakelas', '--jalankan'],
            ['akses:beri', 'lokakelas', '--oleh', (string) $dosen['nomor_induk'], '--jalankan'],
            ['akses:beri', 'lokakelas', '--oleh', (string) $mati['nomor_induk'], '--jalankan'],
            ['akses:beri', 'lokakelas', '--oleh', 'tidak-ada-orangnya', '--jalankan'],
            ['akses:beri', 'lokabohong', '--oleh', (string) $admin['nomor_induk'], '--jalankan'],
            ['akses:beri', '--oleh', (string) $admin['nomor_induk'], '--jalankan'],
        ] as $argumen) {
            [$kode, $keluar] = $this->spark($argumen);
            $this->assertNotSame(0, $kode, implode(' ', $argumen) . "\n" . $keluar);
            $this->assertStringContainsString('GAGAL', $keluar);
        }
        $this->assertSame($baris, $this->n('SELECT COUNT(*) n FROM app_access'));
        $this->assertSame($audit, $this->n('SELECT COUNT(*) n FROM audit_log'));
    }

    /**
     * Akun baru mendapat `lokakelas`: form pengguna baru mencentangnya, dan impor akun
     * memberikannya kepada baris tanpa kolom apps (ImporAkunCliTest). Halaman kelas di Akun
     * Lokandita menyebut LokaKelas di antara aplikasi pembaca roster.
     */
    public function testAkunBaruMendapatLokaKelas(): void
    {
        [$http] = $this->admin();
        $r      = $http->get('/admin/pengguna/baru');
        $this->assertSame(200, $r->status);
        $this->assertMatchesRegularExpression('/name="apps\[\]" value="lokakelas" checked/', $r->body);
        $this->assertMatchesRegularExpression('/name="apps\[\]" value="portal" checked/', $r->body);

        $nomor = 'baru' . bin2hex(random_bytes(4));
        $r     = $http->post('/admin/pengguna', ['csrf' => $this->csrf($http, '/admin/pengguna/baru'), 'nomor_induk' => $nomor, 'nama' => 'Akun Baru', 'email' => '', 'global_role' => 'mahasiswa', 'apps' => \App\Libraries\UserAdmin::APPS_FORM]);
        $this->assertContains($r->status, [200, 302, 303], $r->body);
        $this->assertSame(1, $this->n("SELECT COUNT(*) n FROM app_access a JOIN users u ON u.id = a.user_id WHERE u.nomor_induk = '{$nomor}' AND a.app = 'lokakelas' AND a.enabled = 1"));

        $this->assertContains('lokakelas', \App\Libraries\UserAdmin::APPS_IMPOR);
        $this->assertSame('LokaKelas', \App\Libraries\Roster::PEMBACA['lokakelas']);
    }
}
