<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Audit;
use App\Libraries\Berkas\Jenis;
use App\Libraries\Berkas\Unggah;
use App\Libraries\Csv;
use App\Libraries\EksporTugas;
use App\Libraries\Kelompok;
use App\Libraries\Markdown;
use App\Libraries\Materi;
use App\Libraries\Struktur;
use App\Libraries\Tugas as Isi;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;
use ZipStream\CompressionMethod;
use ZipStream\ZipStream;

/**
 * Tugas perorangan (SPEC-LOKAKELAS.md §7, §12; KONTRAK.md §27), di dua tempat:
 *
 *   /mata-kuliah/{m}/{t}/tugas…  tugas tingkat mata kuliah: dibuat dan diubah pengampu;
 *   /kelas/{k}/tugas…            tugas tingkat mata kuliah DAN milik kelas itu: waktu kelas itu,
 *                                kiriman, nilai, rilis, perpanjangan dan ekspor — untuk staf kelas
 *                                itu; dan untuk mahasiswanya tugas yang sudah terbuka bagi kelasnya.
 *
 * Seperti App\Controllers\Materi: kelas atau mata kuliahnya lebih dulu dibaca dari roster dengan
 * syarat App\Policy\Akses (konteks()), lalu tugasnya dibaca TERIKAT ke lingkup itu. Mahasiswa
 * yang disebut di alamat staf harus mahasiswa kelas itu (atau punya kiriman dari kelas itu).
 * Kiriman dan nilai mahasiswa selalu dibaca terikat ke id penggunanya sendiri. Tugas, kiriman,
 * berkas atau mahasiswa milik kelas lain, tugas yang belum terbuka (bagi mahasiswa) dan id yang
 * tidak ada dijawab sama: "Halaman tidak ditemukan".
 *
 * Tidak ada rute yang menerima id atau kunci dokumen: berkas kiriman disebut dengan NOMOR versi
 * dan NOMOR urut berkas di dalam versi itu. Berkas tugas selalu dijawab sebagai lampiran.
 */
final class Tugas extends BaseController
{
    private const PESAN = [
        'dibuat'          => ['sukses', 'Kelas.tugas.pesan.dibuat'],
        'disimpan'        => ['sukses', 'Kelas.tugas.pesan.disimpan'],
        'sama'            => ['sukses', 'Kelas.pesan.tidakBerubah'],
        'terbitkan'       => ['sukses', 'Kelas.tugas.pesan.terbitkan'],
        'tarik'           => ['sukses', 'Kelas.tugas.pesan.tarik'],
        'arsipkan'        => ['sukses', 'Kelas.tugas.pesan.arsipkan'],
        'pulihkan'        => ['sukses', 'Kelas.tugas.pesan.pulihkan'],
        'waktu'           => ['sukses', 'Kelas.tugas.pesan.waktu'],
        'dirilis'         => ['sukses', 'Kelas.tugas.pesan.dirilis'],
        'rilisDitarik'    => ['sukses', 'Kelas.tugas.pesan.rilisDitarik'],
        'nilai'           => ['sukses', 'Kelas.tugas.pesan.nilai'],
        'perpanjangan'    => ['sukses', 'Kelas.tugas.pesan.perpanjangan'],
        'penyesuaian'     => ['sukses', 'Kelas.tugas.pesan.penyesuaian'],
        'penyesuaianBatal' => ['sukses', 'Kelas.tugas.pesan.penyesuaianBatal'],
        'zipKosong'       => ['galat', 'Kelas.tugas.pesan.zipKosong'],
        'dikirim'         => ['sukses', 'Kelas.tugas.pesan.dikirim'],
        'dikirimTerlambat' => ['sukses', 'Kelas.tugas.pesan.dikirimTerlambat'],
    ];

    /** GET …/tugas/baru?pertemuan=n */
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
            'judul' => '', 'petunjuk' => '', 'mode' => 'INDIVIDU', 'bentuk' => 'BERKAS', 'tipe_boleh' => ['pdf'], 'maks_berkas' => '1', 'skor_maks' => '100', 'terima_terlambat' => false,
            'pertemuan' => preg_match('/^([1-9]|1[0-6])$/', (string) $this->request->getGet('pertemuan')) === 1 ? (string) $this->request->getGet('pertemuan') : '',
        ], []);
    }

    /** POST …/tugas: tugas baru, selalu DRAF dan tanpa waktu. */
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
        $galat = $this->periksa($isian);
        if ($galat === [] && Struktur::disiapkan($ctx['matkul'], $ctx['tahun']) === null) {
            $galat[] = lang('Kelas.tugas.galat.belumDisiapkan');
        }
        if ($galat !== []) {
            return $this->tampilForm($ctx, $isian, $galat, 422);
        }
        $id = Isi::buat($ctx['matkul'], $ctx['tahun'], $ctx['kelas'], self::isi($isian), $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan']);
        if ($id === null) {
            return $this->tampilForm($ctx, $isian, [lang('Kelas.materi.galat.pertemuan')], 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . $id . '?pesan=dibuat', 303);
    }

    /** GET …/tugas/{id}: staf — halaman kelola; mahasiswa — tugasnya, kirimannya, dan nilainya bila sudah dirilis. */
    public function lihat(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $g] = $this->tugas($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $ctx['staf'] ? $this->tampilLihat($ctx, $g, [], null) : $this->tampilMahasiswa($ctx, $g, [], null);
    }

    /** POST …/tugas/{id}: judul, petunjuk, pertemuan, bentuk kiriman, skala, kebijakan terlambat. */
    public function ubah(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $g] = $this->tugas($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $g)) !== null) {
            return $tolak;
        }
        $isian = $this->isian();
        $galat = $this->periksa($isian);
        if ($galat !== []) {
            return $this->tampilLihat($ctx, $g, $galat, $isian, 422);
        }
        $hasil = Isi::ubah($g, self::isi($isian), $isian['pertemuan'] === '' ? null : (int) $isian['pertemuan']);
        if ($hasil === 'pertemuan' || $hasil === 'terkunci') {
            return $this->tampilLihat($ctx, $g, [lang($hasil === 'pertemuan' ? 'Kelas.materi.galat.pertemuan' : 'Kelas.tugas.galat.terkunci')], $isian, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=' . ($hasil === 'berubah' ? 'disimpan' : 'sama'), 303);
    }

    /** POST …/tugas/{id}/status: tindakan = terbitkan | tarik | arsipkan | pulihkan. */
    public function status(string $asal, string ...$a): ResponseInterface
    {
        [$ctx, $g] = $this->tugas($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (($tolak = $this->tolakUbah($ctx, $g)) !== null) {
            return $tolak;
        }
        $tindakan = (string) $this->request->getPost('tindakan');
        if (! Isi::ubahStatus($g, $tindakan)) {
            return $this->tampilLihat($ctx, $g, [lang('Kelas.tugas.galat.tindakan')], null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=' . $tindakan, 303);
    }

    /**
     * POST /kelas/{k}/tugas/{id}/waktu: waktu buka, tenggat dan batas akhir kiriman terlambat
     * UNTUK KELAS INI (WIB). Semua kosong = tugas tertutup lagi bagi kelas ini.
     */
    public function waktu(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $isian = [];
        foreach (['buka', 'tenggat', 'akhir'] as $x) {
            $isian[$x . '_tanggal'] = trim((string) $this->request->getPost($x . '_tanggal'));
            $isian[$x . '_jam']     = trim((string) $this->request->getPost($x . '_jam'));
        }
        $galat  = [];
        $kosong = static fn (string $x): bool => $isian[$x . '_tanggal'] === '' && $isian[$x . '_jam'] === '';
        $buka   = $tenggat = $akhir = null;
        if (! ($kosong('buka') && $kosong('tenggat') && $kosong('akhir'))) {
            $buka    = Wib::keUtc($isian['buka_tanggal'], $isian['buka_jam']);
            $tenggat = Wib::keUtc($isian['tenggat_tanggal'], $isian['tenggat_jam']);
            if ($buka === null || $tenggat === null) {
                $galat[] = lang('Kelas.tugas.galat.waktu');
            } elseif ($tenggat <= $buka) {
                $galat[] = lang('Kelas.tugas.galat.urutan');
            }
            if (! $kosong('akhir')) {
                $akhir = Wib::keUtc($isian['akhir_tanggal'], $isian['akhir_jam']);
                if ((int) $g['terima_terlambat'] !== 1) {
                    $galat[] = lang('Kelas.tugas.galat.tidakTerimaTerlambat');
                } elseif ($akhir === null || ($tenggat !== null && $akhir <= $tenggat)) {
                    $galat[] = lang('Kelas.tugas.galat.akhir');
                }
            }
        }
        // Tugas kelompok: set kelompok KELAS INI yang dipakai tugas ini (dibaca terikat ke kelasnya).
        $isian['set'] = trim((string) $this->request->getPost('set'));
        $setId        = null;
        if ($g['mode'] === 'KELOMPOK' && $isian['set'] !== '') {
            $set = ctype_digit($isian['set']) ? Kelompok::set((int) $isian['set'], (int) $ctx['kelas']) : null;
            if ($set === null) {
                $galat[] = lang('Kelas.tugas.galat.set');
            } else {
                $setId = (int) $set['id'];
            }
        }
        if ($galat !== []) {
            return $this->tampilLihat($ctx, $g, $galat, null, 422, $isian);
        }
        $hasil = Isi::aturWaktu($g, (int) $ctx['kelas'], $buka, $tenggat, $akhir, $setId);
        if (in_array($hasil, ['adaKiriman', 'butuhSet', 'setTerkunci'], true)) {
            return $this->tampilLihat($ctx, $g, [lang('Kelas.tugas.galat.' . $hasil)], null, 422, $isian);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=' . ($hasil === 'berubah' ? 'waktu' : 'sama'), 303);
    }

    /** POST /kelas/{k}/tugas/{id}/rilis: tindakan = rilis | tarik — nilai tugas ini untuk kelas ini. */
    public function rilis(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $tindakan = (string) $this->request->getPost('tindakan');
        if ($tindakan !== 'rilis' && $tindakan !== 'tarik') {
            return $this->tampilLihat($ctx, $g, [lang('Kelas.tugas.galat.tindakan')], null, 422);
        }
        $berubah = Isi::rilis($g, (int) $ctx['kelas'], $tindakan === 'rilis');

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=' . (! $berubah ? 'sama' : ($tindakan === 'rilis' ? 'dirilis' : 'rilisDitarik')), 303);
    }

    /** GET /kelas/{k}/tugas/{id}/mahasiswa/{u}: semua versi kiriman satu mahasiswa, nilainya, perpanjangannya. */
    public function mahasiswa(string $k, string $id, string $u): ResponseInterface
    {
        [$ctx, $g, $siapa] = $this->sasaran($k, $id, $u, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->tampilNilai($ctx, $g, $siapa, [], null);
    }

    /** POST /kelas/{k}/tugas/{id}/mahasiswa/{u}/nilai: skor, umpan balik, dan (opsional) satu berkas umpan balik. */
    public function nilai(string $k, string $id, string $u): ResponseInterface
    {
        [$ctx, $g, $siapa] = $this->sasaran($k, $id, $u, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $isian = [
            'skor'        => str_replace(',', '.', trim((string) $this->request->getPost('skor'))),
            'umpan_balik' => trim(str_replace("\r\n", "\n", (string) $this->request->getPost('umpan_balik'))),
        ];
        $galat = [];
        if (preg_match('/^\d{1,4}(\.\d{1,2})?$/', $isian['skor']) !== 1 || (float) $isian['skor'] > (int) $g['skor_maks']) {
            $galat[] = lang('Kelas.tugas.galat.skor', [(int) $g['skor_maks']]);
        }
        if (mb_strlen($isian['umpan_balik']) > Isi::UMPAN_MAKS) {
            $galat[] = lang('Kelas.tugas.galat.umpanBalik', [Isi::UMPAN_MAKS]);
        }
        if ($galat !== []) {
            return $this->tampilNilai($ctx, $g, $siapa, $galat, $isian, 422);
        }
        $berkas = null;
        if (Unggah::ada('berkas')) {
            $berkas = Unggah::bolehSekarang($this->akses()->identitas()->userId) ? Unggah::terima('berkas', Unggah::MAKS_KIRIMAN) : 'terlalu_sering';
            if (is_string($berkas)) {
                return $this->tampilNilai($ctx, $g, $siapa, [self::pesanUnggah($berkas, '')], $isian, self::statusUnggah($berkas));
            }
        }
        try {
            $berubah = Isi::beriNilai($g, (int) $ctx['kelas'], $siapa['id'], $isian['skor'], $isian['umpan_balik'], $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '/mahasiswa/' . $siapa['id'] . '?pesan=' . ($berubah ? 'nilai' : 'sama'), 303);
    }

    /** POST /kelas/{k}/tugas/{id}/mahasiswa/{u}/perpanjangan: tenggat baru (WIB) dan alasannya. */
    public function perpanjangan(string $k, string $id, string $u): ResponseInterface
    {
        [$ctx, $g, $siapa] = $this->sasaran($k, $id, $u, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $siapa['aktif']) {
            return $this->tidakDitemukan('tugas_student');
        }
        $tenggat = Wib::keUtc(trim((string) $this->request->getPost('tanggal')), trim((string) $this->request->getPost('jam')));
        $alasan  = trim((string) $this->request->getPost('alasan'));
        $galat   = [];
        if ($tenggat === null) {
            $galat[] = lang('Kelas.tugas.galat.waktuPerpanjangan');
        }
        if ($alasan === '' || mb_strlen($alasan) > Isi::ALASAN_MAKS) {
            $galat[] = lang('Kelas.tugas.galat.alasan', [Isi::ALASAN_MAKS]);
        }
        if ($galat === [] && ($hasil = Isi::perpanjang($g, (int) $ctx['kelas'], $siapa['id'], (string) $tenggat, $alasan)) !== 'ok') {
            $galat[] = lang('Kelas.tugas.galat.' . $hasil);
        }
        if ($galat !== []) {
            return $this->tampilNilai($ctx, $g, $siapa, $galat, null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '/mahasiswa/' . $siapa['id'] . '?pesan=perpanjangan', 303);
    }

    /** GET /kelas/{k}/tugas/{id}/mahasiswa/{u}/kiriman/{v}/berkas/{n}: berkas ke-n versi v kiriman mahasiswa itu. */
    public function berkasStaf(string $k, string $id, string $u, string $v, string $n): ResponseInterface
    {
        [$ctx, $g, $siapa] = $this->sasaran($k, $id, $u, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->jawabKiriman((int) $g['id'], $siapa['id'], (int) $v, (int) $n);
    }

    /** GET /kelas/{k}/tugas/{id}/mahasiswa/{u}/umpan-balik: berkas umpan balik mahasiswa itu. */
    public function umpanBalikStaf(string $k, string $id, string $u): ResponseInterface
    {
        [$ctx, $g, $siapa] = $this->sasaran($k, $id, $u, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $n = Isi::ringkasan((int) $g['id'], [$siapa['id']])[$siapa['id']]['nilai'];

        return $n === null || $n['kunci'] === null ? $this->tidakDitemukan('tugas_feedback') : $this->jawabBerkas($n, true);
    }

    /** GET /kelas/{k}/tugas/{id}/kelompok/{g}: semua versi kiriman satu kelompok, nilainya, perpanjangannya, anggotanya. */
    public function kelompok(string $k, string $id, string $grup): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->tampilKelompok($ctx, $g, $kel, [], null);
    }

    /** POST …/kelompok/{g}/nilai: satu nilai untuk kelompok, sampai ke setiap anggotanya. */
    public function nilaiKelompok(string $k, string $id, string $grup): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $isian = [
            'skor'        => str_replace(',', '.', trim((string) $this->request->getPost('skor'))),
            'umpan_balik' => trim(str_replace("\r\n", "\n", (string) $this->request->getPost('umpan_balik'))),
        ];
        $galat = [];
        if (preg_match('/^\d{1,4}(\.\d{1,2})?$/', $isian['skor']) !== 1 || (float) $isian['skor'] > (int) $g['skor_maks']) {
            $galat[] = lang('Kelas.tugas.galat.skor', [(int) $g['skor_maks']]);
        }
        if (mb_strlen($isian['umpan_balik']) > Isi::UMPAN_MAKS) {
            $galat[] = lang('Kelas.tugas.galat.umpanBalik', [Isi::UMPAN_MAKS]);
        }
        if ($galat === [] && $kel['anggota'] === []) {
            $galat[] = lang('Kelas.tugas.galat.kelompokKosong');
        }
        if ($galat !== []) {
            return $this->tampilKelompok($ctx, $g, $kel, $galat, $isian, 422);
        }
        $berkas = null;
        if (Unggah::ada('berkas')) {
            $berkas = Unggah::bolehSekarang($this->akses()->identitas()->userId) ? Unggah::terima('berkas', Unggah::MAKS_KIRIMAN) : 'terlalu_sering';
            if (is_string($berkas)) {
                return $this->tampilKelompok($ctx, $g, $kel, [self::pesanUnggah($berkas, '')], $isian, self::statusUnggah($berkas));
            }
        }
        try {
            $hasil = Isi::beriNilaiKelompok($g, (int) $ctx['kelas'], $kel['id'], $kel['anggota'], $isian['skor'], $isian['umpan_balik'], $berkas);
        } catch (\Throwable $e) {
            self::yatim($berkas);

            throw $e;
        }
        if ($hasil === 'kosong') {
            self::yatim($berkas);

            return $this->tampilKelompok($ctx, $g, $kel, [lang('Kelas.tugas.galat.kelompokKosong')], $isian, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '/kelompok/' . $kel['id'] . '?pesan=' . ($hasil ? 'nilai' : 'sama'), 303);
    }

    /** POST …/kelompok/{g}/penyesuaian: user, skor (kosong = batalkan penyesuaian), alasan. */
    public function penyesuaian(string $k, string $id, string $grup): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $user   = (string) $this->request->getPost('user');
        $skor   = str_replace(',', '.', trim((string) $this->request->getPost('skor')));
        $alasan = trim((string) $this->request->getPost('alasan'));
        if (! in_array($user, $kel['anggota'], true)) {
            return $this->tidakDitemukan('tugas_student');
        }
        $galat = [];
        if ($skor !== '' && (preg_match('/^\d{1,4}(\.\d{1,2})?$/', $skor) !== 1 || (float) $skor > (int) $g['skor_maks'])) {
            $galat[] = lang('Kelas.tugas.galat.skor', [(int) $g['skor_maks']]);
        }
        if ($skor !== '' && ($alasan === '' || mb_strlen($alasan) > Isi::ALASAN_MAKS)) {
            $galat[] = lang('Kelas.tugas.galat.alasanPenyesuaian', [Isi::ALASAN_MAKS]);
        }
        $hasil = $galat === [] ? Isi::sesuaikan($g, (int) $ctx['kelas'], $kel['id'], $user, $skor === '' ? null : $skor, mb_substr($alasan, 0, Isi::ALASAN_MAKS)) : '';
        if ($hasil === 'belumDinilai' || $hasil === 'bukanAnggota') {
            $galat[] = lang('Kelas.tugas.galat.' . $hasil);
        }
        if ($galat !== []) {
            return $this->tampilKelompok($ctx, $g, $kel, $galat, null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '/kelompok/' . $kel['id'] . '?pesan=' . ($hasil === 'sama' ? 'sama' : ($skor === '' ? 'penyesuaianBatal' : 'penyesuaian')), 303);
    }

    /** POST …/kelompok/{g}/perpanjangan: tenggat baru (WIB) untuk kelompok itu, dan alasannya. */
    public function perpanjanganKelompok(string $k, string $id, string $grup): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $tenggat = Wib::keUtc(trim((string) $this->request->getPost('tanggal')), trim((string) $this->request->getPost('jam')));
        $alasan  = trim((string) $this->request->getPost('alasan'));
        $galat   = [];
        if ($tenggat === null) {
            $galat[] = lang('Kelas.tugas.galat.waktuPerpanjangan');
        }
        if ($alasan === '' || mb_strlen($alasan) > Isi::ALASAN_MAKS) {
            $galat[] = lang('Kelas.tugas.galat.alasan', [Isi::ALASAN_MAKS]);
        }
        if ($galat === [] && ($hasil = Isi::perpanjang($g, (int) $ctx['kelas'], null, (string) $tenggat, $alasan, $kel['id'])) !== 'ok') {
            $galat[] = lang('Kelas.tugas.galat.' . $hasil);
        }
        if ($galat !== []) {
            return $this->tampilKelompok($ctx, $g, $kel, $galat, null, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '/kelompok/' . $kel['id'] . '?pesan=perpanjangan', 303);
    }

    /** GET …/kelompok/{g}/kiriman/{v}/berkas/{n}: berkas ke-n versi v kiriman kelompok itu. */
    public function berkasKelompok(string $k, string $id, string $grup, string $v, string $n): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->jawabKiriman((int) $g['id'], null, (int) $v, (int) $n, $kel['id']);
    }

    /** GET …/kelompok/{g}/umpan-balik: berkas umpan balik kelompok itu. */
    public function umpanBalikKelompok(string $k, string $id, string $grup): ResponseInterface
    {
        [$ctx, $g, $kel] = $this->sasaranKelompok($k, $id, $grup, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $n = Isi::ringkasanKelompok((int) $g['id'], $kel['id'])['nilai'];

        return $n === null || $n['kunci'] === null ? $this->tidakDitemukan('tugas_feedback') : $this->jawabBerkas($n, true);
    }

    /** POST /kelas/{k}/tugas/{id}/kiriman: mahasiswa kelas itu mengirim — selalu sebagai versi baru yang lengkap. */
    public function kirim(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugas('kelas', [$k, $id]);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if ($ctx['staf']) {
            return $this->tidakDitemukan('tugas_submit'); // rutenya hanya untuk mahasiswa (filter); tidak pernah sampai ke sini
        }
        $userId = $this->akses()->identitas()->userId;
        $bentuk = (string) $g['bentuk'];
        $isian  = [
            'teks'   => $bentuk === 'BERKAS' ? '' : str_replace("\r\n", "\n", (string) $this->request->getPost('teks')),
            'tautan' => trim((string) $this->request->getPost('tautan')),
        ];
        // Aturannya ditanya dua kali: di sini, sebelum berkas apa pun disimpan, dan sekali lagi
        // di dalam transaksi yang menulis kirimannya (Isi::kirim).
        // Tugas kelompok: yang mengirim adalah kelompoknya; tanpa kelompok ia tidak bisa mengirim.
        $kelompok = $g['mode'] === 'KELOMPOK' ? Isi::kelompokUntuk($g, (int) $ctx['kelas'], $userId, $this->roster()->mahasiswaAktif((int) $ctx['kelas'])) : null;
        if ($g['mode'] === 'KELOMPOK' && $kelompok === null) {
            return $this->tampilMahasiswa($ctx, $g, [lang('Kelas.tugas.galat.tanpaKelompok')], $isian, 422);
        }
        $keadaan = Isi::keadaan((int) $g['id'], (int) $ctx['kelas'], $userId, $kelompok['id'] ?? null)['keadaan'];
        if ($keadaan === 'tutup' || $keadaan === 'lewat') {
            return $this->tampilMahasiswa($ctx, $g, [lang('Kelas.tugas.galat.' . $keadaan)], $isian, 422);
        }
        $jumlah = $bentuk === 'TEKS' ? 0 : Unggah::jumlah('berkas');
        $galat  = [];
        if (mb_strlen($isian['teks']) > Markdown::MAKS) {
            $galat[] = lang('Kelas.tugas.galat.teks', [Markdown::MAKS]);
        }
        if ($isian['tautan'] !== '' && ! Materi::tautanSah($isian['tautan'])) {
            $galat[] = lang('Kelas.materi.galat.tautan');
        }
        $adaTeks = trim($isian['teks']) !== '';
        $lengkap = match ($bentuk) {
            'BERKAS' => $jumlah > 0 || $isian['tautan'] !== '',
            'TEKS'   => $adaTeks,
            default  => $adaTeks || $jumlah > 0 || $isian['tautan'] !== '',
        };
        if (! $lengkap) {
            $galat[] = lang('Kelas.tugas.galat.kosong.' . $bentuk);
        }
        if ($galat !== []) {
            return $this->tampilMahasiswa($ctx, $g, $galat, $isian, 422);
        }
        $berkas = [];
        if ($jumlah > 0) {
            if (! Unggah::bolehSekarang($userId)) {
                return $this->tampilMahasiswa($ctx, $g, [self::pesanUnggah('terlalu_sering', '')], $isian, 429);
            }
            $berkas = Unggah::terimaBanyak('berkas', Unggah::MAKS_KIRIMAN, (int) $g['maks_berkas'], Isi::tipeBoleh($g));
            if ($berkas !== [] && is_string($berkas[0])) {
                $pesan = $berkas[0] === 'terlalu_banyak' ? lang('Kelas.tugas.galat.terlaluBanyak', [(int) $g['maks_berkas']])
                    : ($berkas[0] === 'tipe_tidak_boleh' ? lang('Kelas.tugas.galat.tipe', [(string) $berkas[1], strtoupper(implode(', ', Isi::tipeBoleh($g)))]) : self::pesanUnggah($berkas[0], (string) $berkas[1]));

                return $this->tampilMahasiswa($ctx, $g, [$pesan], $isian, self::statusUnggah($berkas[0]));
            }
        }
        try {
            $hasil = Isi::kirim($g, (int) $ctx['kelas'], $userId, $adaTeks ? $isian['teks'] : null, $isian['tautan'] === '' ? null : $isian['tautan'], $berkas, $kelompok);
        } catch (\Throwable $e) {
            array_map(static fn (array $b) => self::yatim($b), $berkas);

            throw $e;
        }
        if (is_string($hasil)) {
            array_map(static fn (array $b) => self::yatim($b), $berkas);

            return $this->tampilMahasiswa($ctx, $g, [lang('Kelas.tugas.galat.' . $hasil)], $isian, 422);
        }

        return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=' . ($hasil['terlambat'] ? 'dikirimTerlambat' : 'dikirim'), 303);
    }

    /** GET /kelas/{k}/tugas/{id}/kiriman/{v}/berkas/{n}: berkas kiriman MILIK SENDIRI. */
    public function berkasSaya(string $k, string $id, string $v, string $n): ResponseInterface
    {
        [$ctx, $g] = $this->tugas('kelas', [$k, $id]);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if ($ctx['staf']) {
            return $this->tidakDitemukan('tugas_file'); // staf membuka berkas lewat alamat mahasiswanya
        }

        $userId = $this->akses()->identitas()->userId;
        if ($g['mode'] === 'KELOMPOK') {
            // Berkas kiriman KELOMPOKNYA untuk tugas ini; tanpa kelompok tidak ada yang bisa dibuka.
            $kelompok = Isi::kelompokUntuk($g, (int) $ctx['kelas'], $userId, null);

            return $kelompok === null ? $this->tidakDitemukan('tugas_file') : $this->jawabKiriman((int) $g['id'], null, (int) $v, (int) $n, $kelompok['id']);
        }

        return $this->jawabKiriman((int) $g['id'], $userId, (int) $v, (int) $n);
    }

    /** GET /kelas/{k}/tugas/{id}/umpan-balik: berkas umpan balik MILIK SENDIRI, hanya sesudah nilainya dirilis. */
    public function umpanBalikSaya(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugas('kelas', [$k, $id]);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $n = $ctx['staf'] ? null : Isi::nilaiDirilis((int) $g['id'], (int) $ctx['kelas'], $this->akses()->identitas()->userId);

        return $n === null || $n['kunci'] === null ? $this->tidakDitemukan('tugas_feedback') : $this->jawabBerkas($n, true);
    }

    /** POST /kelas/{k}/tugas/{id}/csv: nilai tugas ini untuk kelas ini. Isian `pemisah` = titik_koma | koma. */
    public function csv(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        [$urut, $orang] = $this->orang((int) $g['id'], (int) $ctx['kelas']);
        $grup           = $g['mode'] === 'KELOMPOK';
        $baris          = EksporTugas::baris($g, (string) $ctx['namaKelas'], $urut, $orang, $this->ringkasan($g, (int) $ctx['kelas'], $urut), false, $grup);
        Audit::catat('ekspor.csv', 'tugas', (int) $g['id'], null, ['judul' => $g['judul'], 'baris' => count($baris)], $ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']);

        return $this->jawabCsv(EksporTugas::kepala(false, $grup), $baris, 'nilai_' . $ctx['kode'] . '_' . $ctx['namaKelas'] . '_' . $g['judul']);
    }

    /** POST /kelas/{k}/tugas/csv: nilai SEMUA tugas kelas ini yang bukan draf, satu baris per mahasiswa per tugas. */
    public function csvKelas(string $k): ResponseInterface
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('tugas_export');
        }
        $baris = [];
        $tugas = array_values(array_filter(Isi::daftar($ctx['matkul'], $ctx['tahun'], $ctx['kelas'], false), static fn (array $g): bool => $g['status'] !== 'DRAF'));
        $grup  = array_filter($tugas, static fn (array $g): bool => $g['mode'] === 'KELOMPOK') !== [];
        foreach ($tugas as $g) {
            [$urut, $orang] = $this->orang((int) $g['id'], (int) $ctx['kelas']);
            $baris          = array_merge($baris, EksporTugas::baris($g, (string) $ctx['namaKelas'], $urut, $orang, $this->ringkasan($g, (int) $ctx['kelas'], $urut), true, $grup));
        }
        Audit::catat('ekspor.csv', 'kelas', (int) $ctx['kelas'], null, ['tugas' => count($tugas), 'baris' => count($baris)], $ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']);

        return $this->jawabCsv(EksporTugas::kepala(true, $grup), $baris, 'nilai_' . $ctx['kode'] . '_' . $ctx['namaKelas']);
    }

    /**
     * POST /kelas/{k}/tugas/{id}/zip: versi terakhir kiriman tiap mahasiswa kelas ini. ZIP-nya
     * DIALIRKAN berkas demi berkas (tanpa kompresi), tidak pernah disusun di memori atau di disk.
     */
    public function zip(string $k, string $id): ResponseInterface
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        [$urut, $orang] = $this->orang((int) $g['id'], (int) $ctx['kelas']);
        $kelompok       = $g['mode'] === 'KELOMPOK' ? array_map(static fn (array $k): string => $k['nama'], Isi::kelompokTugas($g, $this->roster()->mahasiswaAktif((int) $ctx['kelas']))) : null;
        $isi            = EksporTugas::isiZip($g, $urut, $orang, $kelompok);
        if ($isi === []) {
            return redirect()->to($ctx['dasar'] . '/tugas/' . (int) $g['id'] . '?pesan=zipKosong', 303);
        }
        Audit::catat('ekspor.zip', 'tugas', (int) $g['id'], null, ['judul' => $g['judul'], 'berkas' => count($isi)], $ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']);

        $nama  = EksporTugas::aman('kiriman_' . $ctx['kode'] . '_' . $ctx['namaKelas'] . '_' . $g['judul']) . '.zip';
        $ascii = (string) preg_replace('/[^\x20-\x7E]/', '_', $nama);
        // Jawaban ini dikirim langsung, di luar objek Response: header keamanannya ditulis di sini.
        while (ob_get_level() > 0) {
            ob_end_clean();
        }
        set_time_limit(600);
        header('Content-Type: application/zip');
        header('Content-Disposition: attachment; filename="' . $ascii . '"; filename*=UTF-8\'\'' . rawurlencode($nama));
        header('Cache-Control: private, no-store');
        header('X-Content-Type-Options: nosniff');
        header('X-Robots-Tag: noindex, nofollow');
        $zip = new ZipStream(defaultCompressionMethod: CompressionMethod::STORE, sendHttpHeaders: false, flushOutput: true);
        foreach ($isi as $b) {
            if (isset($b['jalur'])) {
                $zip->addFileFromPath(fileName: $b['nama'], path: $b['jalur']);
            } else {
                $zip->addFile(fileName: $b['nama'], data: (string) $b['isi']);
            }
        }
        $zip->finish();

        exit;
    }

    /**
     * Konteks dan satu tugas di dalam lingkupnya. Mahasiswa hanya mendapat tugas yang terbuka bagi
     * kelasnya (Isi::TERLIHAT, di dalam kueri).
     *
     * @param list<string> $a
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>}|array{0: ResponseInterface, 1: null}
     */
    private function tugas(string $asal, array $a): array
    {
        $ctx = $this->konteks($asal, $a);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        $g = Isi::satu((int) ($a[0] ?? 0), $ctx['matkul'], $ctx['tahun'], $ctx['kelas'], ! $ctx['staf']);

        return $g === null ? [$this->tidakDitemukan('tugas'), null] : [$ctx, $g];
    }

    /**
     * Tugas dari sisi kelas untuk STAF kelas itu — pekerjaan yang dilakukan per kelas: waktu,
     * rilis, nilai, perpanjangan, ekspor. Berlaku untuk tugas tingkat mata kuliah dan tugas kelas.
     * Dengan $menulis, kelasnya harus bisa ditulis (tahun aktif, tidak diarsipkan).
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>}|array{0: ResponseInterface, 1: null}
     */
    private function tugasKelas(string $k, string $id, bool $menulis): array
    {
        [$ctx, $g] = $this->tugas('kelas', [$k, $id]);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        if (! $ctx['staf']) {
            return [$this->tidakDitemukan('tugas'), null];
        }
        if ($menulis && ! $ctx['kelasAktif']) {
            return [$this->terlarang('hanyaBaca'), null];
        }

        return [$ctx, $g];
    }

    /**
     * tugasKelas() dan mahasiswa $u, yang harus mahasiswa AKTIF kelas itu atau punya kiriman atau
     * nilai dari kelas itu. Orang lain — juga mahasiswa kelas lain — dijawab seperti id yang tidak ada.
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>, 2: array{id: string, aktif: bool}}|array{0: ResponseInterface, 1: null, 2: null}
     */
    private function sasaran(string $k, string $id, string $u, bool $menulis): array
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, $menulis);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null, null];
        }
        if ($g['mode'] === 'KELOMPOK') {
            // Tugas kelompok dikelola per kelompok (…/kelompok/{g}); alamat per mahasiswa tidak ada untuknya.
            return [$this->tidakDitemukan('tugas_student'), null, null];
        }
        $aktif = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        if (in_array($u, $aktif, true)) {
            return [$ctx, $g, ['id' => $u, 'aktif' => true]];
        }
        if (in_array($u, Isi::mantan((int) $g['id'], (int) $ctx['kelas'], $aktif), true)) {
            return [$ctx, $g, ['id' => $u, 'aktif' => false]];
        }

        return [$this->tidakDitemukan('tugas_student'), null, null];
    }

    /**
     * tugasKelas() untuk tugas KELOMPOK, dan kelompok $grup — yang harus kelompok dari set yang
     * dipakai tugas ini DI KELAS INI. Kelompok kelas lain, kelompok set lain dan tugas perorangan
     * dijawab seperti id yang tidak ada.
     *
     * @return array{0: array<string, mixed>, 1: array<string, mixed>, 2: array{id: int, nama: string, ketua: string|null, anggota: list<string>, beku: bool}}|array{0: ResponseInterface, 1: null, 2: null}
     */
    private function sasaranKelompok(string $k, string $id, string $grup, bool $menulis): array
    {
        [$ctx, $g] = $this->tugasKelas($k, $id, $menulis);
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null, null];
        }
        $kel = Isi::kelompokTugas($g, $this->roster()->mahasiswaAktif((int) $ctx['kelas']))[(int) $grup] ?? null;

        return $kel === null ? [$this->tidakDitemukan('tugas_group'), null, null] : [$ctx, $g, $kel];
    }

    /**
     * Halaman satu kelompok pada satu tugas, untuk staf.
     *
     * @param array<string, mixed>       $ctx
     * @param array<string, mixed>       $g
     * @param array<string, mixed>       $kel
     * @param list<string>               $galat
     * @param array<string, string>|null $isian
     */
    private function tampilKelompok(array $ctx, array $g, array $kel, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $r     = Isi::ringkasanKelompok((int) $g['id'], $kel['id']);
        $versi = Isi::kirimanMilik((int) $g['id'], null, $kel['id']);

        return $this->halaman('tugas_kelompok', [
            'judul'      => $g['judul'],
            'ctx'        => $ctx,
            'g'          => $g,
            'kel'        => $kel,
            'orang'      => UserDirectory::byIds(array_values(array_unique(array_filter(array_merge($kel['anggota'], array_map(static fn (array $v): string => (string) $v['user_id'], $versi), [$r['nilai']['dinilai_oleh'] ?? null, $r['perpanjangan']['dibuat_oleh'] ?? null]))))),
            'versi'      => $versi,
            'nilai'      => $r['nilai'],
            'anggota'    => $r['anggota'],
            'panjang'    => $r['perpanjangan'],
            'keadaan'    => Isi::keadaan((int) $g['id'], (int) $ctx['kelas'], null, $kel['id']),
            'isian'      => $isian ?? ['skor' => Isi::tampilSkor($r['nilai']['skor'] ?? null), 'umpan_balik' => (string) ($r['nilai']['umpan_balik'] ?? '')],
            'bolehKelas' => (bool) $ctx['kelasAktif'],
            'maksMb'     => intdiv(Unggah::MAKS_KIRIMAN, 1024 * 1024),
            'galat'      => $galat,
            'pesan'      => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }

    /**
     * Tugas::ringkasan() untuk ekspor. Untuk tugas kelompok, mahasiswa yang kelompoknya belum
     * dibekukan (belum ada kiriman atau nilai) tetap membawa nama kelompoknya sekarang.
     *
     * @param array<string, mixed> $g
     * @param list<string>         $urut
     *
     * @return array<string, array<string, mixed>>
     */
    private function ringkasan(array $g, int $kelasId, array $urut): array
    {
        $r = Isi::ringkasan((int) $g['id'], $urut);
        foreach (Isi::kelompokTugas($g, $this->roster()->mahasiswaAktif($kelasId)) as $kel) {
            foreach ($kel['anggota'] as $u) {
                if (isset($r[$u])) {
                    $r[$u]['kelompok'] ??= $kel['nama'];
                }
            }
        }

        return $r;
    }

    /**
     * Orang-orang tugas itu di kelas ini, urut nomor induk: mahasiswa aktif, lalu yang sudah tidak
     * di kelas ini tetapi punya kiriman atau nilai dari sini.
     *
     * @return array{0: list<string>, 1: array<string, array<string, mixed>>, 2: list<string>} urutan, orang, id yang sudah tidak aktif
     */
    private function orang(int $tugasId, int $kelasId): array
    {
        $aktif  = $this->roster()->mahasiswaAktif($kelasId);
        $mantan = Isi::mantan($tugasId, $kelasId, $aktif);
        $orang  = UserDirectory::byIds(array_merge($aktif, $mantan));
        $urut   = static function (array $ids) use ($orang): array {
            usort($ids, static fn (string $x, string $y): int => [! isset($orang[$x]), $orang[$x]['nomor_induk'] ?? '', $x] <=> [! isset($orang[$y]), $orang[$y]['nomor_induk'] ?? '', $y]);

            return $ids;
        };

        return [array_merge($urut($aktif), $urut($mantan)), $orang, $mantan];
    }

    /**
     * Bolehkah pengguna ini MENGUBAH tugas itu sendiri (atau, $g null, membuat tugas di konteks
     * ini)? Tugas tingkat mata kuliah: pengampu dan superadmin. Tugas kelas: staf kelas itu.
     * Keduanya hanya pada tahun akademik aktif, dan tugas kelas hanya pada kelas yang tidak diarsipkan.
     *
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $g
     */
    private function tolakUbah(array $ctx, ?array $g): ?ResponseInterface
    {
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('tugas');
        }
        $tingkatMatkul = $g === null ? $ctx['kelas'] === null : $g['class_id'] === null;
        if ($tingkatMatkul) {
            if (! $ctx['diampu']) {
                return $this->terlarang('tugasMatkul');
            }

            return $ctx['tahunAktif'] ? null : $this->terlarang('hanyaBaca');
        }

        return $ctx['kelasAktif'] ? null : $this->terlarang('hanyaBaca');
    }

    /**
     * @param array<string, mixed>      $ctx
     * @param array<string, mixed>|null $g
     */
    private static function bolehUbah(array $ctx, ?array $g): bool
    {
        $tingkatMatkul = $g === null ? $ctx['kelas'] === null : $g['class_id'] === null;

        return $ctx['staf'] && ($tingkatMatkul ? $ctx['diampu'] && $ctx['tahunAktif'] : $ctx['kelasAktif']);
    }

    /**
     * @return array<string, mixed>
     */
    private function isian(): array
    {
        $tipe = $this->request->getPost('tipe_boleh');

        return [
            'judul'            => trim((string) $this->request->getPost('judul')),
            'petunjuk'         => str_replace("\r\n", "\n", (string) $this->request->getPost('petunjuk')),
            'pertemuan'        => trim((string) $this->request->getPost('pertemuan')),
            'mode'             => (string) ($this->request->getPost('mode') ?? 'INDIVIDU'),
            'bentuk'           => (string) $this->request->getPost('bentuk'),
            'tipe_boleh'       => is_array($tipe) ? array_values(array_filter($tipe, 'is_string')) : [],
            'maks_berkas'      => trim((string) $this->request->getPost('maks_berkas')),
            'skor_maks'        => trim((string) $this->request->getPost('skor_maks')),
            'terima_terlambat' => (string) $this->request->getPost('terima_terlambat') === '1',
        ];
    }

    /**
     * @param array<string, mixed> $isian
     *
     * @return list<string>
     */
    private function periksa(array $isian): array
    {
        $galat = [];
        if ($isian['judul'] === '' || mb_strlen($isian['judul']) > Isi::JUDUL_MAKS) {
            $galat[] = lang('Kelas.materi.galat.judul', [Isi::JUDUL_MAKS]);
        }
        if (mb_strlen($isian['petunjuk']) > Markdown::MAKS) {
            $galat[] = lang('Kelas.tugas.galat.petunjuk', [Markdown::MAKS]);
        }
        if ($isian['pertemuan'] !== '' && preg_match('/^([1-9]|1[0-6])$/', $isian['pertemuan']) !== 1) {
            $galat[] = lang('Kelas.materi.galat.pertemuan');
        }
        if (! in_array($isian['mode'], Isi::MODE, true)) {
            $galat[] = lang('Kelas.tugas.galat.mode');
        }
        if (! in_array($isian['bentuk'], Isi::BENTUK, true)) {
            $galat[] = lang('Kelas.tugas.galat.bentuk');
        } elseif ($isian['bentuk'] !== 'TEKS') {
            if ($isian['tipe_boleh'] === [] || array_diff($isian['tipe_boleh'], array_keys(Jenis::TIPE)) !== []) {
                $galat[] = lang('Kelas.tugas.galat.tipeBoleh');
            }
            if (preg_match('/^[1-' . Isi::BERKAS_MAKS . ']$/', $isian['maks_berkas']) !== 1) {
                $galat[] = lang('Kelas.tugas.galat.maksBerkas', [Isi::BERKAS_MAKS]);
            }
        }
        if (preg_match('/^[1-9]\d{0,3}$/', $isian['skor_maks']) !== 1 || (int) $isian['skor_maks'] > Isi::SKOR_MAKS) {
            $galat[] = lang('Kelas.tugas.galat.skorMaks', [Isi::SKOR_MAKS]);
        }

        return $galat;
    }

    /**
     * Isian yang sudah lolos periksa(), dalam bentuk yang disimpan. Tugas berbentuk TEKS tidak
     * menerima berkas: daftar tipenya kosong.
     *
     * @param array<string, mixed> $isian
     *
     * @return array{judul: string, petunjuk: string, mode: string, bentuk: string, tipe_boleh: list<string>, maks_berkas: int, skor_maks: int, terima_terlambat: bool}
     */
    private static function isi(array $isian): array
    {
        $teks = $isian['bentuk'] === 'TEKS';

        return [
            'judul' => $isian['judul'], 'petunjuk' => $isian['petunjuk'], 'mode' => $isian['mode'], 'bentuk' => $isian['bentuk'],
            'tipe_boleh'  => $teks ? [] : array_values(array_intersect(array_keys(Jenis::TIPE), $isian['tipe_boleh'])),
            'maks_berkas' => $teks ? 1 : (int) $isian['maks_berkas'], 'skor_maks' => (int) $isian['skor_maks'], 'terima_terlambat' => (bool) $isian['terima_terlambat'],
        ];
    }

    /**
     * Kalimat penolakan unggahan untuk kiriman dan berkas umpan balik: batasnya 20 MB dan sarannya
     * mengirim tautan. $nama = berkas yang ditolak, bila diketahui.
     */
    private static function pesanUnggah(string $kode, string $nama): string
    {
        $mb    = intdiv(Unggah::MAKS_KIRIMAN, 1024 * 1024);
        $pesan = $kode === 'terlalu_besar' ? lang('Kelas.tugas.galat.terlaluBesar', [$mb]) : lang('Kelas.unggah.' . $kode, [$mb]);

        return $nama === '' ? $pesan : $nama . ': ' . $pesan;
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
     * Berkas ke-$n dari versi $v kiriman SATU mahasiswa pada satu tugas; selalu lampiran.
     */
    private function jawabKiriman(int $tugasId, ?string $userId, int $v, int $n, ?int $kelompokId = null): ResponseInterface
    {
        foreach (Isi::kirimanMilik($tugasId, $userId, $kelompokId) as $versi) {
            if ((int) $versi['versi'] === $v) {
                foreach ($versi['berkas'] as $b) {
                    if ((int) $b['urutan'] === $n) {
                        return $this->jawabBerkas($b, true);
                    }
                }
            }
        }

        return $this->tidakDitemukan('tugas_file');
    }

    /**
     * @param list<string>                      $kepala
     * @param list<list<string|int|float|null>> $baris
     */
    private function jawabCsv(array $kepala, array $baris, string $nama): ResponseInterface
    {
        $pemisah = Csv::PEMISAH[(string) $this->request->getPost('pemisah')] ?? ';';
        $nama    = EksporTugas::aman($nama) . '.csv';
        $ascii   = (string) preg_replace('/[^\x20-\x7E]/', '_', $nama);

        return $this->response->setStatusCode(200)
            ->setHeader('Content-Type', 'text/csv; charset=UTF-8')
            ->setHeader('Content-Disposition', 'attachment; filename="' . $ascii . '"; filename*=UTF-8\'\'' . rawurlencode($nama))
            ->setHeader('Cache-Control', 'private, no-store')
            ->setHeader('X-Content-Type-Options', 'nosniff')
            ->setBody(Csv::tulis($kepala, $baris, $pemisah));
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $isian
     * @param list<string>         $galat
     */
    private function tampilForm(array $ctx, array $isian, array $galat, int $status = 200): ResponseInterface
    {
        return $this->halaman('tugas_form', [
            'judul'     => lang('Kelas.tugas.baru'),
            'ctx'       => $ctx,
            'isian'     => $isian,
            'pertemuan' => Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'galat'     => $galat,
        ], $status);
    }

    /**
     * Halaman kelola satu tugas untuk staf. Di sisi kelas: juga waktu kelas itu, rilis, ekspor dan
     * daftar mahasiswanya. Di sisi mata kuliah: ringkasan per kelas yang dilihat pengguna.
     *
     * @param array<string, mixed>       $ctx
     * @param array<string, mixed>       $g
     * @param list<string>               $galat
     * @param array<string, mixed>|null  $isian      isian sunting yang ditolak
     * @param array<string, string>|null $isianWaktu isian waktu yang ditolak
     */
    private function tampilLihat(array $ctx, array $g, array $galat, ?array $isian, int $status = 200, ?array $isianWaktu = null): ResponseInterface
    {
        $roster = $this->roster();
        $data   = [
            'judul'     => $g['judul'],
            'ctx'       => $ctx,
            'g'         => $g,
            'bolehUbah' => self::bolehUbah($ctx, $g),
            'isian'     => $isian ?? [
                'judul' => $g['judul'], 'petunjuk' => $g['petunjuk'], 'pertemuan' => (string) ($g['pertemuan_nomor'] ?? ''), 'mode' => $g['mode'], 'bentuk' => $g['bentuk'],
                'tipe_boleh' => Isi::tipeBoleh($g), 'maks_berkas' => (string) $g['maks_berkas'], 'skor_maks' => (string) $g['skor_maks'], 'terima_terlambat' => (int) $g['terima_terlambat'] === 1,
            ],
            'pertemuan' => Struktur::pertemuan($ctx['matkul'], $ctx['tahun']),
            'html'      => Markdown::html((string) $g['petunjuk']),
            'galat'     => $galat,
            'pesan'     => $this->pesanDariQuery(self::PESAN),
        ];
        if ($ctx['kelas'] === null) {
            $kelas = [];
            foreach ($roster->daftarKelas($ctx['tahun'], $ctx['matkul']) as $k) {
                $mhs     = $roster->mahasiswaAktif((int) $k['id']);
                $baris   = Isi::satu((int) $g['id'], $ctx['matkul'], $ctx['tahun'], (int) $k['id'], false);
                $kelas[] = ['id' => (int) $k['id'], 'nama' => (string) $k['name'], 'g' => $baris, 'dikirim' => Isi::hitungKiriman([(int) $g['id']], $mhs)[(int) $g['id']] ?? 0, 'dari' => count($mhs)];
            }

            return $this->halaman('tugas_lihat', $data + ['kelas' => $kelas, 'orang' => UserDirectory::byIds([(string) $g['dibuat_oleh']])], $status);
        }
        [$urut, $orang, $mantan] = $this->orang((int) $g['id'], (int) $ctx['kelas']);
        // Tugas kelompok: daftar per kelompok, dan mahasiswa aktif yang tidak berkelompok untuk tugas ini.
        $kelompok = Isi::kelompokTugas($g, array_values(array_diff($urut, $mantan)));
        $berkelompok = array_merge([], ...array_values(array_map(static fn (array $k): array => $k['anggota'], $kelompok)));

        return $this->halaman('tugas_lihat', $data + [
            'setKelompok'      => $g['mode'] === 'KELOMPOK' ? Kelompok::daftarSet((int) $ctx['kelas']) : [],
            'kelompok'         => $kelompok,
            'ringkasKelompok'  => Isi::ringkasanSemuaKelompok((int) $g['id'], array_keys($kelompok)),
            'tanpaKelompok'    => $g['mode'] === 'KELOMPOK' ? array_values(array_diff($urut, $mantan, $berkelompok)) : [],
            'urut'       => $urut,
            'mantan'     => $mantan,
            'orang'      => $orang + UserDirectory::byIds([(string) $g['dibuat_oleh']]),
            'ringkasan'  => Isi::ringkasan((int) $g['id'], $urut),
            'bolehKelas' => (bool) $ctx['kelasAktif'],
            'isianWaktu' => $isianWaktu,
        ], $status);
    }

    /**
     * Halaman satu mahasiswa pada satu tugas, untuk staf: versi kirimannya, nilai, perpanjangan.
     *
     * @param array<string, mixed>          $ctx
     * @param array<string, mixed>          $g
     * @param array{id: string, aktif: bool} $siapa
     * @param list<string>                  $galat
     * @param array<string, string>|null    $isian
     */
    private function tampilNilai(array $ctx, array $g, array $siapa, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $r = Isi::ringkasan((int) $g['id'], [$siapa['id']])[$siapa['id']];

        return $this->halaman('tugas_nilai', [
            'judul'      => $g['judul'],
            'ctx'        => $ctx,
            'g'          => $g,
            'siapa'      => $siapa,
            'orang'      => UserDirectory::byIds(array_values(array_filter([$siapa['id'], $r['nilai']['dinilai_oleh'] ?? null, $r['perpanjangan']['dibuat_oleh'] ?? null]))),
            'versi'      => Isi::kirimanMilik((int) $g['id'], $siapa['id']),
            'nilai'      => $r['nilai'],
            'panjang'    => $r['perpanjangan'],
            'keadaan'    => Isi::keadaan((int) $g['id'], (int) $ctx['kelas'], $siapa['id']),
            'isian'      => $isian ?? ['skor' => Isi::tampilSkor($r['nilai']['skor'] ?? null), 'umpan_balik' => (string) ($r['nilai']['umpan_balik'] ?? '')],
            'bolehKelas' => (bool) $ctx['kelasAktif'],
            'maksMb'     => intdiv(Unggah::MAKS_KIRIMAN, 1024 * 1024),
            'galat'      => $galat,
            'pesan'      => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }

    /**
     * Halaman tugas untuk mahasiswa kelasnya: petunjuk, waktu, kirimannya sendiri, form kirim
     * selama masih diterima, dan nilai serta umpan balik HANYA bila sudah dirilis untuk kelasnya.
     *
     * @param array<string, mixed>       $ctx
     * @param array<string, mixed>       $g
     * @param list<string>               $galat
     * @param array<string, string>|null $isian
     */
    private function tampilMahasiswa(array $ctx, array $g, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $userId = $this->akses()->identitas()->userId;
        // Tugas kelompok: kiriman, tenggat dan versi adalah milik KELOMPOKNYA untuk tugas ini.
        $grup     = $g['mode'] === 'KELOMPOK';
        $kelompok = $grup ? Isi::kelompokUntuk($g, (int) $ctx['kelas'], $userId, $this->roster()->mahasiswaAktif((int) $ctx['kelas'])) : null;
        $versi    = $grup ? ($kelompok === null ? [] : Isi::kirimanMilik((int) $g['id'], null, $kelompok['id'])) : Isi::kirimanMilik((int) $g['id'], $userId);

        return $this->halaman('tugas_mahasiswa', [
            'judul'   => $g['judul'],
            'ctx'     => $ctx,
            'g'       => $g,
            'html'    => Markdown::html((string) $g['petunjuk']),
            'kelompok' => $kelompok,
            // Nama anggota kelompoknya sendiri dan pengirim tiap versi — tidak pernah orang di luar kelompoknya.
            'orang'   => $kelompok === null ? [] : UserDirectory::byIds(array_values(array_unique(array_merge($kelompok['anggota'], array_map(static fn (array $v): string => (string) $v['user_id'], $versi))))),
            'keadaan' => Isi::keadaan((int) $g['id'], (int) $ctx['kelas'], $userId, $kelompok['id'] ?? null),
            'versi'   => $versi,
            'nilai'   => Isi::nilaiDirilis((int) $g['id'], (int) $ctx['kelas'], $userId),
            'isian'   => $isian ?? ['teks' => '', 'tautan' => ''],
            'maksMb'  => intdiv(Unggah::MAKS_KIRIMAN, 1024 * 1024),
            'galat'   => $galat,
            'pesan'   => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }
}
