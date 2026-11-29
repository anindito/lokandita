<?php

declare(strict_types=1);

namespace Tests\Policy;

use Tests\Support\KelasCase;

/**
 * Matriks hak akses untuk SETIAP rute LokaKelas, lewat HTTP sungguhan (SPEC-LOKAKELAS.md §3).
 *
 * Dua jaminan:
 *   1. rute yang terdaftar di Config/Routes.php tetapi tidak ada di matriks ini menggagalkan
 *      tes — rute baru tidak bisa lolos tanpa uji hak akses;
 *   2. setiap rute dicoba oleh setiap pelaku; yang tidak berhak harus ditolak.
 *
 * Tahap K1 hanya punya /beranda. Kasus lintas kelas (IDOR) datang bersama rute pertama yang
 * memuat id kelas, di K2: di K1 belum ada alamat yang memuat id apa pun.
 */
final class MatriksAksesTest extends KelasCase
{
    // Rute paket bersama: diuji oleh ClientAppTest di paket (KONTRAK.md §4).
    private const PAKET = ['GET healthz', 'POST keluar', 'POST sesi/perpanjang', 'POST preferensi'];

    // Rute tanpa sesi. Hanya boleh berisi rute yang tidak membaca data apa pun (tests/KerangkaTest.php).
    private const PUBLIK = ['GET /', 'GET bahasa/([^/]+)'];

    /**
     * Pola rute => [jalur, peran yang diizinkan].
     *
     * @return array<string, array{0: string, 1: list<string>}>
     */
    private function matriks(): array
    {
        return [
            'GET beranda' => ['/beranda', ['superadmin', 'dosen', 'mahasiswa']],
        ];
    }

    /**
     * @return list<string> "METODE pola", parameter angka ditulis {n}
     */
    private function ruteTerdaftar(): array
    {
        $rute   = service('routes')->loadRoutes();
        $daftar = [];
        foreach (['GET', 'POST', 'PUT', 'PATCH', 'DELETE'] as $metode) {
            foreach (array_keys($rute->getRoutes($metode, false)) as $pola) {
                $daftar[] = $metode . ' ' . str_replace('([0-9]+)', '{n}', (string) $pola);
            }
        }
        sort($daftar);

        return $daftar;
    }

    public function testSetiapRuteTerdaftarAdaDiMatriks(): void
    {
        $diuji = array_merge(self::PAKET, self::PUBLIK, array_keys($this->matriks()));
        sort($diuji);
        $this->assertSame($diuji, $this->ruteTerdaftar(), 'Rute di Config/Routes.php dan matriks hak akses tidak sama.');
    }

    public function testSetiapRuteHanyaUntukYangBerhak(): void
    {
        foreach ($this->matriks() as $pola => [$jalur, $boleh]) {
            foreach (['superadmin', 'dosen', 'mahasiswa'] as $peran) {
                $r = $this->sebagai($this->user($peran, 'Pelaku ' . $peran))->get($jalur);
                $this->assertSame(in_array($peran, $boleh, true) ? 200 : 403, $r->status, "{$pola} sebagai {$peran}");
            }
        }
    }

    public function testTanpaSesiSemuaRuteMengarahKeHalamanMasuk(): void
    {
        $url = rtrim((string) getenv('APP_URL'), '/');
        foreach ($this->matriks() as $pola => [$jalur]) {
            $r = $this->tamu()->get($jalur);
            $this->assertContains($r->status, [302, 303, 307], $pola);
            $this->assertSame((string) getenv('AUTH_LOGIN_URL') . '?next=' . rawurlencode($url . $jalur), $r->header('Location'), $pola);
            $this->assertSame('', trim($r->body), "{$pola}: pengalihan tanpa isi");
        }
    }

    /**
     * Akses aplikasi (KONTRAK.md §4 langkah 4): akun tanpa `lokakelas` di app_access ditolak di
     * setiap rute, apa pun perannya — juga akun yang punya akses ke semua aplikasi lain, dan akun
     * yang aksesnya dimatikan.
     */
    public function testTanpaAksesAplikasiSemuaPeranDitolak(): void
    {
        foreach (['superadmin', 'dosen', 'mahasiswa'] as $peran) {
            $tanpa = $this->user($peran, 'Tanpa Akses ' . $peran, ['apps' => ['portal', 'lokakode', 'lokaujian']]);
            $mati  = $this->user($peran, 'Akses Mati ' . $peran);
            $this->idn->query("UPDATE app_access SET enabled = 0 WHERE user_id = '{$mati['id']}' AND app = 'lokakelas'");
            foreach ($this->matriks() as $pola => [$jalur]) {
                foreach (['tanpa baris' => $tanpa, 'baris dimatikan' => $mati] as $apa => $u) {
                    $r = $this->sebagai($u)->get($jalur);
                    $this->assertSame(403, $r->status, "{$pola} sebagai {$peran}, {$apa}");
                    $this->assertStringNotContainsString('LokaKelas sedang disiapkan', $r->body, "{$pola} sebagai {$peran}, {$apa}");
                }
            }
        }
    }
}
