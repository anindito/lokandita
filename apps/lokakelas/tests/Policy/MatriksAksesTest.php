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
 *   2. setiap rute dicoba oleh setiap peran, oleh akun tanpa akses aplikasi dan tanpa sesi;
 *      yang tidak berhak harus ditolak, dan penolakan tidak mengubah satu baris pun.
 *
 * Di sini id di alamat selalu milik pelakunya (superadmin; dosen = pengampu mata kuliah X;
 * mahasiswa = mahasiswa kelas XA). Kasus LINTAS KELAS — id milik orang lain di alamat — ada di
 * LingkupKelasTest.
 */
final class MatriksAksesTest extends KelasCase
{
    // Rute paket bersama: diuji oleh ClientAppTest di paket (KONTRAK.md §4).
    private const PAKET = ['GET healthz', 'POST keluar', 'POST sesi/perpanjang', 'POST preferensi'];

    // Rute tanpa sesi. Hanya boleh berisi rute yang tidak membaca data apa pun (tests/KerangkaTest.php).
    private const PUBLIK = ['GET /', 'GET bahasa/([^/]+)'];

    private const PERAN = ['superadmin', 'dosen', 'mahasiswa'];

    /**
     * Pola rute => [jalur, isian POST, peran yang diizinkan, status bila diizinkan].
     * Urutannya penting: mata kuliah disiapkan dulu, baru pertemuan dan jadwalnya diubah.
     *
     * @param array<string, mixed> $d dunia()
     *
     * @return array<string, array{0: string, 1: array<string, string>, 2: list<string>, 3: int}>
     */
    private function matriks(array $d): array
    {
        $mt = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k  = "/kelas/{$d['kelasXA']}";

        return [
            'GET beranda'                                => ['/beranda', [], self::PERAN, 200],
            'GET kelas/{n}'                              => [$k, [], self::PERAN, 200],
            'GET mata-kuliah/{n}/{n}'                    => [$mt, [], ['superadmin', 'dosen'], 200],
            'POST mata-kuliah/{n}/{n}/siapkan'           => ["{$mt}/siapkan", [], ['superadmin', 'dosen'], 303],
            'GET mata-kuliah/{n}/{n}/salin'              => ["{$mt}/salin", [], ['superadmin', 'dosen'], 200],
            'POST mata-kuliah/{n}/{n}/salin'             => ["{$mt}/salin", ['dari' => (string) $d['tahunLama']], ['superadmin', 'dosen'], 303],
            'POST mata-kuliah/{n}/{n}/pertemuan/{n}'     => ["{$mt}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => 'Judul uji'], ['superadmin', 'dosen'], 303],
            'POST kelas/{n}/jadwal/{n}'                  => ["{$k}/jadwal/3", ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'R1'], ['superadmin', 'dosen'], 303],
            'GET audit'                                  => ['/audit', [], ['superadmin'], 200],
        ];
    }

    /**
     * @return array<string, mixed> dunia() dengan mata kuliah X berisi di tahun lama (sumber salinan)
     */
    private function duniaMatriks(): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahunLama'], 'Lama');

        return $d;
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
        $diuji = array_merge(self::PAKET, self::PUBLIK, array_keys($this->matriks($this->dunia())));
        sort($diuji);
        $this->assertSame($diuji, $this->ruteTerdaftar(), 'Rute di Config/Routes.php dan matriks hak akses tidak sama.');
    }

    public function testSetiapRuteHanyaUntukYangBerhak(): void
    {
        $d      = $this->duniaMatriks();
        $pelaku = ['superadmin' => $d['superadmin'], 'dosen' => $d['pengampuX'], 'mahasiswa' => $d['mhsA']];
        foreach ($this->matriks($d) as $pola => [$jalur, $isian, $boleh, $berhasil]) {
            $post = str_starts_with($pola, 'POST ');
            foreach ($pelaku as $peran => $u) {
                $http    = $this->sebagai($u);
                $sebelum = $this->sidik();
                $r       = $post ? $this->kirim($http, $jalur, $isian) : $http->get($jalur);
                if (in_array($peran, $boleh, true)) {
                    $this->assertSame($berhasil, $r->status, "{$pola} sebagai {$peran}");
                } else {
                    $this->assertSame(403, $r->status, "{$pola} sebagai {$peran}");
                    $this->assertSame($sebelum, $this->sidik(), "{$pola} sebagai {$peran}: penolakan mengubah data");
                }
            }
        }
    }

    public function testTanpaSesiSemuaRuteDitolak(): void
    {
        $d   = $this->duniaMatriks();
        $url = rtrim((string) getenv('APP_URL'), '/');
        foreach ($this->matriks($d) as $pola => [$jalur, $isian]) {
            $sebelum = $this->sidik();
            if (str_starts_with($pola, 'POST ')) {
                // Tanpa sesi tidak ada token CSRF: ditolak filter CSRF atau dialihkan ke halaman masuk.
                $r = $this->tamu()->post($jalur, $isian);
                $this->assertContains($r->status, [302, 303, 307, 403], $pola);
            } else {
                $r = $this->tamu()->get($jalur);
                $this->assertContains($r->status, [302, 303, 307], $pola);
                $this->assertSame((string) getenv('AUTH_LOGIN_URL') . '?next=' . rawurlencode($url . $jalur), $r->header('Location'), $pola);
                $this->assertSame('', trim($r->body), "{$pola}: pengalihan tanpa isi");
            }
            $this->assertSame($sebelum, $this->sidik(), "{$pola} tanpa sesi mengubah data");
        }
    }

    /**
     * Akses aplikasi (KONTRAK.md §4 langkah 4): akun tanpa `lokakelas` di app_access ditolak di
     * setiap rute, apa pun perannya dan apa pun kelasnya — juga akun yang punya akses ke semua
     * aplikasi lain, dan akun yang aksesnya dimatikan.
     */
    public function testTanpaAksesAplikasiSemuaPeranDitolak(): void
    {
        $d = $this->duniaMatriks();
        // Orang yang sama dengan pelaku matriks (pengampu X, mahasiswa XA), tetapi tanpa akses.
        $this->idn->query("UPDATE app_access SET enabled = 0 WHERE app = 'lokakelas' AND user_id IN ('{$d['pengampuX']['id']}', '{$d['mhsA']['id']}')");
        $this->idn->query("DELETE FROM app_access WHERE app = 'lokakelas' AND user_id = '{$d['superadmin']['id']}'");
        $pelaku = ['superadmin, tanpa baris' => $d['superadmin'], 'pengampu, baris dimatikan' => $d['pengampuX'], 'mahasiswa, baris dimatikan' => $d['mhsA']];
        foreach ($this->matriks($d) as $pola => [$jalur, $isian]) {
            foreach ($pelaku as $siapa => $u) {
                $http    = $this->sebagai($u);
                $sebelum = $this->sidik();
                // Token CSRF tidak bisa diambil dari /beranda (403); POST tanpa token juga harus ditolak.
                $r = str_starts_with($pola, 'POST ') ? $http->post($jalur, $isian) : $http->get($jalur);
                $this->assertSame(403, $r->status, "{$pola} sebagai {$siapa}");
                $this->assertStringNotContainsString('UJX101', $r->body, "{$pola} sebagai {$siapa}");
                $this->assertSame($sebelum, $this->sidik(), "{$pola} sebagai {$siapa}: penolakan mengubah data");
            }
        }
    }
}
