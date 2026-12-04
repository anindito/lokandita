<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Kelompok as Isi;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Set kelompok sebuah kelas (SPEC-LOKAKELAS.md §8; KONTRAK.md §29): /kelas/{k}/kelompok…
 *
 * Kelasnya lebih dulu dibaca dari roster dengan syarat App\Policy\Akses (konteks()), lalu set
 * dibaca TERIKAT ke kelas itu, dan kelompok terikat ke set itu. Set atau kelompok kelas lain dan
 * id yang tidak ada dijawab sama: "Halaman tidak ditemukan".
 *
 * Staf kelas itu (pengampu, pengajar kelas, superadmin) membuat set dan kelompok, membagi acak,
 * memindahkan anggota, membuka dan menutup pendaftaran. Mahasiswa kelas itu, selama pendaftaran
 * terbuka, membuat kelompok, bergabung, keluar dan memilih ketua kelompoknya sendiri.
 *
 * Yang dilihat mahasiswa: nama anggota kelompoknya sendiri; selama pendaftaran terbuka juga nama
 * dan jumlah anggota kelompok lain di set itu — tidak pernah nama anggota kelompok lain.
 */
final class Kelompok extends BaseController
{
    private const PESAN = [
        'setDibuat'  => ['sukses', 'Kelas.kelompok.pesan.setDibuat'],
        'disimpan'   => ['sukses', 'Kelas.kelompok.pesan.disimpan'],
        'sama'       => ['sukses', 'Kelas.pesan.tidakBerubah'],
        'dibuka'     => ['sukses', 'Kelas.kelompok.pesan.dibuka'],
        'ditutup'    => ['sukses', 'Kelas.kelompok.pesan.ditutup'],
        'ditambah'   => ['sukses', 'Kelas.kelompok.pesan.ditambah'],
        'diacak'     => ['sukses', 'Kelas.kelompok.pesan.diacak'],
        'dipindah'   => ['sukses', 'Kelas.kelompok.pesan.dipindah'],
        'ketua'      => ['sukses', 'Kelas.kelompok.pesan.ketua'],
        'bergabung'  => ['sukses', 'Kelas.kelompok.pesan.bergabung'],
        'keluar'     => ['sukses', 'Kelas.kelompok.pesan.keluar'],
    ];

    /** GET /kelas/{k}/kelompok: set kelompok kelas itu. */
    public function daftar(string $k): ResponseInterface
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->tampilDaftar($ctx, [], '');
    }

    /** POST /kelas/{k}/kelompok: staf membuat set baru. */
    public function buatSet(string $k): ResponseInterface
    {
        $ctx = $this->kelasStaf($k);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $nama = self::nama('nama');
        if ($nama === '' || mb_strlen($nama) > Isi::NAMA_SET_MAKS) {
            return $this->tampilDaftar($ctx, [lang('Kelas.kelompok.galat.namaSet', [Isi::NAMA_SET_MAKS])], $nama, 422);
        }
        $id = Isi::buatSet($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], $nama);
        if ($id === null) {
            return $this->tampilDaftar($ctx, [lang('Kelas.kelompok.galat.namaSetDipakai')], $nama, 422);
        }

        return redirect()->to($ctx['dasar'] . '/kelompok/' . $id . '?pesan=setDibuat', 303);
    }

    /** GET /kelas/{k}/kelompok/{s}: satu set — staf mengelola, mahasiswa melihat dan (bila terbuka) mendaftar. */
    public function lihat(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->tampil($ctx, $set, []);
    }

    /** POST /kelas/{k}/kelompok/{s}: staf mengubah nama set. */
    public function ubahSet(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $nama = self::nama('nama');
        if ($nama === '' || mb_strlen($nama) > Isi::NAMA_SET_MAKS) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.namaSet', [Isi::NAMA_SET_MAKS])], 422);
        }
        $hasil = Isi::ubahSet($set, $nama);
        if ($hasil === 'nama') {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.namaSetDipakai')], 422);
        }

        return $this->kembali($ctx, $set, $hasil === 'sama' ? 'sama' : 'disimpan');
    }

    /** POST …/pendaftaran: tindakan=buka (tanggal, jam WIB, min, maks, jumlah) atau tindakan=tutup. */
    public function pendaftaran(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if ((string) $this->request->getPost('tindakan') === 'tutup') {
            return $this->kembali($ctx, $set, Isi::pendaftaran($set, null) === 'ok' ? 'ditutup' : 'sama');
        }
        $tutup = Wib::keUtc(trim((string) $this->request->getPost('tanggal')), trim((string) $this->request->getPost('jam')));
        $galat = [];
        if ($tutup === null) {
            $galat[] = lang('Kelas.kelompok.galat.waktuTutup');
        }
        $batas = [];
        foreach (['min' => Isi::UKURAN_MAKS, 'maks' => Isi::UKURAN_MAKS, 'jumlah' => Isi::JUMLAH_MAKS] as $x => $atas) {
            $v         = trim((string) $this->request->getPost($x));
            $batas[$x] = $v === '' ? null : (int) $v;
            if ($v !== '' && (! ctype_digit($v) || (int) $v < 1 || (int) $v > $atas)) {
                $galat[] = lang('Kelas.kelompok.galat.' . $x, [$atas]);
            }
        }
        if ($galat === [] && $batas['min'] !== null && $batas['maks'] !== null && $batas['min'] > $batas['maks']) {
            $galat[] = lang('Kelas.kelompok.galat.minMaks');
        }
        if ($galat === [] && Isi::pendaftaran($set, $tutup, $batas['min'], $batas['maks'], $batas['jumlah']) === 'waktuLampau') {
            $galat[] = lang('Kelas.kelompok.galat.waktuTutup');
        }

        return $galat === [] ? $this->kembali($ctx, $set, 'dibuka') : $this->tampil($ctx, $set, $galat, 422);
    }

    /** POST …/grup: staf menambah `jumlah` kelompok kosong. */
    public function tambahGrup(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $n = trim((string) $this->request->getPost('jumlah'));
        if (! ctype_digit($n) || (int) $n < 1 || (int) $n + (int) $set['jumlah_kelompok'] > Isi::JUMLAH_MAKS) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.jumlah', [Isi::JUMLAH_MAKS])], 422);
        }
        Isi::tambahGrup($set, (int) $n);

        return $this->kembali($ctx, $set, 'ditambah');
    }

    /** POST …/acak: cara=baru (ukuran) atau cara=ada; hanya mahasiswa yang belum berkelompok yang dibagi. */
    public function acak(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $cara   = (string) $this->request->getPost('cara') === 'ada' ? 'ada' : 'baru';
        $ukuran = trim((string) $this->request->getPost('ukuran'));
        $aktif  = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        if ($cara === 'baru' && (! ctype_digit($ukuran) || (int) $ukuran < 1 || (int) $ukuran > Isi::UKURAN_MAKS
            || (int) $set['jumlah_kelompok'] + intdiv(count($aktif), max(1, (int) $ukuran)) + 1 > Isi::JUMLAH_MAKS)) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.ukuran', [Isi::UKURAN_MAKS])], 422);
        }
        $hasil = Isi::acak($set, $cara, max(1, (int) $ukuran), $aktif);
        if (is_string($hasil)) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.acak.' . $hasil)], 422);
        }

        return $this->kembali($ctx, $set, 'diacak');
    }

    /** POST …/grup/{g}: staf mengubah nama kelompok. */
    public function ubahGrup(string $k, string $s, string $g): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $nama = self::nama('nama');
        if ($nama === '' || mb_strlen($nama) > Isi::NAMA_MAKS) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.nama', [Isi::NAMA_MAKS])], 422);
        }

        return match (Isi::ubahGrup($set, (int) $g, $nama)) {
            'tidakAda' => $this->tidakDitemukan('group'),
            'nama'     => $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.namaDipakai')], 422),
            'sama'     => $this->kembali($ctx, $set, 'sama'),
            default    => $this->kembali($ctx, $set, 'disimpan'),
        };
    }

    /** POST …/grup/{g}/ketua: staf memilih ketua (user; kosong = tanpa ketua). */
    public function ketua(string $k, string $s, string $g): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $user = (string) $this->request->getPost('user');

        return match (Isi::aturKetua($set, (int) $g, $user === '' ? null : $user)) {
            'tidakAda' => $this->tidakDitemukan('group'),
            'sama'     => $this->kembali($ctx, $set, 'sama'),
            default    => $this->kembali($ctx, $set, 'ketua'),
        };
    }

    /** POST …/anggota: staf menempatkan mahasiswa AKTIF kelas itu (user) ke kelompok (grup; kosong = keluarkan). */
    public function anggota(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $user = (string) $this->request->getPost('user');
        $grup = trim((string) $this->request->getPost('grup'));
        // Mahasiswa kelas lain dijawab seperti id yang tidak ada.
        if (! in_array($user, $this->roster()->mahasiswaAktif((int) $ctx['kelas']), true) || ($grup !== '' && ! ctype_digit($grup))) {
            return $this->tidakDitemukan('group_member');
        }

        return match (Isi::tempatkan($set, $user, $grup === '' ? null : (int) $grup)) {
            'tidakAda' => $this->tidakDitemukan('group'),
            'sama'     => $this->kembali($ctx, $set, 'sama'),
            default    => $this->kembali($ctx, $set, 'dipindah'),
        };
    }

    /** POST …/buat: MAHASISWA membuat kelompok (nama) dan menjadi anggotanya. */
    public function buatSendiri(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $nama = self::nama('nama');
        if ($nama === '' || mb_strlen($nama) > Isi::NAMA_MAKS) {
            return $this->tampil($ctx, $set, [lang('Kelas.kelompok.galat.nama', [Isi::NAMA_MAKS])], 422);
        }

        return $this->hasilMahasiswa($ctx, $set, Isi::buatSendiri($set, $this->akses()->identitas()->userId, $nama), 'bergabung');
    }

    /** POST …/gabung: MAHASISWA bergabung ke kelompok (grup) yang belum penuh. */
    public function gabung(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $hasil = Isi::gabung($set, $this->akses()->identitas()->userId, (int) $this->request->getPost('grup'), $this->roster()->mahasiswaAktif((int) $ctx['kelas']));

        return $hasil === 'tidakAda' ? $this->tidakDitemukan('group') : $this->hasilMahasiswa($ctx, $set, $hasil, 'bergabung');
    }

    /** POST …/keluar: MAHASISWA keluar dari kelompoknya. */
    public function keluar(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->hasilMahasiswa($ctx, $set, Isi::keluar($set, $this->akses()->identitas()->userId), 'keluar');
    }

    /** POST …/ketua: MAHASISWA memilih ketua kelompoknya sendiri (user; kosong = tanpa ketua). */
    public function pilihKetua(string $k, string $s): ResponseInterface
    {
        [$ctx, $set] = $this->set($k, $s);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $user  = (string) $this->request->getPost('user');
        $hasil = Isi::pilihKetua($set, $this->akses()->identitas()->userId, $user === '' ? null : $user);

        return $hasil === 'tidakAda' ? $this->tidakDitemukan('group_member') : $this->hasilMahasiswa($ctx, $set, $hasil === 'berubah' ? 'ok' : $hasil, 'ketua');
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $set
     */
    private function hasilMahasiswa(array $ctx, array $set, string $hasil, string $pesan): ResponseInterface
    {
        if ($hasil === 'ok' || $hasil === 'sama') {
            return $this->kembali($ctx, $set, $hasil === 'sama' ? 'sama' : $pesan);
        }

        // Keadaan terbaru (set mungkin baru saja terkunci atau kelompoknya baru saja penuh).
        return $this->tampil($ctx, Isi::set((int) $set['id'], (int) $ctx['kelas']) ?? $set, [lang('Kelas.kelompok.galat.mhs.' . $hasil)], $hasil === 'tutup' ? 403 : 422);
    }

    /**
     * Kelas untuk STAF yang akan menulis: mahasiswa tidak sampai ke sini (filter rute); kelas yang
     * tidak bisa ditulis (tahun tidak aktif, diarsipkan) ditolak.
     *
     * @return array<string, mixed>|ResponseInterface
     */
    private function kelasStaf(string $k): array|ResponseInterface
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $ctx['kelasAktif'] ? $ctx : $this->terlarang('hanyaBaca');
    }

    /**
     * Kelas dari roster, lalu set TERIKAT ke kelas itu. Siapa yang boleh memakai rute mana (staf
     * atau mahasiswa) diputuskan filter rute; untuk permintaan yang menulis, kelasnya harus bisa ditulis.
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>}|array{0: ResponseInterface, 1: null}
     */
    private function set(string $k, string $s): array
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        $set = Isi::set((int) $s, (int) $ctx['kelas']);
        if ($set === null) {
            return [$this->tidakDitemukan('group_set'), null];
        }
        if ($this->request->is('post') && ! $ctx['kelasAktif']) {
            return [$this->terlarang('hanyaBaca'), null];
        }

        return [$ctx, $set];
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $set
     */
    private function kembali(array $ctx, array $set, string $pesan): ResponseInterface
    {
        return redirect()->to($ctx['dasar'] . '/kelompok/' . (int) $set['id'] . '?pesan=' . $pesan, 303);
    }

    private static function nama(string $isian): string
    {
        return trim((string) preg_replace('/\s+/u', ' ', (string) service('request')->getPost($isian)));
    }

    /**
     * @param array<string, mixed> $ctx
     * @param list<string>         $galat
     */
    private function tampilDaftar(array $ctx, array $galat, string $nama, int $status = 200): ResponseInterface
    {
        $set    = Isi::daftarSet((int) $ctx['kelas']);
        $userId = $this->akses()->identitas()->userId;
        $milik  = [];
        if (! $ctx['staf']) {
            foreach ($set as $s) {
                $id = Isi::milik((int) $s['id'], $userId);
                foreach ($id === null ? [] : Isi::grup((int) $s['id']) as $g) {
                    if ((int) $g['id'] === $id) {
                        $milik[(int) $s['id']] = (string) $g['nama'];
                    }
                }
            }
        }

        return $this->halaman('kelompok_daftar', [
            'judul' => lang('Kelas.kelompok.judul'),
            'ctx'   => $ctx,
            'set'   => $set,
            'milik' => $milik,
            'nama'  => $nama,
            'galat' => $galat,
        ], $status);
    }

    /**
     * Satu set. Untuk mahasiswa, nama orang yang dikirim ke tampilan HANYA anggota kelompoknya
     * sendiri; kelompok lain hanya nama dan jumlah anggota, dan hanya selama pendaftaran terbuka.
     *
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $set
     * @param list<string>         $galat
     */
    private function tampil(array $ctx, array $set, array $galat, int $status = 200): ResponseInterface
    {
        $aktif   = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        $anggota = Isi::anggota((int) $set['id'], $aktif);
        $grup    = Isi::grup((int) $set['id']);
        $data    = ['judul' => $set['nama'], 'ctx' => $ctx, 'set' => $set, 'galat' => $galat, 'pesan' => $this->pesanDariQuery(self::PESAN), 'bolehKelas' => (bool) $ctx['kelasAktif']];
        if ($ctx['staf']) {
            $orang = UserDirectory::byIds($aktif);
            usort($aktif, static fn (string $a, string $b): int => strcmp(($orang[$a]['nomor_induk'] ?? '') . $a, ($orang[$b]['nomor_induk'] ?? '') . $b));

            return $this->halaman('kelompok_lihat', $data + [
                'grup' => $grup, 'anggota' => $anggota, 'orang' => $orang,
                'belum' => array_values(array_diff($aktif, array_merge([], ...array_values($anggota)))),
            ], $status);
        }
        $userId = $this->akses()->identitas()->userId;
        $milik  = Isi::milik((int) $set['id'], $userId);
        $daftar = [];
        foreach ($grup as $g) {
            $id = (int) $g['id'];
            if ($id === $milik || (int) $set['terbuka'] === 1) {
                $daftar[] = ['id' => $id, 'nama' => (string) $g['nama'], 'jumlah' => count($anggota[$id] ?? []), 'milik' => $id === $milik, 'ketua' => $id === $milik ? $g['ketua_user_id'] : null];
            }
        }

        return $this->halaman('kelompok_mahasiswa', $data + [
            'grup' => $daftar, 'milik' => $milik, 'saya' => $userId,
            'teman' => $milik === null ? [] : ($anggota[$milik] ?? []),
            'orang' => $milik === null ? [] : UserDirectory::byIds($anggota[$milik] ?? []),
        ], $status);
    }
}
