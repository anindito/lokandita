<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Audit;
use App\Libraries\Csv;
use App\Libraries\EksporTugas;
use App\Libraries\Presensi as Isi;
use App\Libraries\Struktur;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Presensi sebuah kelas (SPEC-LOKAKELAS.md §10; KONTRAK.md §30): /kelas/{k}/presensi…
 *
 * Kelasnya lebih dulu dibaca dari roster dengan syarat App\Policy\Akses (konteks()); lembar dibaca
 * TERIKAT ke kelas itu lewat NOMOR pertemuan (1–16), bukan id baris. Kelas lain, nomor yang tidak
 * ada dan mahasiswa yang bukan milik kelas itu dijawab sama: "Halaman tidak ditemukan".
 *
 * Staf kelas itu membuka lembar, mengisi dan mengoreksi. Seorang pengajar hanya sampai akhir hari
 * ke-7 sesudah tanggal lembar; sesudah itu hanya pengampu mata kuliahnya dan superadmin, dan
 * perubahannya ditandai `setelah_batas`. Mahasiswa hanya melihat rekapnya sendiri.
 *
 * Tidak ada rute yang menghapus lembar, baris presensi atau riwayatnya.
 */
final class Presensi extends BaseController
{
    private const PESAN = [
        'dibuka'   => ['sukses', 'Kelas.presensi.pesan.dibuka'],
        'sudah'    => ['sukses', 'Kelas.presensi.pesan.sudahDibuka'],
        'disimpan' => ['sukses', 'Kelas.presensi.pesan.disimpan'],
        'semua'    => ['sukses', 'Kelas.presensi.pesan.semuaHadir'],
        'tanggal'  => ['sukses', 'Kelas.presensi.pesan.tanggal'],
        'sama'     => ['sukses', 'Kelas.pesan.tidakBerubah'],
    ];

    /**
     * GET /kelas/{k}/presensi — staf: ke-16 lembar dan rekap kelas; mahasiswa kelas itu: rekapnya sendiri.
     */
    public function daftar(string $k): ResponseInterface
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf']) {
            return $this->tampilMahasiswa($ctx, $this->akses()->identitas()->userId);
        }
        [$urut, $orang, $aktif] = $this->orang((int) $ctx['kelas']);

        return $this->halaman('presensi_daftar', [
            'judul'     => lang('Kelas.presensi.judul'),
            'ctx'       => $ctx,
            'pertemuan' => Isi::daftar($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']),
            'urut'      => $urut,
            'orang'     => $orang,
            'aktif'     => array_fill_keys($aktif, true),
            'rekap'     => Isi::rekap($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], $urut),
            'ambang'    => Isi::ambang($ctx['matkul'], $ctx['tahun']),
            'penuh'     => $this->penuh($ctx),
        ]);
    }

    /** GET /kelas/{k}/presensi/mahasiswa/{u} — staf: rekap satu mahasiswa kelas itu, per pertemuan. */
    public function mahasiswa(string $k, string $u): ResponseInterface
    {
        $ctx = $this->kelasStaf($k);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        // Hanya mahasiswa kelas INI: yang aktif sekarang, atau yang punya baris di lembar kelas ini.
        if (! in_array($u, $this->orang((int) $ctx['kelas'])[0], true)) {
            return $this->tidakDitemukan('student');
        }

        return $this->tampilMahasiswa($ctx, $u);
    }

    /** GET /kelas/{k}/presensi/{n} — staf: lembar pertemuan nomor n, atau form untuk membukanya. */
    public function lembar(string $k, string $n): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }

        return $this->tampilLembar($ctx, $l, [], '');
    }

    /** POST /kelas/{k}/presensi/{n} — staf membuka lembar; isian `tanggal` (YYYY-MM-DD, Asia/Jakarta). */
    public function buka(string $k, string $n): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, false);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $isian   = trim((string) $this->request->getPost('tanggal'));
        $tanggal = Isi::tanggalSah($isian);
        if ($tanggal === null || $tanggal > Isi::hariIni()) {
            return $this->tampilLembar($ctx, $l, [lang('Kelas.presensi.galat.tanggal')], $isian, 422);
        }
        if (! $this->penuh($ctx) && ! Isi::dalamJendela($tanggal)) {
            return $this->tampilLembar($ctx, $l, [lang('Kelas.presensi.galat.tanggalLewat', [Isi::JENDELA_HARI])], $isian, 422);
        }
        $baru = Isi::buka($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], (int) $l['nomor'], $tanggal, $this->roster()->mahasiswaAktif((int) $ctx['kelas']));

        return $this->kembali($ctx, $l, $baru === true ? 'dibuka' : 'sudah');
    }

    /** POST …/semua-hadir — HADIR untuk mahasiswa aktif yang belum berstatus; tidak menimpa. */
    public function semuaHadir(string $k, string $n): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $this->bolehIsi($ctx, $l)) {
            return $this->terlarang('presensiBatas');
        }
        $jumlah = Isi::semuaHadir($l, $this->roster()->mahasiswaAktif((int) $ctx['kelas']), ! Isi::dalamJendela((string) $l['tanggal']));

        return $this->kembali($ctx, $l, $jumlah > 0 ? 'semua' : 'sama');
    }

    /**
     * POST …/mahasiswa/{u} — isian `status` dan `keterangan` satu mahasiswa. Dengan
     * `Accept: application/json` (public/js/presensi.js) jawabannya JSON; tanpa itu pengalihan 303.
     */
    public function simpan(string $k, string $n, string $u): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        // Hanya mahasiswa kelas ini: yang aktif sekarang (juga yang masuk sesudah lembar dibuka),
        // atau yang sudah punya baris di lembar ini (juga yang sudah pindah atau keluar).
        if (! in_array($u, $this->roster()->mahasiswaAktif((int) $ctx['kelas']), true) && ! isset(Isi::baris((int) $l['lembar_id'])[$u])) {
            return $this->tidakDitemukan('student');
        }
        if (! $this->bolehIsi($ctx, $l)) {
            return $this->mauJson() ? $this->json(403, ['ok' => false, 'pesan' => lang('Kelas.tolak.presensiBatas')]) : $this->terlarang('presensiBatas');
        }
        $status     = (string) $this->request->getPost('status');
        $keterangan = trim((string) preg_replace('/\s+/u', ' ', (string) $this->request->getPost('keterangan')));
        $galat      = [];
        if (! in_array($status, Isi::STATUS, true)) {
            $galat[] = lang('Kelas.presensi.galat.status');
        }
        if (mb_strlen($keterangan) > Isi::KETERANGAN_MAKS) {
            $galat[] = lang('Kelas.presensi.galat.keterangan', [Isi::KETERANGAN_MAKS]);
        }
        if ($galat !== []) {
            return $this->mauJson() ? $this->json(422, ['ok' => false, 'pesan' => implode(' ', $galat)]) : $this->tampilLembar($ctx, $l, $galat, '', 422);
        }
        $berubah = Isi::simpan($l, $u, $status, $keterangan, ! Isi::dalamJendela((string) $l['tanggal']));
        if ($this->mauJson()) {
            return $this->json(200, ['ok' => true, 'berubah' => $berubah, 'status' => $status, 'keterangan' => $status === 'SAKIT' ? '' : $keterangan]);
        }

        return redirect()->to($ctx['dasar'] . '/presensi/' . (int) $l['nomor'] . '?pesan=' . ($berubah ? 'disimpan' : 'sama') . '#m-' . $u, 303);
    }

    /** POST …/tanggal — pengampu dan superadmin mengubah tanggal lembar (menggeser jendela koreksi). */
    public function tanggal(string $k, string $n): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $this->penuh($ctx)) {
            return $this->terlarang('presensiPengampu');
        }
        $isian   = trim((string) $this->request->getPost('tanggal'));
        $tanggal = Isi::tanggalSah($isian);
        if ($tanggal === null || $tanggal > Isi::hariIni()) {
            return $this->tampilLembar($ctx, $l, [lang('Kelas.presensi.galat.tanggal')], $isian, 422);
        }

        return $this->kembali($ctx, $l, Isi::ubahTanggal($l, $tanggal) ? 'tanggal' : 'sama');
    }

    /** GET …/riwayat — staf: setiap perubahan pada lembar itu, terbaru lebih dulu. */
    public function riwayat(string $k, string $n): ResponseInterface
    {
        [$ctx, $l] = $this->lembarKelas($k, $n, true);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        $riwayat = Isi::riwayat((int) $l['lembar_id']);

        return $this->halaman('presensi_riwayat', [
            'judul'   => lang('Kelas.presensi.riwayat.judul'),
            'ctx'     => $ctx,
            'l'       => $l,
            'riwayat' => $riwayat,
            'orang'   => UserDirectory::byIds(array_values(array_unique(array_merge(array_column($riwayat, 'user_id'), array_column($riwayat, 'oleh'))))),
        ]);
    }

    /**
     * POST /kelas/{k}/presensi/csv — rekap kelas (SPEC-LOKAKELAS.md §12): satu baris per mahasiswa,
     * satu kolom per pertemuan, jumlah per status dan persentase. Dicatat di log audit.
     */
    public function csv(string $k): ResponseInterface
    {
        $ctx = $this->kelasStaf($k);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        [$urut, $orang, $aktif] = $this->orang((int) $ctx['kelas']);
        $aktif   = array_fill_keys($aktif, true);
        $rekap   = Isi::rekap($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], $urut);
        $ambang  = Isi::ambang($ctx['matkul'], $ctx['tahun']);
        $pemisah = Csv::PEMISAH[(string) $this->request->getPost('pemisah')] ?? ';';
        $kepala  = [lang('Kelas.kelas.satu'), lang('Kelas.mhs.nomorInduk'), lang('Kelas.mhs.nama'), lang('Kelas.presensi.csv.diKelas')];
        for ($i = 1; $i <= Struktur::JUMLAH; $i++) {
            $kepala[] = lang('Kelas.presensi.csv.pertemuan', [$i]);
        }
        foreach (Isi::STATUS as $s) {
            $kepala[] = lang('Kelas.presensi.status.' . $s);
        }
        array_push($kepala, lang('Kelas.presensi.csv.persen'), lang('Kelas.presensi.csv.ambang'), lang('Kelas.presensi.csv.diBawah'));
        $baris = [];
        foreach ($urut as $u) {
            $r = $rekap[$u];
            $b = [(string) $ctx['namaKelas'], (string) ($orang[$u]['nomor_induk'] ?? ''), (string) ($orang[$u]['nama'] ?? lang('Kelas.akunHilang')), lang(isset($aktif[$u]) ? 'Kelas.presensi.csv.ya' : 'Kelas.presensi.csv.tidak')];
            for ($i = 1; $i <= Struktur::JUMLAH; $i++) {
                $b[] = isset($r['per'][$i]) ? lang('Kelas.presensi.status.' . $r['per'][$i]['status']) : null;
            }
            foreach (Isi::STATUS as $s) {
                $b[] = $r['jumlah'][$s];
            }
            array_push($b, $r['persen'], $ambang, $ambang === null ? null : lang(Isi::diBawah($r['hadir'], $ambang) ? 'Kelas.presensi.csv.ya' : 'Kelas.presensi.csv.tidak'));
            $baris[] = $b;
        }
        Audit::catat('ekspor.presensi', 'kelas', (int) $ctx['kelas'], null, ['baris' => count($baris)], $ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']);
        $nama  = EksporTugas::aman('presensi_' . $ctx['kode'] . '_' . $ctx['namaKelas']) . '.csv';
        $ascii = (string) preg_replace('/[^\x20-\x7E]/', '_', $nama);

        return $this->response->setStatusCode(200)
            ->setHeader('Content-Type', 'text/csv; charset=UTF-8')
            ->setHeader('Content-Disposition', 'attachment; filename="' . $ascii . '"; filename*=UTF-8\'\'' . rawurlencode($nama))
            ->setHeader('Cache-Control', 'private, no-store')
            ->setHeader('X-Content-Type-Options', 'nosniff')
            ->setBody(Csv::tulis($kepala, $baris, $pemisah));
    }

    /**
     * Kelas di alamat untuk STAF. Dengan $menulis, kelas yang diarsipkan atau tahun tidak aktif
     * dijawab 403. Ekspor CSV adalah POST yang hanya membaca, jadi tidak termasuk.
     *
     * @return array<string, mixed>|ResponseInterface
     */
    private function kelasStaf(string $k, bool $menulis = false): array|ResponseInterface
    {
        $a   = [$k];
        $ctx = $this->konteks('kelas', $a);
        if ($ctx instanceof ResponseInterface) {
            return $ctx;
        }
        if (! $ctx['staf']) {
            return $this->tidakDitemukan('presensi');
        }
        if ($menulis && ! $ctx['kelasAktif']) {
            return $this->terlarang('hanyaBaca');
        }

        return $ctx;
    }

    /**
     * Kelas dan pertemuan nomor $n kelas itu, dengan lembarnya. Dengan $harusAda, lembar yang
     * belum dibuka dijawab seperti yang tidak ada.
     *
     * @return array{0: array<string, mixed>|ResponseInterface, 1: array<string, mixed>|null}
     */
    private function lembarKelas(string $k, string $n, bool $harusAda): array
    {
        $ctx = $this->kelasStaf($k, $this->request->is('post'));
        if ($ctx instanceof ResponseInterface) {
            return [$ctx, null];
        }
        $l = Isi::lembar($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], (int) $n);
        if ($l === null || ($harusAda && $l['lembar_id'] === null)) {
            return [$this->tidakDitemukan('lembar'), null];
        }

        return [$ctx, $l];
    }

    /**
     * Pengampu mata kuliah itu atau superadmin: tidak terikat jendela koreksi.
     *
     * @param array<string, mixed> $ctx
     */
    private function penuh(array $ctx): bool
    {
        return $this->akses()->superadmin() || $ctx['diampu'];
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $l
     */
    private function bolehIsi(array $ctx, array $l): bool
    {
        return $ctx['kelasAktif'] && ($this->penuh($ctx) || Isi::dalamJendela((string) $l['tanggal']));
    }

    /**
     * Mahasiswa kelas ini untuk rekap: yang aktif sekarang, lalu yang punya baris di lembar kelas
     * ini tetapi tidak lagi aktif di sini. Urut nomor induk.
     *
     * @return array{0: list<string>, 1: array<string, array<string, mixed>>, 2: list<string>} [urut, orang, aktif]
     */
    private function orang(int $kelasId): array
    {
        $aktif = $this->roster()->mahasiswaAktif($kelasId);
        $semua = array_values(array_unique(array_merge($aktif, Isi::pernahDiKelas($kelasId))));
        $orang = UserDirectory::byIds($semua);
        usort($semua, static fn (string $a, string $b): int => [! isset($orang[$a]), $orang[$a]['nomor_induk'] ?? '', $a] <=> [! isset($orang[$b]), $orang[$b]['nomor_induk'] ?? '', $b]);

        return [$semua, $orang, $aktif];
    }

    private function mauJson(): bool
    {
        return str_contains($this->request->getHeaderLine('Accept'), 'application/json');
    }

    /**
     * @param array<string, mixed> $isi
     */
    private function json(int $status, array $isi): ResponseInterface
    {
        return $this->response->setStatusCode($status)->setHeader('Cache-Control', 'no-store')->setJSON($isi);
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $l
     */
    private function kembali(array $ctx, array $l, string $pesan): ResponseInterface
    {
        return redirect()->to($ctx['dasar'] . '/presensi/' . (int) $l['nomor'] . '?pesan=' . $pesan, 303);
    }

    /**
     * @param array<string, mixed> $ctx
     * @param array<string, mixed> $l
     * @param list<string>         $galat
     */
    private function tampilLembar(array $ctx, array $l, array $galat, string $tanggal, int $status = 200): ResponseInterface
    {
        $aktif = $this->roster()->mahasiswaAktif((int) $ctx['kelas']);
        $baris = $l['lembar_id'] === null ? [] : Isi::baris((int) $l['lembar_id']);
        $semua = array_values(array_unique(array_merge($aktif, array_map('strval', array_keys($baris)))));
        $orang = UserDirectory::byIds($semua);
        usort($semua, static fn (string $a, string $b): int => [! isset($orang[$a]), $orang[$a]['nomor_induk'] ?? '', $a] <=> [! isset($orang[$b]), $orang[$b]['nomor_induk'] ?? '', $b]);
        // Tanggal bawaan lembar baru: tanggal jadwal kelas ini bila sudah lewat atau hari ini, kalau tidak hari ini.
        $jadwal = Wib::dariUtc($l['mulai'], 'Y-m-d');
        $bawaan = $jadwal !== '' && $jadwal <= Isi::hariIni() ? $jadwal : Isi::hariIni();

        return $this->halaman('presensi_lembar', [
            'judul'      => lang('Kelas.presensi.lembar.judul', [(int) $l['nomor']]),
            'ctx'        => $ctx,
            'l'          => $l,
            'urut'       => $semua,
            'orang'      => $orang + ($l['lembar_id'] === null ? [] : UserDirectory::byIds([(string) $l['dibuka_oleh']])),
            'aktif'      => array_fill_keys($aktif, true),
            'baris'      => $baris,
            'penuh'      => $this->penuh($ctx),
            'bolehIsi'   => $l['lembar_id'] !== null && $this->bolehIsi($ctx, $l),
            'dalamBatas' => $l['lembar_id'] !== null && Isi::dalamJendela((string) $l['tanggal']),
            'tanggal'    => $tanggal !== '' ? $tanggal : ($l['lembar_id'] === null ? $bawaan : (string) $l['tanggal']),
            'galat'      => $galat,
            'pesan'      => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }

    /**
     * Rekap satu mahasiswa per pertemuan: untuk dirinya sendiri, atau untuk staf kelasnya.
     *
     * @param array<string, mixed> $ctx
     */
    private function tampilMahasiswa(array $ctx, string $userId): ResponseInterface
    {
        return $this->halaman('presensi_mahasiswa', [
            'judul'     => lang('Kelas.presensi.judul'),
            'ctx'       => $ctx,
            'siapa'     => $ctx['staf'] ? (UserDirectory::byIds([$userId])[$userId] ?? null) : null,
            'pertemuan' => Isi::daftar($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas']),
            'rekap'     => Isi::rekap($ctx['matkul'], $ctx['tahun'], (int) $ctx['kelas'], [$userId])[$userId],
            'ambang'    => Isi::ambang($ctx['matkul'], $ctx['tahun']),
        ]);
    }
}
