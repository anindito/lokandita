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
     * Urutannya penting: mata kuliah disiapkan dan disalin dulu (salinan ditolak begitu ada
     * materi), baru pertemuan, jadwal dan materinya.
     *
     * Status boleh berupa daftar: tindakan yang sama diulang oleh peran kedua (mis. mengarsipkan
     * yang sudah diarsipkan) dijawab 422 — yang diuji di sini adalah SIAPA yang sampai ke
     * controller, bukan hasilnya. Unggah versi tanpa berkas dijawab 422 bagi yang berhak.
     *
     * @param array<string, mixed>    $d  dunia()
     * @param array<string, int>|null $id id materi uji (materiMatriks()); null = belum dibuat
     *
     * @return array<string, array{0: string, 1: array<string, mixed>, 2: list<string>, 3: int|list<int>}>
     */
    private function matriks(array $d, ?array $id = null): array
    {
        $mt   = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k    = "/kelas/{$d['kelasXA']}";
        $id   = ($id ?? []) + ['kTeks' => 1, 'kBerkas' => 1, 'kTautan' => 1, 'kStatus' => 1, 'mBerkas' => 1, 'mStatus' => 1, 'gk' => 1, 'gStatus' => 1, 'gm' => 1, 'gmStatus' => 1, 'gg' => 1, 'kg' => 1, 'sk' => 1, 'skMhs' => 1, 'kgMhs' => 1, 'pk' => 1, 'pkStatus' => 1, 'pm' => 1, 'pmStatus' => 1];
        $pk   = "{$k}/pengumuman/{$id['pk']}";
        $pm   = "{$mt}/pengumuman/{$id['pm']}";
        $umum = ['judul' => 'Pengumuman matriks', 'isi' => 'Isi matriks.', 'pertemuan' => ''];
        $mhs  = ['mahasiswa'];
        $g    = "{$k}/tugas/{$id['gk']}";
        $gu   = "{$g}/mahasiswa/{$d['mhsA']['id']}";
        $gg   = "{$k}/tugas/{$id['gg']}/kelompok/{$id['kg']}";
        $sk   = "{$k}/kelompok/{$id['sk']}";
        $sm   = "{$k}/kelompok/{$id['skMhs']}";
        $uuid = '([0-9a-f-]{36})';
        [$tb, $jb] = self::wib('-1 day');
        [$tt, $jt] = self::wib('+1 day');
        [$tp, $jp] = self::wib('+2 day');
        $staf = ['superadmin', 'dosen'];
        $baru = ['jenis' => 'TAUTAN', 'judul' => 'Tautan matriks', 'pertemuan' => '', 'tautan' => 'https://contoh.test/'];

        return [
            'GET beranda'                                => ['/beranda', [], self::PERAN, 200],
            'GET kelas/{n}'                              => [$k, [], self::PERAN, 200],
            'GET mata-kuliah/{n}/{n}'                    => [$mt, [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/siapkan'           => ["{$mt}/siapkan", [], $staf, 303],
            'GET mata-kuliah/{n}/{n}/salin'              => ["{$mt}/salin", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/salin'             => ["{$mt}/salin", ['dari' => (string) $d['tahunLama']], $staf, 303],
            'POST mata-kuliah/{n}/{n}/pertemuan/{n}'     => ["{$mt}/pertemuan/3", ['jenis' => 'BIASA', 'judul' => 'Judul uji'], $staf, 303],
            'POST kelas/{n}/jadwal/{n}'                  => ["{$k}/jadwal/3", ['tanggal' => '2026-12-01', 'mulai' => '08:00', 'selesai' => '09:40', 'ruang' => 'R1'], $staf, 303],
            'GET audit'                                  => ['/audit', [], ['superadmin'], 200],
            // K3 — materi dari sisi kelas. Mahasiswa: hanya melihat, membuka berkas dan tautan yang terbit.
            'GET kelas/{n}/materi/{n}'                   => ["{$k}/materi/{$id['kTeks']}", [], self::PERAN, 200],
            'GET kelas/{n}/materi/{n}/berkas'            => ["{$k}/materi/{$id['kBerkas']}/berkas", [], self::PERAN, 200],
            'GET kelas/{n}/materi/{n}/buka'              => ["{$k}/materi/{$id['kTautan']}/buka", [], self::PERAN, 303],
            'GET kelas/{n}/materi/baru'                  => ["{$k}/materi/baru", [], $staf, 200],
            'POST kelas/{n}/materi'                      => ["{$k}/materi", $baru, $staf, 303],
            'POST kelas/{n}/materi/{n}'                  => ["{$k}/materi/{$id['kTeks']}", ['judul' => 'Teks matriks', 'pertemuan' => '2', 'teks' => 'isi'], $staf, 303],
            'POST kelas/{n}/materi/{n}/versi'            => ["{$k}/materi/{$id['kBerkas']}/versi", [], $staf, 422],
            'POST kelas/{n}/materi/{n}/status'           => ["{$k}/materi/{$id['kStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            'GET kelas/{n}/materi/{n}/jejak'             => ["{$k}/materi/{$id['kBerkas']}/jejak", [], $staf, 200],
            'GET kelas/{n}/materi/{n}/versi/{n}/berkas'  => ["{$k}/materi/{$id['kBerkas']}/versi/1/berkas", [], $staf, 200],
            // K3 — materi tingkat mata kuliah.
            'GET mata-kuliah/{n}/{n}/materi/baru'        => ["{$mt}/materi/baru", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/materi'            => ["{$mt}/materi", $baru, $staf, 303],
            'GET mata-kuliah/{n}/{n}/materi/{n}'         => ["{$mt}/materi/{$id['mBerkas']}", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/materi/{n}'        => ["{$mt}/materi/{$id['mBerkas']}", ['judul' => 'Berkas matriks', 'pertemuan' => '2'], $staf, 303],
            'POST mata-kuliah/{n}/{n}/materi/{n}/versi'  => ["{$mt}/materi/{$id['mBerkas']}/versi", [], $staf, 422],
            'POST mata-kuliah/{n}/{n}/materi/{n}/status' => ["{$mt}/materi/{$id['mStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            'GET mata-kuliah/{n}/{n}/materi/{n}/berkas'  => ["{$mt}/materi/{$id['mBerkas']}/berkas", [], $staf, 200],
            'GET mata-kuliah/{n}/{n}/materi/{n}/versi/{n}/berkas' => ["{$mt}/materi/{$id['mBerkas']}/versi/1/berkas", [], $staf, 200],
            // K4 — tugas dari sisi kelas. Mahasiswa: melihat tugas yang terbuka, mengirim, dan membuka
            // berkas kiriman serta berkas umpan baliknya SENDIRI; ketiga rute terakhir itu khusus mahasiswa.
            'GET kelas/{n}/tugas/{n}'                    => [$g, [], self::PERAN, 200],
            'POST kelas/{n}/tugas/{n}/kiriman'           => ["{$g}/kiriman", ['teks' => 'Jawaban matriks'], $mhs, 303],
            'GET kelas/{n}/tugas/{n}/kiriman/{n}/berkas/{n}' => ["{$g}/kiriman/1/berkas/1", [], $mhs, 200],
            'GET kelas/{n}/tugas/{n}/umpan-balik'        => ["{$g}/umpan-balik", [], $mhs, 200],
            'GET kelas/{n}/tugas/baru'                   => ["{$k}/tugas/baru", [], $staf, 200],
            'POST kelas/{n}/tugas'                       => ["{$k}/tugas", self::TUGAS, $staf, 303],
            'POST kelas/{n}/tugas/csv'                   => ["{$k}/tugas/csv", [], $staf, 200],
            'POST kelas/{n}/tugas/{n}'                   => [$g, self::TUGAS, $staf, 303],
            'POST kelas/{n}/tugas/{n}/status'            => ["{$k}/tugas/{$id['gStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            'POST kelas/{n}/tugas/{n}/waktu'             => ["{$g}/waktu", ['buka_tanggal' => $tb, 'buka_jam' => $jb, 'tenggat_tanggal' => $tt, 'tenggat_jam' => $jt], $staf, 303],
            'POST kelas/{n}/tugas/{n}/rilis'             => ["{$g}/rilis", ['tindakan' => 'rilis'], $staf, 303],
            'POST kelas/{n}/tugas/{n}/csv'               => ["{$g}/csv", [], $staf, 200],
            'POST kelas/{n}/tugas/{n}/zip'               => ["{$g}/zip", [], $staf, 200],
            "GET kelas/{n}/tugas/{n}/mahasiswa/{$uuid}"  => [$gu, [], $staf, 200],
            "POST kelas/{n}/tugas/{n}/mahasiswa/{$uuid}/nilai" => ["{$gu}/nilai", ['skor' => '80', 'umpan_balik' => 'Baik'], $staf, 303],
            "POST kelas/{n}/tugas/{n}/mahasiswa/{$uuid}/perpanjangan" => ["{$gu}/perpanjangan", ['tanggal' => $tp, 'jam' => $jp, 'alasan' => 'Alasan matriks'], $staf, 303],
            "GET kelas/{n}/tugas/{n}/mahasiswa/{$uuid}/kiriman/{n}/berkas/{n}" => ["{$gu}/kiriman/1/berkas/1", [], $staf, 200],
            "GET kelas/{n}/tugas/{n}/mahasiswa/{$uuid}/umpan-balik" => ["{$gu}/umpan-balik", [], $staf, 200],
            // K4b — tugas kelompok per kelompok (staf kelas itu).
            'GET kelas/{n}/tugas/{n}/kelompok/{n}'       => [$gg, [], $staf, 200],
            'POST kelas/{n}/tugas/{n}/kelompok/{n}/nilai' => ["{$gg}/nilai", ['skor' => '85', 'umpan_balik' => 'Baik'], $staf, 303],
            'POST kelas/{n}/tugas/{n}/kelompok/{n}/penyesuaian' => ["{$gg}/penyesuaian", ['user' => (string) $d['mhsA']['id'], 'skor' => '70', 'alasan' => 'Alasan matriks'], $staf, 303],
            'POST kelas/{n}/tugas/{n}/kelompok/{n}/perpanjangan' => ["{$gg}/perpanjangan", ['tanggal' => $tp, 'jam' => $jp, 'alasan' => 'Alasan matriks'], $staf, 303],
            'GET kelas/{n}/tugas/{n}/kelompok/{n}/kiriman/{n}/berkas/{n}' => ["{$gg}/kiriman/1/berkas/1", [], $staf, 200],
            'GET kelas/{n}/tugas/{n}/kelompok/{n}/umpan-balik' => ["{$gg}/umpan-balik", [], $staf, 200],
            // K4b — set kelompok kelas. Mahasiswa: melihat, dan mendaftar selama pendaftaran terbuka.
            'GET kelas/{n}/kelompok'                     => ["{$k}/kelompok", [], self::PERAN, 200],
            'GET kelas/{n}/kelompok/{n}'                 => [$sk, [], self::PERAN, 200],
            'POST kelas/{n}/kelompok'                    => ["{$k}/kelompok", ['nama' => 'Set dari matriks'], $staf, [303, 422]],
            'POST kelas/{n}/kelompok/{n}'                => [$sk, ['nama' => 'Set matriks'], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/pendaftaran'    => ["{$sk}/pendaftaran", ['tindakan' => 'buka', 'tanggal' => $tp, 'jam' => $jp, 'maks' => '5'], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/grup'           => ["{$sk}/grup", ['jumlah' => '1'], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/acak'           => ["{$sk}/acak", ['cara' => 'ada'], $staf, [303, 422]],
            'POST kelas/{n}/kelompok/{n}/anggota'        => ["{$sk}/anggota", ['user' => (string) $d['mhsA']['id'], 'grup' => (string) $id['kg']], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/grup/{n}'       => ["{$sk}/grup/{$id['kg']}", ['nama' => 'Kelompok matriks'], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/grup/{n}/ketua' => ["{$sk}/grup/{$id['kg']}/ketua", ['user' => (string) $d['mhsA']['id']], $staf, 303],
            'POST kelas/{n}/kelompok/{n}/buat'           => ["{$sm}/buat", ['nama' => 'Tim matriks'], $mhs, 303],
            'POST kelas/{n}/kelompok/{n}/ketua'          => ["{$sm}/ketua", ['user' => (string) $d['mhsA']['id']], $mhs, 303],
            'POST kelas/{n}/kelompok/{n}/gabung'         => ["{$sm}/gabung", ['grup' => (string) $id['kgMhs']], $mhs, 422],
            'POST kelas/{n}/kelompok/{n}/keluar'         => ["{$sm}/keluar", [], $mhs, 303],
            // K4 — tugas tingkat mata kuliah.
            'GET mata-kuliah/{n}/{n}/tugas/baru'         => ["{$mt}/tugas/baru", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/tugas'             => ["{$mt}/tugas", self::TUGAS, $staf, 303],
            'GET mata-kuliah/{n}/{n}/tugas/{n}'          => ["{$mt}/tugas/{$id['gm']}", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/tugas/{n}'         => ["{$mt}/tugas/{$id['gm']}", ['judul' => 'Tugas matriks'] + self::TUGAS, $staf, 303],
            'POST mata-kuliah/{n}/{n}/tugas/{n}/status'  => ["{$mt}/tugas/{$id['gmStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            // K5 — pengumuman dari sisi kelas. Mahasiswa: daftar, satu pengumuman dan lampirannya, yang terbit saja.
            'GET kelas/{n}/pengumuman'                   => ["{$k}/pengumuman", [], self::PERAN, 200],
            'GET kelas/{n}/pengumuman/{n}'               => [$pk, [], self::PERAN, 200],
            'GET kelas/{n}/pengumuman/{n}/lampiran/{n}'  => ["{$pk}/lampiran/1", [], self::PERAN, 200],
            'GET kelas/{n}/pengumuman/baru'              => ["{$k}/pengumuman/baru", [], $staf, 200],
            'POST kelas/{n}/pengumuman'                  => ["{$k}/pengumuman", $umum, $staf, 303],
            'POST kelas/{n}/pengumuman/{n}'              => [$pk, ['pertemuan' => '2'] + $umum, $staf, 303],
            'POST kelas/{n}/pengumuman/{n}/status'       => ["{$k}/pengumuman/{$id['pkStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            'POST kelas/{n}/pengumuman/{n}/lampiran'     => ["{$pk}/lampiran", [], $staf, 422],
            // Lampiran yang sudah dilepas peran pertama tidak ada lagi untuk dilepas peran kedua: 404.
            'POST kelas/{n}/pengumuman/{n}/lampiran/{n}/lepas' => ["{$pk}/lampiran/2/lepas", [], $staf, [303, 404]],
            'GET kelas/{n}/pengumuman/{n}/pembaca'       => ["{$pk}/pembaca", [], $staf, 200],
            // K5 — pengumuman untuk semua kelas sebuah mata kuliah.
            'GET mata-kuliah/{n}/{n}/pengumuman'         => ["{$mt}/pengumuman", [], $staf, 200],
            'GET mata-kuliah/{n}/{n}/pengumuman/baru'    => ["{$mt}/pengumuman/baru", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/pengumuman'        => ["{$mt}/pengumuman", $umum, $staf, 303],
            'GET mata-kuliah/{n}/{n}/pengumuman/{n}'     => [$pm, [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/pengumuman/{n}'    => [$pm, $umum, $staf, 303],
            'POST mata-kuliah/{n}/{n}/pengumuman/{n}/status' => ["{$mt}/pengumuman/{$id['pmStatus']}/status", ['tindakan' => 'arsipkan'], $staf, [303, 422]],
            'POST mata-kuliah/{n}/{n}/pengumuman/{n}/lampiran' => ["{$pm}/lampiran", [], $staf, 422],
            'POST mata-kuliah/{n}/{n}/pengumuman/{n}/lampiran/{n}/lepas' => ["{$pm}/lampiran/2/lepas", [], $staf, [303, 404]],
            'GET mata-kuliah/{n}/{n}/pengumuman/{n}/lampiran/{n}' => ["{$pm}/lampiran/1", [], $staf, 200],
            // K3 — ekspor data sendiri: setiap pengguna, miliknya sendiri saja.
            'GET data-saya'                              => ['/data-saya', [], self::PERAN, 200],
            'POST data-saya/unduh'                       => ['/data-saya/unduh', [], self::PERAN, 200],
            // K6 — presensi. Mahasiswa hanya rekapnya sendiri (alamat yang sama dengan rekap kelas staf).
            // Lembar pertemuan 3 dibuka peran pertama; peran kedua mendapat "sudah dibuka" (303 juga).
            'GET kelas/{n}/presensi'                     => ["{$k}/presensi", [], self::PERAN, 200],
            'POST kelas/{n}/presensi/{n}'                => ["{$k}/presensi/3", ['tanggal' => self::wib('now')[0]], $staf, 303],
            'GET kelas/{n}/presensi/{n}'                 => ["{$k}/presensi/3", [], $staf, 200],
            'POST kelas/{n}/presensi/{n}/semua-hadir'    => ["{$k}/presensi/3/semua-hadir", [], $staf, 303],
            "POST kelas/{n}/presensi/{n}/mahasiswa/{$uuid}" => ["{$k}/presensi/3/mahasiswa/{$d['mhsA']['id']}", ['status' => 'IZIN', 'keterangan' => 'Lomba'], $staf, 303],
            'POST kelas/{n}/presensi/{n}/tanggal'        => ["{$k}/presensi/3/tanggal", ['tanggal' => self::wib('-1 day')[0]], $staf, 303],
            'GET kelas/{n}/presensi/{n}/riwayat'         => ["{$k}/presensi/3/riwayat", [], $staf, 200],
            "GET kelas/{n}/presensi/mahasiswa/{$uuid}"   => ["{$k}/presensi/mahasiswa/{$d['mhsA']['id']}", [], $staf, 200],
            'POST kelas/{n}/presensi/csv'                => ["{$k}/presensi/csv", [], $staf, 200],
            'POST mata-kuliah/{n}/{n}/ambang'            => ["{$mt}/ambang", ['ambang' => '75'], $staf, 303],
        ];
    }

    /**
     * Materi uji untuk matriks, dibuat LEWAT APLIKASI oleh superadmin sesudah baris salin selesai:
     * di kelas XA sebuah teks, berkas dan tautan yang terbit dan satu materi untuk diubah
     * statusnya; di mata kuliah X sebuah berkas terbit dan satu materi untuk diubah statusnya.
     *
     * @param array<string, mixed> $d
     *
     * @return array<string, int>
     */
    private function materiMatriks(array $d): array
    {
        $admin = $this->sebagai($d['superadmin']);
        $mt    = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k     = "/kelas/{$d['kelasXA']}";

        return [
            'kTeks'   => $this->buatMateri($admin, $k, 'TEKS', ['teks' => 'isi'], null, true),
            'kBerkas' => $this->buatMateri($admin, $k, 'BERKAS', [], ['m.pdf', self::pdf()], true),
            'kTautan' => $this->buatMateri($admin, $k, 'TAUTAN', ['tautan' => 'https://contoh.test/'], null, true),
            'kStatus' => $this->buatMateri($admin, $k, 'TEKS', ['teks' => 'isi']),
            'mBerkas' => $this->buatMateri($admin, $mt, 'BERKAS', [], ['m.pdf', self::pdf()], true),
            'mStatus' => $this->buatMateri($admin, $mt, 'TEKS', ['teks' => 'isi']),
        ];
    }

    /**
     * Tugas uji untuk matriks, dibuat LEWAT APLIKASI: di kelas XA sebuah tugas yang terbuka, dengan
     * satu kiriman berberkas dari mahasiswa XA, nilai dengan berkas umpan balik, dan nilai yang
     * sudah dirilis; satu tugas kelas dan satu tugas mata kuliah untuk diubah statusnya; satu
     * tugas mata kuliah yang terbit.
     *
     * @param array<string, mixed> $d
     *
     * @return array<string, int>
     */
    private function tugasMatriks(array $d): array
    {
        $admin = $this->sebagai($d['superadmin']);
        $mt    = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $k     = "/kelas/{$d['kelasXA']}";
        $gk    = $this->buatTugas($admin, $k, [], true);
        $this->bukaTugas($gk, $d['kelasXA']);
        $this->assertSame(303, $this->unggahBanyak($this->sebagai($d['mhsA']), "{$k}/tugas/{$gk}/kiriman", ['teks' => 'x'], [['m.pdf', self::pdf()]])->status);
        $this->assertSame(303, $this->unggah($admin, "{$k}/tugas/{$gk}/mahasiswa/{$d['mhsA']['id']}/nilai", ['skor' => '80', 'umpan_balik' => 'Baik'], 'u.pdf', self::pdf())->status);
        $this->assertSame(303, $this->kirim($admin, "{$k}/tugas/{$gk}/rilis", ['tindakan' => 'rilis'])->status);

        return ['gk' => $gk, 'gStatus' => $this->buatTugas($admin, $k), 'gm' => $this->buatTugas($admin, $mt, [], true), 'gmStatus' => $this->buatTugas($admin, $mt)];
    }

    /**
     * Kelompok uji untuk matriks, dibuat LEWAT APLIKASI di kelas XA: set `sk` dengan satu kelompok
     * (`kg`) berisi mahasiswa A, dan tugas kelompok `gg` yang memakainya, dengan kiriman berberkas
     * dan nilai berberkas umpan balik; dan set `skMhs` yang pendaftarannya terbuka dengan satu
     * kelompok kosong (`kgMhs`), untuk rute mahasiswa.
     *
     * @param array<string, mixed> $d
     *
     * @return array<string, int>
     */
    private function kelompokMatriks(array $d): array
    {
        $admin = $this->sebagai($d['superadmin']);
        $k     = "/kelas/{$d['kelasXA']}";
        $id    = [];
        foreach (['sk' => 'Set matriks', 'skMhs' => 'Set daftar matriks'] as $kunci => $nama) {
            $id[$kunci] = $this->buatSet($admin, $d['kelasXA'], $nama);
            $this->assertSame(303, $this->kirim($admin, "{$k}/kelompok/{$id[$kunci]}/grup", ['jumlah' => '1'])->status);
            $id[$kunci === 'sk' ? 'kg' : 'kgMhs'] = (int) $this->db->query("SELECT id FROM kelompok WHERE set_id = {$id[$kunci]}")->fetch_assoc()['id'];
        }
        $this->assertSame(303, $this->kirim($admin, "{$k}/kelompok/{$id['sk']}/anggota", ['user' => (string) $d['mhsA']['id'], 'grup' => (string) $id['kg']])->status);
        [$t, $j] = self::wib('+2 day');
        $this->assertSame(303, $this->kirim($admin, "{$k}/kelompok/{$id['skMhs']}/pendaftaran", ['tindakan' => 'buka', 'tanggal' => $t, 'jam' => $j])->status);
        $id['gg'] = $this->buatTugas($admin, $k, ['judul' => 'Tugas kelompok matriks', 'mode' => 'KELOMPOK'], true);
        $this->bukaTugas($id['gg'], $d['kelasXA'], '-1 day', '+1 day', null, $id['sk']);
        $g = "{$k}/tugas/{$id['gg']}";
        $this->assertSame(303, $this->unggahBanyak($this->sebagai($d['mhsA']), "{$g}/kiriman", ['teks' => 'x'], [['k.pdf', self::pdf()]])->status);
        $this->assertSame(303, $this->unggah($admin, "{$g}/kelompok/{$id['kg']}/nilai", ['skor' => '80', 'umpan_balik' => 'Baik'], 'u.pdf', self::pdf())->status);

        return $id;
    }

    /**
     * Pengumuman uji untuk matriks, dibuat LEWAT APLIKASI: di kelas XA dan di mata kuliah X masing-
     * masing satu yang terbit dengan dua lampiran (nomor 1 dibuka, nomor 2 dilepas) dan satu draf
     * untuk diubah statusnya.
     *
     * @param array<string, mixed> $d
     *
     * @return array<string, int>
     */
    private function pengumumanMatriks(array $d): array
    {
        $admin = $this->sebagai($d['superadmin']);
        $id    = [];
        foreach (['pk' => "/kelas/{$d['kelasXA']}", 'pm' => "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}"] as $kunci => $dasar) {
            $id[$kunci] = $this->buatPengumuman($admin, $dasar, [], true, ['satu.pdf', self::pdf('satu')]);
            $this->assertSame(303, $this->unggah($admin, "{$dasar}/pengumuman/{$id[$kunci]}/lampiran", [], 'dua.pdf', self::pdf('dua'))->status);
            $id[$kunci . 'Status'] = $this->buatPengumuman($admin, $dasar);
        }

        return $id;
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
        $id     = [];
        foreach (array_keys($this->matriks($d)) as $pola) {
            if (! isset($id['kTeks']) && str_contains($pola, 'materi')) {
                $id += $this->materiMatriks($d);
            }
            if (! isset($id['gk']) && str_contains($pola, 'tugas')) {
                $id += $this->tugasMatriks($d);
            }
            if (! isset($id['sk']) && str_contains($pola, 'kelompok')) {
                $id += $this->kelompokMatriks($d);
            }
            if (! isset($id['pk']) && str_contains($pola, 'pengumuman')) {
                $id += $this->pengumumanMatriks($d);
            }
            [$jalur, $isian, $boleh, $berhasil] = $this->matriks($d, $id)[$pola];
            $post = str_starts_with($pola, 'POST ');
            foreach ($pelaku as $peran => $u) {
                $http    = $this->sebagai($u);
                $sebelum = $this->sidik();
                $r       = $post ? $this->kirim($http, $jalur, $isian) : $http->get($jalur);
                if (in_array($peran, $boleh, true)) {
                    $this->assertContains($r->status, (array) $berhasil, "{$pola} sebagai {$peran}");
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
