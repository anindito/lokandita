<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Berkas\Unggah;
use App\Libraries\Markdown;
use App\Libraries\Pengumuman as Isi;
use App\Libraries\Struktur;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Pengumuman (SPEC-LOKAKELAS.md §9; KONTRAK.md §28), di dua tempat:
 *
 *   /mata-kuliah/{m}/{t}/pengumuman…  pengumuman untuk semua kelas mata kuliah itu, bagi staf yang
 *                                     melihat mata kuliah itu;
 *   /kelas/{k}/pengumuman…            pengumuman mata kuliah DAN milik kelas itu, bagi staf kelas
 *                                     itu dan — hanya yang sudah terbit — bagi mahasiswanya.
 *
 * Setiap fungsi lebih dulu membaca mata kuliah atau kelasnya dari roster dengan syarat
 * App\Policy\Akses (konteks()), lalu membaca pengumumannya TERIKAT ke lingkup itu. Pengumuman
 * atau lampiran milik kelas atau mata kuliah lain, draf, arsip dan yang belum waktunya (bagi
 * mahasiswa), dan id yang tidak ada dijawab sama: "Halaman tidak ditemukan".
 *
 * Tidak ada rute yang menerima id atau kunci dokumen: lampiran hanya keluar lewat pengumumannya,
 * menurut NOMOR-nya di dalam pengumuman itu.
 */
final class Pengumuman extends BaseController
{
    private const PESAN = [
        'dibuat'      => ['sukses', 'Kelas.pengumuman.pesan.dibuat'],
        'disimpan'    => ['sukses', 'Kelas.pengumuman.pesan.disimpan'],
        'sama'        => ['sukses', 'Kelas.pesan.tidakBerubah'],
        'lampiran'    => ['sukses', 'Kelas.pengumuman.pesan.lampiran'],
        'dilepas'     => ['sukses', 'Kelas.pengumuman.pesan.dilepas'],
        'terbitkan'   => ['sukses', 'Kelas.pengumuman.pesan.terbitkan'],
        'jadwalkan'   => ['sukses', 'Kelas.pengumuman.pesan.jadwalkan'],
        'tarik'       => ['sukses', 'Kelas.pengumuman.pesan.tarik'],
        'arsipkan'    => ['sukses', 'Kelas.pengumuman.pesan.arsipkan'],
        'pulihkan'    => ['sukses', 'Kelas.pengumuman.pesan.pulihkan'],
        'sematkan'    => ['sukses', 'Kelas.pengumuman.pesan.sematkan'],
        'lepas_semat' => ['sukses', 'Kelas.pengumuman.pesan.lepas_semat'],
    ];

    /** GET …/pengumuman: staf — semua dalam lingkup, dengan status; mahasiswa — yang terlihat. */
    public function daftar(string $asal, string ...$a): ResponseInterface
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $daftar = Isi::daftar($ctx['matkul'], $ctx['tahun'], $ctx['kelas'], ! $ctx['staf']);
        $ids    = array_map(static fn (array $n): int => (int) $n['id'], $daftar);
        $orang  = UserDirectory::byIds(array_values(array_unique(array_map(static fn (array $n): string => (string) $n['dibuat_oleh'], $daftar))));
        if (! $ctx['staf']) {
            return $this->halaman('pengumuman_daftar_mahasiswa', [
                'judul'  => lang('Kelas.pengumuman.judul'),
                'ctx'    => $ctx,
                'daftar' => $daftar,
                'orang'  => $orang,
                'dibaca' => Isi::sudahDibaca($ids, $this->akses()->identitas()->userId),
            ]);
        }
        $mahasiswa = $ctx['kelas'] === null ? [] : $this->roster()->mahasiswaAktif((int) $ctx['kelas']);

        return $this->halaman('pengumuman_daftar', [
            'judul'           => lang('Kelas.pengumuman.judul'),
            'ctx'             => $ctx,
            'daftar'          => $daftar,
            'orang'           => $orang,
            'dibaca'          => Isi::hitungDibaca($ids, $mahasiswa),
            'jumlahMahasiswa' => count($mahasiswa),
            'bolehTambah'     => self::bolehUbah($ctx, null),
            'disiapkan'       => Struktur::disiapkan($ctx['matkul'], $ctx['tahun']) !== null,
        ]);
    }

    /** GET …/pengumuman/baru?pertemuan=n */
    public function baru(string $asal, string ...$a): ResponseInterface
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, null)) !== null) {
            return $tolak;
        }

        return $this->tampilForm($ctx, [
            'judul'     => '',
            'isi'       => '',
            'pertemuan' => $ctx['kelas'] !== null && preg_match('/^([1-9]|1[0-6])$/', (string) $this->request->getGet('pertemuan')) === 1 ? (string) $this->request->getGet('pertemuan') : '',
        ], []);
    }

    /** POST …/pengumuman: judul, isi, pertemuan (hanya di kelas), dan paling banyak satu berkas. */
    public function buat(string $asal, string ...$a): ResponseInterface
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, null)) !== null) {
            return $tolak;
        }
        $isian = $this->isian();
        $galat = $this->periksa($ctx['kelas'] !== null, $isian);
        if ($galat === [] && Struktur::disiapkan($ctx['matkul'], $ctx['tahun']) === null) {
            $galat[] = lang('Kelas.pengumuman.galat.belumDisiapkan');
        }
        if ($galat !== []) {
            return $this->tampilForm($ctx, $isian, $galat, 422);
        }
        $berkas = null;
        if (Unggah::ada('berkas')) {
            $berkas = $this->terimaBerkas();
            if (is_string($berkas)) {
                return $this->tampilForm($ctx, $isian, [self::pesanUnggah($berkas)], self::statusUnggah($berkas));
            }
        }
        try {
            $id = Isi::buat($ctx['matkul'], $ctx['tahun'], $ctx['kelas'], $isian['judul'], $isian['isi'], $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan'], $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }
        if ($id === null) {
            self::yatim($berkas);

            return $this->tampilForm($ctx, $isian, [lang('Kelas.pengumuman.galat.pertemuan')], 422);
        }

        return redirect()->to($ctx['dasar'] . '/pengumuman/' . $id . '?pesan=dibuat', 303);
    }

    /**
     * GET …/pengumuman/{id}: staf — halaman kelola; mahasiswa — pengumumannya, dan pembukaan ini
     * dicatat sebagai "dibaca" SEBELUM halaman disusun, sehingga lencana di halaman itu sudah berkurang.
     */
    public function lihat(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if ($ctx['staf']) {
            return $this->tampilLihat($ctx, $n, [], null);
        }
        Isi::catatBaca((int) $n['id'], $this->akses()->identitas()->userId, (int) $ctx['kelas']);

        return $this->halaman('pengumuman_mahasiswa', [
            'judul'    => $n['judul'],
            'ctx'      => $ctx,
            'n'        => $n,
            'html'     => Markdown::html((string) $n['isi']),
            'lampiran' => Isi::lampiran((int) $n['id'], false),
            'orang'    => UserDirectory::byIds([(string) $n['dibuat_oleh']]),
        ]);
    }

    /** POST …/pengumuman/{id}: judul, isi, dan — untuk pengumuman kelas — pertemuan. */
    public function ubah(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $n)) !== null) {
            return $tolak;
        }
        $isian = $this->isian();
        $galat = $this->periksa($n['class_id'] !== null, $isian);
        if ($galat !== []) {
            return $this->tampilLihat($ctx, $n, $galat, $isian, 422);
        }
        $hasil = Isi::ubah($n, $isian['judul'], $isian['isi'], $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan']);
        if ($hasil === null) {
            return $this->tampilLihat($ctx, $n, [lang('Kelas.pengumuman.galat.pertemuan')], $isian, 422);
        }

        return redirect()->to($ctx['dasar'] . '/pengumuman/' . (int) $n['id'] . '?pesan=' . ($hasil ? 'disimpan' : 'sama'), 303);
    }

    /**
     * POST …/pengumuman/{id}/status: tindakan = terbitkan | jadwalkan (tanggal, jam WIB) | tarik |
     * arsipkan | pulihkan | sematkan | lepas_semat.
     */
    public function status(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $n)) !== null) {
            return $tolak;
        }
        $tindakan = (string) $this->request->getPost('tindakan');
        $waktu    = null;
        if ($tindakan === 'jadwalkan') {
            $waktu = Wib::keUtc(trim((string) $this->request->getPost('tanggal')), trim((string) $this->request->getPost('jam')));
            if ($waktu === null) {
                return $this->tampilLihat($ctx, $n, [lang('Kelas.pengumuman.galat.waktu')], null, 422);
            }
        }
        $tolak = Isi::ubahStatus($n, $tindakan, $waktu);
        if ($tolak !== null) {
            return $this->tampilLihat($ctx, $n, [lang('Kelas.pengumuman.galat.' . $tolak, [Isi::SEMAT_MAKS])], null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/pengumuman/' . (int) $n['id'] . '?pesan=' . $tindakan, 303);
    }

    /** POST …/pengumuman/{id}/lampiran: menambah SATU lampiran per permintaan. */
    public function lampiranTambah(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $n)) !== null) {
            return $tolak;
        }
        // Batas jumlah ditanya dulu, supaya berkas yang pasti ditolak tidak tertinggal di volume;
        // Isi::tambahLampiran menanyakannya lagi di dalam transaksinya.
        if ((int) $n['jumlah_lampiran'] >= Isi::LAMPIRAN_MAKS) {
            return $this->tampilLihat($ctx, $n, [lang('Kelas.pengumuman.galat.lampiranPenuh', [Isi::LAMPIRAN_MAKS])], null, 422);
        }
        $berkas = $this->terimaBerkas();
        if (is_string($berkas)) {
            return $this->tampilLihat($ctx, $n, [self::pesanUnggah($berkas)], null, self::statusUnggah($berkas));
        }
        try {
            $nomor = Isi::tambahLampiran($n, $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }
        if ($nomor === null) {
            self::yatim($berkas);

            return $this->tampilLihat($ctx, $n, [lang('Kelas.pengumuman.galat.lampiranPenuh', [Isi::LAMPIRAN_MAKS])], null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/pengumuman/' . (int) $n['id'] . '?pesan=lampiran', 303);
    }

    /** POST …/pengumuman/{id}/lampiran/{nomor}/lepas: lampiran tidak tampil lagi; berkasnya tetap ada. */
    public function lampiranLepas(string $asal, string ...$a): ResponseInterface
    {
        $nomor     = (int) array_pop($a);
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $n)) !== null) {
            return $tolak;
        }
        if (! Isi::lepasLampiran($n, $nomor)) {
            return $this->tidakDitemukan('pengumuman_attachment');
        }

        return redirect()->to($ctx['dasar'] . '/pengumuman/' . (int) $n['id'] . '?pesan=dilepas', 303);
    }

    /**
     * GET …/pengumuman/{id}/lampiran/{nomor}: berkasnya. Mahasiswa hanya mendapat lampiran yang
     * masih terpasang, dan pembukaan ini dicatat sebagai "dibaca"; staf juga yang sudah dilepas.
     */
    public function lampiran(string $asal, string ...$a): ResponseInterface
    {
        $nomor     = (int) array_pop($a);
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        foreach (Isi::lampiran((int) $n['id'], $ctx['staf']) as $l) {
            if ((int) $l['nomor'] === $nomor) {
                if (! $ctx['staf']) {
                    Isi::catatBaca((int) $n['id'], $this->akses()->identitas()->userId, (int) $ctx['kelas']);
                }

                return $this->jawabBerkas($l);
            }
        }

        return $this->tidakDitemukan('pengumuman_attachment');
    }

    /** GET /kelas/{k}/pengumuman/{id}/pembaca: siapa di kelas ini yang sudah dan belum membaca. Staf saja. */
    public function pembaca(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $n] = $this->pengumuman($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf'] || $ctx['kelas'] === null) {
            return $this->tidakDitemukan('pengumuman_readers');
        }
        $mahasiswa = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        $orang     = UserDirectory::byIds($mahasiswa);
        usort($mahasiswa, static fn (string $x, string $y): int => [! isset($orang[$x]), $orang[$x]['nomor_induk'] ?? '', $x] <=> [! isset($orang[$y]), $orang[$y]['nomor_induk'] ?? '', $y]);

        return $this->halaman('pengumuman_pembaca', [
            'judul'     => lang('Kelas.pengumuman.pembaca.judul'),
            'ctx'       => $ctx,
            'n'         => $n,
            'mahasiswa' => $mahasiswa,
            'orang'     => $orang,
            'dibaca'    => Isi::pembaca((int) $n['id'], $mahasiswa),
        ]);
    }

    /**
     * Konteks dan satu pengumuman di dalam lingkupnya. Mahasiswa hanya mendapat pengumuman yang
     * terlihat baginya (Isi::TERLIHAT, di dalam kueri).
     *
     * @param list<string> $a
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>}|array{0: ResponseInterface, 1: null}
     */
    private function pengumuman(string $asal, array $a): array
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        $n = Isi::satu((int) ($a[0] ?? 0), $ctx['matkul'], $ctx['tahun'], $ctx['kelas'], ! $ctx['staf']);

        return $n === null ? [$this->tidakDitemukan('pengumuman'), null] : [$ctx, $n];
    }

    /**
     * Bolehkah pengguna ini MENGUBAH pengumuman itu (atau, $n null, membuat pengumuman di konteks
     * ini)? Pengumuman untuk semua kelas: pengampu dan superadmin. Pengumuman kelas: staf yang
     * melihat kelas itu. Keduanya hanya pada tahun akademik aktif, dan pengumuman kelas hanya
     * pada kelas yang tidak diarsipkan.
     *
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $n
     */
    private function tolakUbah(array $ctx, ?array $n): ?ResponseInterface
    {
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('pengumuman');
        }
        $tingkatMatkul = $n === null ? $ctx['kelas'] === null : $n['class_id'] === null;
        if ($tingkatMatkul) {
            if (! $ctx['diampu']) {
                return $this->terlarang('pengumumanMatkul');
            }

            return $ctx['tahunAktif'] ? null : $this->terlarang('hanyaBaca');
        }

        return $ctx['kelasAktif'] ? null : $this->terlarang('hanyaBaca');
    }

    /**
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $n
     */
    private static function bolehUbah(array $ctx, ?array $n): bool
    {
        $tingkatMatkul = $n === null ? $ctx['kelas'] === null : $n['class_id'] === null;

        return $ctx['staf'] && ($tingkatMatkul ? $ctx['diampu'] && $ctx['tahunAktif'] : $ctx['kelasAktif']);
    }

    /**
     * @return array{judul: string, isi: string, pertemuan: string}
     */
    private function isian(): array
    {
        return [
            'judul'     => trim((string) $this->request->getPost('judul')),
            'isi'       => str_replace("\r\n", "\n", (string) $this->request->getPost('isi')),
            'pertemuan' => trim((string) $this->request->getPost('pertemuan')),
        ];
    }

    /**
     * @param bool                                                  $diKelas pengumuman kelas: boleh menunjuk satu pertemuan
     * @param array{judul: string, isi: string, pertemuan: string} $isian
     *
     * @return list<string>
     */
    private function periksa(bool $diKelas, array $isian): array
    {
        $galat = [];
        if ($isian['judul'] === '' || mb_strlen($isian['judul']) > Isi::JUDUL_MAKS) {
            $galat[] = lang('Kelas.pengumuman.galat.judul', [Isi::JUDUL_MAKS]);
        }
        if (trim($isian['isi']) === '' || mb_strlen($isian['isi']) > Markdown::MAKS) {
            $galat[] = lang('Kelas.pengumuman.galat.isi', [Markdown::MAKS]);
        }
        if ($isian['pertemuan'] !== '' && (! $diKelas || preg_match('/^([1-9]|1[0-6])$/', $isian['pertemuan']) !== 1)) {
            $galat[] = lang('Kelas.pengumuman.galat.pertemuan');
        }

        return $galat;
    }

    /**
     * @return array<string, mixed>|string berkas yang sudah tersimpan, atau kode galat
     */
    private function terimaBerkas(): array|string
    {
        if (! Unggah::bolehSekarang($this->akses()->identitas()->userId)) {
            return 'terlalu_sering';
        }

        return Unggah::terima('berkas');
    }

    private static function pesanUnggah(string $kode): string
    {
        return lang($kode === 'terlalu_besar' ? 'Kelas.pengumuman.galat.terlaluBesar' : 'Kelas.unggah.' . $kode, [intdiv(Unggah::MAKS_MATERI, 1024 * 1024)]);
    }

    private static function statusUnggah(string $kode): int
    {
        return match ($kode) {
            'terlalu_besar'  => 413,
            'terlalu_sering' => 429,
            default          => 422,
        };
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $isian
     * @param list<string>         $galat
     */
    private function tampilForm(array $ctx, array $isian, array $galat, int $status = 200): ResponseInterface
    {
        return $this->halaman('pengumuman_form', [
            'judul'     => lang('Kelas.pengumuman.baru'),
            'ctx'       => $ctx,
            'isian'     => $isian,
            'pertemuan' => $ctx['kelas'] === null ? [] : Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'maksMb'    => intdiv(Unggah::MAKS_MATERI, 1024 * 1024),
            'galat'     => $galat,
        ], $status);
    }

    /**
     * Halaman kelola satu pengumuman untuk staf.
     *
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>      $n
     * @param list<string>              $galat
     * @param array<string, mixed>|null $isian isian sunting yang ditolak, untuk ditampilkan lagi
     */
    private function tampilLihat(array $ctx, array $n, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $roster   = $this->roster();
        $lampiran = Isi::lampiran((int) $n['id'], true);
        // "X dari Y": di halaman kelas untuk kelas ini; di halaman mata kuliah untuk tiap kelas yang dilihat pengguna.
        $kelas = $ctx['kelas'] !== null
            ? [['id' => $ctx['kelas'], 'name' => $ctx['namaKelas']]]
            : $roster->daftarKelas($ctx['tahun'], $ctx['matkul']);
        $baca = [];
        foreach ($kelas as $k) {
            $mhs    = $roster->mahasiswaAktif((int) $k['id']);
            $baca[] = ['id' => (int) $k['id'], 'nama' => (string) $k['name'], 'dibaca' => count(Isi::pembaca((int) $n['id'], $mhs)), 'dari' => count($mhs)];
        }

        return $this->halaman('pengumuman_lihat', [
            'judul'     => $n['judul'],
            'ctx'       => $ctx,
            'n'         => $n,
            'lampiran'  => $lampiran,
            'baca'      => $baca,
            'bolehUbah' => self::bolehUbah($ctx, $n),
            'isian'     => $isian ?? ['judul' => $n['judul'], 'isi' => $n['isi'], 'pertemuan' => (string) ($n['pertemuan_nomor'] ?? '')],
            'pertemuan' => $n['class_id'] === null ? [] : Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'html'      => Markdown::html((string) $n['isi']),
            'maksMb'    => intdiv(Unggah::MAKS_MATERI, 1024 * 1024),
            'orang'     => UserDirectory::byIds(array_values(array_unique(array_merge([(string) $n['dibuat_oleh']], array_map(static fn (array $l): string => (string) $l['dibuat_oleh'], $lampiran))))),
            'galat'     => $galat,
            'pesan'     => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }
}
