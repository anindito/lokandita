<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Materi;
use App\Libraries\Presensi;
use App\Libraries\Struktur;
use App\Libraries\Tugas;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Satu mata kuliah PADA SATU tahun akademik (SPEC-LOKAKELAS.md §5): pertemuan 1–16, menyiapkan
 * dari kosong, dan menyalin dari tahun sebelumnya.
 *
 * Melihat: superadmin, pengampu, pengajar salah satu kelasnya pada tahun itu. Mengubah:
 * superadmin dan pengampu saja, dan hanya pada tahun akademik AKTIF — tahun yang diarsipkan
 * (termasuk tahun baru yang belum diaktifkan) hanya bisa dibaca.
 */
final class Matkul extends BaseController
{
    private const PESAN = [
        'disiapkan' => ['sukses', 'Kelas.pesan.disiapkan'],
        'sudah'     => ['galat', 'Kelas.pesan.sudahDisiapkan'],
        'disimpan'  => ['sukses', 'Kelas.pesan.pertemuanDisimpan'],
        'sama'      => ['sukses', 'Kelas.pesan.tidakBerubah'],
        'disalin'   => ['sukses', 'Kelas.pesan.disalin'],
        'ambang'    => ['sukses', 'Kelas.presensi.pesan.ambang'],
    ];

    public function lihat(string $matkulId, string $tahunId): ResponseInterface
    {
        $mt = $this->roster()->matkulTahun((int) $matkulId, (int) $tahunId);

        return $mt === null ? $this->tidakDitemukan('course') : $this->tampil($mt, []);
    }

    public function siapkan(string $matkulId, string $tahunId): ResponseInterface
    {
        $mt = $this->untukDiubah((int) $matkulId, (int) $tahunId);
        if ($mt instanceof ResponseInterface) {
            return $mt;
        }
        $baru = Struktur::siapkan((int) $mt['id'], (int) $mt['tahun_id']);

        return redirect()->to(self::alamat($mt) . '?pesan=' . ($baru ? 'disiapkan' : 'sudah'), 303);
    }

    /**
     * POST /mata-kuliah/{m}/{t}/ambang: ambang kehadiran (persen 1–100) mata kuliah ini pada tahun
     * itu; isian kosong menghapusnya. Hanya pengampu dan superadmin (SPEC-LOKAKELAS.md §3).
     */
    public function ambang(string $matkulId, string $tahunId): ResponseInterface
    {
        $mt = $this->roster()->matkulTahun((int) $matkulId, (int) $tahunId);
        if ($mt === null) {
            return $this->tidakDitemukan('course');
        }
        if ((int) $mt['diampu'] !== 1) {
            return $this->terlarang('ambangPengampu');
        }
        if ($mt['tahun_status'] !== 'active') {
            return $this->terlarang('hanyaBaca');
        }
        $isian = trim((string) $this->request->getPost('ambang'));
        if ($isian !== '' && (! ctype_digit($isian) || (int) $isian < 1 || (int) $isian > 100)) {
            return $this->tampil($mt, [lang('Kelas.presensi.galat.ambang')], 422);
        }
        $hasil = Presensi::simpanAmbang((int) $mt['id'], (int) $mt['tahun_id'], $isian === '' ? null : (int) $isian);
        if ($hasil === null) {
            return $this->tampil($mt, [lang('Kelas.presensi.galat.belumDisiapkan')], 422);
        }

        return redirect()->to(self::alamat($mt) . '?pesan=' . ($hasil ? 'ambang' : 'sama') . '#presensi', 303);
    }

    public function ubahPertemuan(string $matkulId, string $tahunId, string $nomor): ResponseInterface
    {
        $mt = $this->untukDiubah((int) $matkulId, (int) $tahunId);
        if ($mt instanceof ResponseInterface) {
            return $mt;
        }
        $n     = (int) $nomor;
        $jenis = (string) $this->request->getPost('jenis');
        $judul = trim((string) $this->request->getPost('judul'));
        $galat = [];
        if (! in_array($jenis, Struktur::JENIS, true)) {
            $galat[] = lang('Kelas.galat.jenis');
        }
        if (mb_strlen($judul) > 190) {
            $galat[] = lang('Kelas.galat.judul', [190]);
        }
        if ($galat !== []) {
            return $this->tampil($mt, $galat, 422);
        }
        $hasil = Struktur::ubahPertemuan((int) $mt['id'], (int) $mt['tahun_id'], $n, $jenis, $judul);
        if ($hasil === null) {
            return $this->tidakDitemukan('pertemuan');
        }

        return redirect()->to(self::alamat($mt) . '?pesan=' . ($hasil ? 'disimpan' : 'sama') . '#p-' . $n, 303);
    }

    /**
     * GET: pilihan tahun asal dan pratinjau apa yang akan disalin. Tidak mengubah apa pun.
     */
    public function salinForm(string $matkulId, string $tahunId): ResponseInterface
    {
        $mt = $this->untukDiubah((int) $matkulId, (int) $tahunId);

        return $mt instanceof ResponseInterface ? $mt : $this->tampilSalin($mt, (string) $this->request->getGet('dari'), []);
    }

    public function salin(string $matkulId, string $tahunId): ResponseInterface
    {
        $mt = $this->untukDiubah((int) $matkulId, (int) $tahunId);
        if ($mt instanceof ResponseInterface) {
            return $mt;
        }
        $dari   = (string) $this->request->getPost('dari');
        $sumber = array_column($this->sumber($mt), null, 'id');
        // Tahun asal harus salah satu yang ditawarkan: lebih awal, dan mata kuliah INI sudah
        // disiapkan di sana. Mata kuliahnya sendiri sudah diperiksa di untukDiubah().
        if (preg_match('/^\d{1,18}$/', $dari) !== 1 || ! isset($sumber[(int) $dari])) {
            return $this->tampilSalin($mt, '', [lang('Kelas.galat.sumber')], 422);
        }
        $tolak = Struktur::salin((int) $mt['id'], (int) $dari, (int) $mt['tahun_id']);
        if ($tolak !== null) {
            return $this->tampilSalin($mt, $dari, [lang('Kelas.galat.' . ($tolak === 'berisi' ? 'berisi' : 'sumber'))], 422);
        }

        return redirect()->to(self::alamat($mt) . '?pesan=disalin', 303);
    }

    /**
     * Mata kuliah-tahun yang isinya boleh DIUBAH pengguna ini, atau jawaban penolakannya:
     * 404 bila tidak ada atau di luar yang dilihatnya, 403 bila ia hanya pengajar di sana atau
     * tahunnya tidak aktif.
     *
     * @return array<string, mixed>|ResponseInterface
     */
    private function untukDiubah(int $matkulId, int $tahunId): array|ResponseInterface
    {
        $mt = $this->roster()->matkulTahun($matkulId, $tahunId);
        if ($mt === null) {
            return $this->tidakDitemukan('course');
        }
        if ((int) $mt['diampu'] !== 1) {
            return $this->terlarang('bukanPengampu');
        }

        return $mt['tahun_status'] === 'active' ? $mt : $this->terlarang('hanyaBaca');
    }

    /**
     * Tahun-tahun yang bisa menjadi sumber salinan untuk mata kuliah-tahun ini.
     *
     * @param array<string, mixed> $mt
     *
     * @return list<array<string, mixed>>
     */
    private function sumber(array $mt): array
    {
        $sebelum = $this->roster()->tahunSebelum((int) $mt['tahun_id']);
        $berisi  = Struktur::tahunBerisi((int) $mt['id'], array_map(static fn ($t) => (int) $t['id'], $sebelum));

        return array_values(array_filter($sebelum, static fn (array $t): bool => in_array((int) $t['id'], $berisi, true)));
    }

    /**
     * @param array<string, mixed> $mt
     * @param list<string>         $galat
     */
    private function tampil(array $mt, array $galat, int $status = 200): ResponseInterface
    {
        $roster     = $this->roster();
        $kelas      = $roster->daftarKelas((int) $mt['tahun_id'], (int) $mt['id']);
        $pengajar   = $roster->pengajar(array_map(static fn ($k) => (int) $k['id'], $kelas));
        $bolehUbah  = (int) $mt['diampu'] === 1 && $mt['tahun_status'] === 'active';
        $bolehSalin = $bolehUbah && ! Struktur::punyaIsi((int) $mt['id'], (int) $mt['tahun_id']);

        return $this->halaman('matkul_lihat', [
            'judul'      => $mt['code'] . ' — ' . $mt['tahun_label'],
            'mt'         => $mt,
            'disiapkan'  => Struktur::disiapkan((int) $mt['id'], (int) $mt['tahun_id']) !== null,
            'ambang'     => Presensi::ambang((int) $mt['id'], (int) $mt['tahun_id']),
            'pertemuan'  => Struktur::pertemuan((int) $mt['id'], (int) $mt['tahun_id']),
            'materi'     => Materi::daftar((int) $mt['id'], (int) $mt['tahun_id'], null, false),
            'tugas'      => Tugas::daftar((int) $mt['id'], (int) $mt['tahun_id'], null, false),
            'bolehUbah'  => $bolehUbah,
            'bolehSalin' => $bolehSalin,
            'adaSumber'  => $bolehSalin && $this->sumber($mt) !== [],
            'kelas'      => $kelas,
            'pengajar'   => $pengajar,
            'orang'      => UserDirectory::byIds(array_merge([(string) $mt['owner_id']], ...array_values($pengajar))),
            'galat'      => $galat,
            'pesan'      => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }

    /**
     * @param array<string, mixed> $mt
     * @param list<string>         $galat
     */
    private function tampilSalin(array $mt, string $dari, array $galat, int $status = 200): ResponseInterface
    {
        $sumber  = $this->sumber($mt);
        $dipilih = null;
        foreach ($sumber as $t) {
            if ((string) $t['id'] === $dari) {
                $dipilih = $t;
            }
        }
        // Tanpa pilihan: tahun terbaru yang berisi.
        $dipilih ??= $sumber[0] ?? null;

        return $this->halaman('matkul_salin', [
            'judul'     => lang('Kelas.salin.judul'),
            'mt'        => $mt,
            'sumber'    => $sumber,
            'dipilih'   => $dipilih,
            'pertemuan' => $dipilih === null ? [] : Struktur::pertemuan((int) $mt['id'], (int) $dipilih['id']),
            'materi'    => $dipilih === null ? [] : Materi::untukDisalin((int) $mt['id'], (int) $dipilih['id']),
            'tugas'     => $dipilih === null ? [] : Tugas::untukDisalin((int) $mt['id'], (int) $dipilih['id']),
            'disiapkan' => Struktur::disiapkan((int) $mt['id'], (int) $mt['tahun_id']) !== null,
            'berisi'    => Struktur::punyaIsi((int) $mt['id'], (int) $mt['tahun_id']),
            'galat'     => $galat,
        ], $status);
    }

    /**
     * @param array<string, mixed> $mt
     */
    private static function alamat(array $mt): string
    {
        return '/mata-kuliah/' . (int) $mt['id'] . '/' . (int) $mt['tahun_id'];
    }
}
