<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Berkas\Jenis;
use App\Libraries\Berkas\Penyimpanan;
use App\Libraries\Berkas\Unggah;
use App\Libraries\Markdown;
use App\Libraries\Materi as Isi;
use App\Libraries\Struktur;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\Log;
use Lokandita\Auth\UserDirectory;

/**
 * Materi (SPEC-LOKAKELAS.md §6, §11; KONTRAK.md §26), di dua tempat:
 *
 *   /mata-kuliah/{m}/{t}/materi…  materi tingkat mata kuliah, untuk staf yang melihat mata kuliah itu;
 *   /kelas/{k}/materi…            materi tingkat mata kuliah DAN milik kelas itu, untuk staf kelas
 *                                 itu dan — hanya yang sudah terbit — untuk mahasiswanya.
 *
 * Setiap fungsi lebih dulu membaca mata kuliah atau kelasnya dari roster dengan syarat
 * App\Policy\Akses (konteks()), lalu membaca materinya TERIKAT ke lingkup itu. Materi, berkas
 * atau versi milik kelas atau mata kuliah lain, draf dan materi yang belum waktunya (bagi
 * mahasiswa), dan id yang tidak ada dijawab sama: "Halaman tidak ditemukan".
 *
 * Tidak ada rute yang menerima id atau kunci dokumen: berkas hanya keluar lewat materinya, dan
 * hak dibaca ulang pada SETIAP permintaan.
 */
final class Materi extends BaseController
{
    private const PESAN = [
        'dibuat'      => ['sukses', 'Kelas.materi.pesan.dibuat'],
        'disimpan'    => ['sukses', 'Kelas.materi.pesan.disimpan'],
        'sama'        => ['sukses', 'Kelas.pesan.tidakBerubah'],
        'versi'       => ['sukses', 'Kelas.materi.pesan.versi'],
        'terbitkan'   => ['sukses', 'Kelas.materi.pesan.terbitkan'],
        'jadwalkan'   => ['sukses', 'Kelas.materi.pesan.jadwalkan'],
        'tarik'       => ['sukses', 'Kelas.materi.pesan.tarik'],
        'arsipkan'    => ['sukses', 'Kelas.materi.pesan.arsipkan'],
        'pulihkan'    => ['sukses', 'Kelas.materi.pesan.pulihkan'],
    ];

    /** GET …/materi/baru?jenis=BERKAS|TAUTAN|TEKS&pertemuan=n */
    public function baru(string $asal, string ...$a): ResponseInterface
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, null)) !== null) {
            return $tolak;
        }
        $jenis = (string) $this->request->getGet('jenis');

        return $this->tampilForm($ctx, [
            'jenis'     => in_array($jenis, Isi::JENIS, true) ? $jenis : 'BERKAS',
            'judul'     => '',
            'pertemuan' => preg_match('/^([1-9]|1[0-6])$/', (string) $this->request->getGet('pertemuan')) === 1 ? (string) $this->request->getGet('pertemuan') : '',
            'tautan'    => '',
            'teks'      => '',
        ], []);
    }

    /** POST …/materi */
    public function buat(string $asal, string ...$a): ResponseInterface
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, null)) !== null) {
            return $tolak;
        }
        $jenis = (string) $this->request->getPost('jenis');
        $isian = $this->isian($jenis);
        $galat = in_array($jenis, Isi::JENIS, true) ? $this->periksa($jenis, $isian) : [lang('Kelas.materi.galat.jenis')];
        if ($galat === [] && Struktur::disiapkan($ctx['matkul'], $ctx['tahun']) === null) {
            $galat[] = lang('Kelas.materi.galat.belumDisiapkan');
        }
        if ($galat !== []) {
            return $this->tampilForm($ctx, ['jenis' => in_array($jenis, Isi::JENIS, true) ? $jenis : 'BERKAS'] + $isian, $galat, 422);
        }
        $berkas = null;
        if ($jenis === 'BERKAS') {
            $berkas = $this->terimaBerkas();
            if (is_string($berkas)) {
                return $this->tampilForm($ctx, ['jenis' => $jenis] + $isian, [self::pesanUnggah($berkas)], self::statusUnggah($berkas));
            }
        }
        try {
            $id = Isi::buat($ctx['matkul'], $ctx['tahun'], $ctx['kelas'], $jenis, $isian['judul'], $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan'], $isian['tautan'], $isian['teks'], $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }
        if ($id === null) {
            self::yatim($berkas);

            return $this->tampilForm($ctx, ['jenis' => $jenis] + $isian, [lang('Kelas.materi.galat.pertemuan')], 422);
        }

        return redirect()->to($ctx['dasar'] . '/materi/' . $id . '?pesan=dibuat', 303);
    }

    /** GET …/materi/{id}: staf — halaman kelola; mahasiswa — halaman materinya. */
    public function lihat(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf']) {
            if ($m['jenis'] === 'TEKS') {
                Isi::catatAkses((int) $m['id'], $this->akses()->identitas()->userId, (int) $ctx['kelas']);
            }

            return $this->halaman('materi_mahasiswa', [
                'judul' => $m['judul'],
                'ctx'   => $ctx,
                'm'     => $m,
                'html'  => $m['jenis'] === 'TEKS' ? Markdown::html((string) $m['teks']) : '',
            ]);
        }

        return $this->tampilLihat($ctx, $m, [], null);
    }

    /** POST …/materi/{id}: judul, pertemuan, dan tautan atau teks. */
    public function ubah(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $m)) !== null) {
            return $tolak;
        }
        $isian = $this->isian((string) $m['jenis']);
        $galat = $this->periksa((string) $m['jenis'], $isian);
        if ($galat !== []) {
            return $this->tampilLihat($ctx, $m, $galat, $isian, 422);
        }
        $hasil = Isi::ubah($m, $isian['judul'], $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan'], $isian['tautan'], $isian['teks']);
        if ($hasil === null) {
            return $this->tampilLihat($ctx, $m, [lang('Kelas.materi.galat.pertemuan')], $isian, 422);
        }

        return redirect()->to($ctx['dasar'] . '/materi/' . (int) $m['id'] . '?pesan=' . ($hasil ? 'disimpan' : 'sama'), 303);
    }

    /** POST …/materi/{id}/versi: mengganti berkas; versi lama tetap tersimpan. */
    public function versi(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $m)) !== null) {
            return $tolak;
        }
        if ($m['jenis'] !== 'BERKAS') {
            return $this->tidakDitemukan('materi_file');
        }
        $berkas = $this->terimaBerkas();
        if (is_string($berkas)) {
            return $this->tampilLihat($ctx, $m, [self::pesanUnggah($berkas)], null, self::statusUnggah($berkas));
        }
        try {
            Isi::tambahVersi($m, $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }

        return redirect()->to($ctx['dasar'] . '/materi/' . (int) $m['id'] . '?pesan=versi', 303);
    }

    /** POST …/materi/{id}/status: tindakan = terbitkan | jadwalkan (tanggal, jam WIB) | tarik | arsipkan | pulihkan. */
    public function status(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $m)) !== null) {
            return $tolak;
        }
        $tindakan = (string) $this->request->getPost('tindakan');
        $waktu    = null;
        if ($tindakan === 'jadwalkan') {
            $waktu = Wib::keUtc(trim((string) $this->request->getPost('tanggal')), trim((string) $this->request->getPost('jam')));
            if ($waktu === null) {
                return $this->tampilLihat($ctx, $m, [lang('Kelas.materi.galat.waktu')], null, 422);
            }
        }
        $tolak = Isi::ubahStatus($m, $tindakan, $waktu);
        if ($tolak !== null) {
            return $this->tampilLihat($ctx, $m, [lang('Kelas.materi.galat.' . $tolak)], null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/materi/' . (int) $m['id'] . '?pesan=' . $tindakan, 303);
    }

    /** GET …/materi/{id}/berkas: versi TERBARU. Bagi mahasiswa ini tercatat di jejak akses. */
    public function berkas(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if ($m['jenis'] !== 'BERKAS' || $m['kunci'] === null) {
            return $this->tidakDitemukan('materi_file');
        }
        if (! $ctx['staf']) {
            Isi::catatAkses((int) $m['id'], $this->akses()->identitas()->userId, (int) $ctx['kelas']);
        }

        return $this->jawabBerkas($m);
    }

    /** GET …/materi/{id}/versi/{v}/berkas: satu versi tertentu, hanya untuk staf. */
    public function berkasVersi(string $asal, string ...$a): ResponseInterface
    {
        $v         = (int) array_pop($a);
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('materi_version');
        }
        foreach (Isi::versi((int) $m['id']) as $versi) {
            if ((int) $versi['versi'] === $v) {
                return $this->jawabBerkas($versi);
            }
        }

        return $this->tidakDitemukan('materi_version');
    }

    /** GET …/materi/{id}/buka: mencatat jejak (mahasiswa), lalu mengalihkan ke tautannya. */
    public function buka(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        // Tautan diperiksa lagi saat dipakai: hanya https yang pernah menjadi tujuan pengalihan.
        if ($m['jenis'] !== 'TAUTAN' || ! Isi::tautanSah((string) $m['tautan'])) {
            return $this->tidakDitemukan('materi_link');
        }
        if (! $ctx['staf']) {
            Isi::catatAkses((int) $m['id'], $this->akses()->identitas()->userId, (int) $ctx['kelas']);
        }

        return $this->response->setStatusCode(303)->setHeader('Location', (string) $m['tautan'])->setHeader('Cache-Control', 'no-store')->setBody('');
    }

    /** GET /kelas/{k}/materi/{id}/jejak: siapa di kelas ini yang sudah dan belum membuka. Staf saja. */
    public function jejak(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $m] = $this->materi($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf'] || $ctx['kelas'] === null) {
            return $this->tidakDitemukan('materi_trail');
        }
        $mahasiswa = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        $orang     = UserDirectory::byIds($mahasiswa);
        usort($mahasiswa, static fn (string $x, string $y): int => [! isset($orang[$x]), $orang[$x]['nomor_induk'] ?? '', $x] <=> [! isset($orang[$y]), $orang[$y]['nomor_induk'] ?? '', $y]);

        return $this->halaman('materi_jejak', [
            'judul'     => lang('Kelas.materi.jejak.judul'),
            'ctx'       => $ctx,
            'm'         => $m,
            'mahasiswa' => $mahasiswa,
            'orang'     => $orang,
            'dibuka'    => Isi::jejak((int) $m['id'], $mahasiswa),
        ]);
    }

    /**
     * Mata kuliah-tahun atau kelas di alamat, dibaca dari roster dengan syarat hak pengguna ini.
     *
     * @param list<string> $a parameter rute; id konteksnya diambil dari depan
     *
     * @return array<string, mixed>|ResponseInterface konteks, atau 404 bila tidak ada / di luar hak
     */
    private function konteks(string $asal, array &$a): array|ResponseInterface
    {
        $roster = $this->roster();
        if ($asal === 'matkul') {
            $mt = $this->akses()->staf() ? $roster->matkulTahun((int) array_shift($a), (int) array_shift($a)) : null;
            if ($mt === null) {
                return $this->tidakDitemukan('course');
            }

            return [
                'asal' => 'matkul', 'dasar' => '/mata-kuliah/' . (int) $mt['id'] . '/' . (int) $mt['tahun_id'], 'staf' => true,
                'matkul' => (int) $mt['id'], 'tahun' => (int) $mt['tahun_id'], 'kelas' => null,
                'diampu' => (int) $mt['diampu'] === 1, 'tahunAktif' => $mt['tahun_status'] === 'active', 'kelasAktif' => false,
                'nama' => $mt['code'] . ' — ' . $mt['tahun_label'], 'kode' => $mt['code'],
            ];
        }
        $staf = $this->akses()->staf();
        $k    = $staf ? $roster->kelas((int) array_shift($a)) : $roster->kelasMahasiswa((int) array_shift($a));
        if ($k === null) {
            return $this->tidakDitemukan('class');
        }
        $tahunAktif = $k['tahun_status'] === 'active';

        return [
            'asal' => 'kelas', 'dasar' => '/kelas/' . (int) $k['id'], 'staf' => $staf,
            'matkul' => (int) $k['course_id'], 'tahun' => (int) $k['academic_year_id'], 'kelas' => (int) $k['id'],
            'diampu' => $staf && (int) $k['diampu'] === 1, 'tahunAktif' => $tahunAktif, 'kelasAktif' => $tahunAktif && $k['archived_at'] === null,
            'nama' => $k['matkul_kode'] . ' ' . $k['name'], 'kode' => $k['matkul_kode'],
        ];
    }

    /**
     * Konteks dan satu materi di dalam lingkupnya. Mahasiswa hanya mendapat materi yang terlihat
     * baginya (Isi::TERLIHAT, di dalam kueri).
     *
     * @param list<string> $a
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>}|array{0: ResponseInterface, 1: null}
     */
    private function materi(string $asal, array $a): array
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        $m = Isi::satu((int) ($a[0] ?? 0), $ctx['matkul'], $ctx['tahun'], $ctx['kelas'], ! $ctx['staf']);

        return $m === null ? [$this->tidakDitemukan('materi'), null] : [$ctx, $m];
    }

    /**
     * Bolehkah pengguna ini MENGUBAH materi itu (atau, $m null, membuat materi di konteks ini)?
     * Materi tingkat mata kuliah: pengampu dan superadmin. Materi kelas: staf yang melihat kelas
     * itu. Keduanya hanya pada tahun akademik aktif, dan materi kelas hanya pada kelas yang tidak
     * diarsipkan.
     *
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $m
     */
    private function tolakUbah(array $ctx, ?array $m): ?ResponseInterface
    {
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('materi');
        }
        $tingkatMatkul = $m === null ? $ctx['kelas'] === null : $m['class_id'] === null;
        if ($tingkatMatkul) {
            if (! $ctx['diampu']) {
                return $this->terlarang('materiMatkul');
            }

            return $ctx['tahunAktif'] ? null : $this->terlarang('hanyaBaca');
        }

        return $ctx['kelasAktif'] ? null : $this->terlarang('hanyaBaca');
    }

    /**
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $m
     */
    private static function bolehUbah(array $ctx, ?array $m): bool
    {
        $tingkatMatkul = $m === null ? $ctx['kelas'] === null : $m['class_id'] === null;

        return $ctx['staf'] && ($tingkatMatkul ? $ctx['diampu'] && $ctx['tahunAktif'] : $ctx['kelasAktif']);
    }

    /**
     * @return array{judul: string, pertemuan: string, tautan: string|null, teks: string|null}
     */
    private function isian(string $jenis): array
    {
        return [
            'judul'     => trim((string) $this->request->getPost('judul')),
            'pertemuan' => trim((string) $this->request->getPost('pertemuan')),
            'tautan'    => $jenis === 'TAUTAN' ? trim((string) $this->request->getPost('tautan')) : null,
            'teks'      => $jenis === 'TEKS' ? str_replace("\r\n", "\n", (string) $this->request->getPost('teks')) : null,
        ];
    }

    /**
     * @param array{judul: string, pertemuan: string, tautan: string|null, teks: string|null} $isian
     *
     * @return list<string>
     */
    private function periksa(string $jenis, array $isian): array
    {
        $galat = [];
        if ($isian['judul'] === '' || mb_strlen($isian['judul']) > Isi::JUDUL_MAKS) {
            $galat[] = lang('Kelas.materi.galat.judul', [Isi::JUDUL_MAKS]);
        }
        if ($isian['pertemuan'] !== '' && preg_match('/^([1-9]|1[0-6])$/', $isian['pertemuan']) !== 1) {
            $galat[] = lang('Kelas.materi.galat.pertemuan');
        }
        if ($jenis === 'TAUTAN' && ! Isi::tautanSah((string) $isian['tautan'])) {
            $galat[] = lang('Kelas.materi.galat.tautan');
        }
        if ($jenis === 'TEKS' && (trim((string) $isian['teks']) === '' || mb_strlen((string) $isian['teks']) > Markdown::MAKS)) {
            $galat[] = lang('Kelas.materi.galat.teks', [Markdown::MAKS]);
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
        return lang('Kelas.unggah.' . $kode, [intdiv(Unggah::MAKS_MATERI, 1024 * 1024)]);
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
     * Berkas sudah di volume tetapi barisnya tidak jadi ditulis. Berkas tidak pernah dihapus,
     * jadi ia tertinggal tanpa baris; dicatat supaya terlihat.
     *
     * @param array<string, mixed>|null $berkas
     */
    private static function yatim(?array $berkas): void
    {
        if ($berkas !== null) {
            Log::event('berkas.yatim', ['kunci' => $berkas['kunci'], 'byte' => $berkas['byte']]);
        }
    }

    /**
     * Jawaban berkas (SPEC-LOKAKELAS.md §11). Jenis dan nama unduhannya berasal dari tipe hasil
     * pemeriksaan ISI saat diunggah. Hanya PDF dan gambar yang tampil di peramban; selain itu
     * selalu lampiran. Tidak boleh ditebak peramban (nosniff) dan tidak boleh disimpan cache.
     *
     * @param array<string, mixed> $d baris dengan kunci, tipe, nama_asli
     */
    private function jawabBerkas(array $d): ResponseInterface
    {
        $jalur = (new Penyimpanan())->jalur((string) $d['kunci']);
        if ($jalur === null || ! isset(Jenis::TIPE[$d['tipe']])) {
            // Baris ada tetapi berkasnya tidak: volume tidak terpasang atau belum dipulihkan.
            Log::event('berkas.hilang', ['kunci' => $d['kunci']]);

            return $this->tidakDitemukan('file_missing');
        }
        [$mime, , $tampil] = Jenis::TIPE[$d['tipe']];
        $nama              = Unggah::namaUnduh((string) $d['nama_asli'], (string) $d['tipe']);
        $ascii             = (string) preg_replace('/[^\x20-\x7E]/', '_', $nama);
        $jawab             = $this->response->download($jalur, null);
        $jawab->setContentType($mime, '');
        $jawab->setHeader('Content-Disposition', ($tampil ? 'inline' : 'attachment') . '; filename="' . $ascii . '"; filename*=UTF-8\'\'' . rawurlencode($nama));
        $jawab->setHeader('Cache-Control', 'private, no-store');
        $jawab->setHeader('X-Content-Type-Options', 'nosniff');

        return $jawab;
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $isian
     * @param list<string>         $galat
     */
    private function tampilForm(array $ctx, array $isian, array $galat, int $status = 200): ResponseInterface
    {
        return $this->halaman('materi_form', [
            'judul'     => lang('Kelas.materi.baru.' . $isian['jenis']),
            'ctx'       => $ctx,
            'isian'     => $isian,
            'pertemuan' => Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'maksMb'    => intdiv(Unggah::MAKS_MATERI, 1024 * 1024),
            'galat'     => $galat,
        ], $status);
    }

    /**
     * Halaman kelola satu materi untuk staf.
     *
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>      $m
     * @param list<string>              $galat
     * @param array<string, mixed>|null $isian isian sunting yang ditolak, untuk ditampilkan lagi
     */
    private function tampilLihat(array $ctx, array $m, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $roster = $this->roster();
        $versi  = $m['jenis'] === 'BERKAS' ? Isi::versi((int) $m['id']) : [];
        // "X dari Y": di halaman kelas untuk kelas ini; di halaman mata kuliah untuk tiap kelas yang dilihat pengguna.
        $kelas = $ctx['kelas'] !== null
            ? [['id' => $ctx['kelas'], 'name' => $ctx['nama']]]
            : $roster->daftarKelas($ctx['tahun'], $ctx['matkul']);
        $jejak = [];
        foreach ($kelas as $k) {
            $mhs     = $roster->mahasiswaAktif((int) $k['id']);
            $jejak[] = ['id' => (int) $k['id'], 'nama' => (string) $k['name'], 'dibuka' => count(Isi::jejak((int) $m['id'], $mhs)), 'dari' => count($mhs)];
        }

        return $this->halaman('materi_lihat', [
            'judul'     => $m['judul'],
            'ctx'       => $ctx,
            'm'         => $m,
            'versi'     => $versi,
            'jejak'     => $jejak,
            'bolehUbah' => self::bolehUbah($ctx, $m),
            'isian'     => $isian ?? ['judul' => $m['judul'], 'pertemuan' => (string) ($m['pertemuan_nomor'] ?? ''), 'tautan' => $m['tautan'], 'teks' => $m['teks']],
            'pertemuan' => Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'html'      => $m['jenis'] === 'TEKS' ? Markdown::html((string) $m['teks']) : '',
            'maksMb'    => intdiv(Unggah::MAKS_MATERI, 1024 * 1024),
            'orang'     => UserDirectory::byIds(array_values(array_unique(array_merge([(string) $m['dibuat_oleh']], array_map(static fn (array $v): string => (string) $v['dibuat_oleh'], $versi))))),
            'galat'     => $galat,
            'pesan'     => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }
}
