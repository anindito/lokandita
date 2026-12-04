<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Materi;
use App\Libraries\Pengumuman;
use App\Libraries\Struktur;
use App\Libraries\Tugas;
use App\Libraries\Wib;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Satu kelas (SPEC-LOKAKELAS.md §3, §5.2).
 *
 * Staf yang boleh melihat kelas itu (superadmin, pengampu mata kuliahnya, pengajarnya) melihat
 * pertemuan dengan jadwal kelas itu dan mahasiswa aktifnya, dan mengatur jadwalnya. Mahasiswa
 * kelas itu melihat pertemuan dengan tanggal kelasnya — tanpa daftar mahasiswa lain. Siapa pun
 * di luar itu mendapat "Halaman tidak ditemukan", sama seperti nomor kelas yang tidak ada.
 */
final class Kelas extends BaseController
{
    private const PESAN = [
        'jadwal' => ['sukses', 'Kelas.pesan.jadwalDisimpan'],
        'sama'   => ['sukses', 'Kelas.pesan.tidakBerubah'],
    ];

    public function lihat(string $id): ResponseInterface
    {
        $roster = $this->roster();
        if (! $this->akses()->staf()) {
            $kelas = $roster->kelasMahasiswa((int) $id);
            if ($kelas === null) {
                return $this->tidakDitemukan('class');
            }
            $pengajar = $roster->pengajarKelasSaya((int) $kelas['id']);
            // Hanya tugas yang terbit dan sudah dibuka untuk kelas ini: syaratnya ada di dalam kueri.
            $tugas    = Tugas::daftar((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], true);
            $userId   = $this->akses()->identitas()->userId;
            $tugasIds = array_map(static fn (array $g): int => (int) $g['id'], $tugas);
            $keadaan  = [];
            foreach ($tugas as $g) {
                // Tugas kelompok: tenggat dan perpanjangannya milik kelompoknya untuk tugas itu.
                $grup = $g['mode'] === 'KELOMPOK' ? (Tugas::kelompokUntuk($g, (int) $kelas['id'], $userId, null)['id'] ?? null) : null;
                $keadaan[(int) $g['id']] = Tugas::keadaan((int) $g['id'], (int) $kelas['id'], $userId, $grup);
            }

            // Hanya pengumuman yang terbit dan sudah waktunya, milik mata kuliah ini atau kelas ini.
            $pengumuman = Pengumuman::daftar((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], true);

            return $this->halaman('kelas_mahasiswa', [
                'pengumuman' => $pengumuman,
                'dibaca'     => Pengumuman::sudahDibaca(array_map(static fn (array $n): int => (int) $n['id'], $pengumuman), $userId),
                'judul'     => $kelas['matkul_kode'] . ' ' . $kelas['name'],
                'kelas'     => $kelas,
                'pengajar'  => $pengajar,
                'orang'     => UserDirectory::byIds($pengajar),
                'pertemuan' => Struktur::jadwalKelas((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id']),
                // Hanya yang sudah terbit dan sudah waktunya: syaratnya ada di dalam kueri.
                'materi'    => Materi::daftar((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], true),
                'tugas'     => $tugas,
                'kiriman'   => Tugas::kirimanSaya($tugasIds, $userId),
                'keadaan'   => $keadaan,
            ]);
        }

        $kelas = $roster->kelas((int) $id);

        return $kelas === null ? $this->tidakDitemukan('class') : $this->tampil($kelas, [], null);
    }

    /**
     * POST /kelas/{id}/jadwal/{nomor}: tanggal, jam mulai dan jam selesai (WIB) serta ruang satu
     * pertemuan untuk kelas ini. Tanggal kosong mengosongkan jadwalnya.
     */
    public function jadwal(string $id, string $nomor): ResponseInterface
    {
        $kelas = $this->roster()->kelas((int) $id);
        if ($kelas === null) {
            return $this->tidakDitemukan('class');
        }
        if (! self::bolehUbah($kelas)) {
            return $this->terlarang('hanyaBaca');
        }
        $n     = (int) $nomor;
        $isian = [
            'tanggal' => trim((string) $this->request->getPost('tanggal')),
            'mulai'   => trim((string) $this->request->getPost('mulai')),
            'selesai' => trim((string) $this->request->getPost('selesai')),
            'ruang'   => trim((string) $this->request->getPost('ruang')),
        ];
        $galat = [];
        $mulai = $selesai = null;
        if (mb_strlen($isian['ruang']) > 60) {
            $galat[] = lang('Kelas.galat.ruang', [60]);
        }
        if ($isian['tanggal'] !== '' || $isian['mulai'] !== '' || $isian['selesai'] !== '') {
            $mulai   = Wib::keUtc($isian['tanggal'], $isian['mulai']);
            $selesai = Wib::keUtc($isian['tanggal'], $isian['selesai']);
            if ($mulai === null || $selesai === null) {
                $galat[] = lang('Kelas.galat.waktu');
            } elseif ($selesai <= $mulai) {
                $galat[] = lang('Kelas.galat.urutan');
            }
        }
        if ($galat !== []) {
            return $this->tampil($kelas, $galat, [$n => $isian], 422);
        }
        $hasil = Struktur::simpanJadwal((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], $n, $mulai, $selesai, $isian['ruang']);
        if ($hasil === null) {
            return $this->tidakDitemukan('pertemuan');
        }

        return redirect()->to('/kelas/' . (int) $kelas['id'] . '?pesan=' . ($hasil ? 'jadwal' : 'sama') . '#p-' . $n, 303);
    }

    /**
     * Jadwal hanya bisa diubah pada kelas yang tidak diarsipkan di tahun akademik aktif.
     *
     * @param array<string, mixed> $kelas
     */
    private static function bolehUbah(array $kelas): bool
    {
        return $kelas['archived_at'] === null && $kelas['tahun_status'] === 'active';
    }

    /**
     * @param array<string, mixed>                      $kelas
     * @param list<string>                              $galat
     * @param array<int, array<string, string>>|null $isian nomor pertemuan => isian yang ditolak, untuk ditampilkan lagi
     */
    private function tampil(array $kelas, array $galat, ?array $isian, int $status = 200): ResponseInterface
    {
        $roster    = $this->roster();
        $pengajar  = $roster->pengajar([(int) $kelas['id']])[(int) $kelas['id']] ?? [];
        $mahasiswa = $roster->mahasiswaAktif((int) $kelas['id']);
        $orang     = UserDirectory::byIds(array_merge([(string) $kelas['owner_id']], $pengajar, $mahasiswa));

        // Urut nomor induk; akun yang tidak ditemukan di LokaAuth diletakkan di akhir.
        usort($mahasiswa, static fn (string $a, string $b): int => [! isset($orang[$a]), $orang[$a]['nomor_induk'] ?? '', $a] <=> [! isset($orang[$b]), $orang[$b]['nomor_induk'] ?? '', $b]);

        $materi = Materi::daftar((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], false);

        $tugas = Tugas::daftar((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id'], false);

        return $this->halaman('kelas_lihat', [
            'tugas'     => $tugas,
            'dikirim'   => Tugas::hitungKiriman(array_map(static fn (array $g): int => (int) $g['id'], $tugas), $mahasiswa),
            'materi'    => $materi,
            'dibuka'    => Materi::hitungDibuka(array_map(static fn (array $m): int => (int) $m['id'], $materi), $mahasiswa),
            'judul'     => $kelas['matkul_kode'] . ' ' . $kelas['name'],
            'kelas'     => $kelas,
            'pengajar'  => $pengajar,
            'mahasiswa' => $mahasiswa,
            'orang'     => $orang,
            'pertemuan' => Struktur::jadwalKelas((int) $kelas['course_id'], (int) $kelas['academic_year_id'], (int) $kelas['id']),
            'bolehUbah' => self::bolehUbah($kelas),
            'isian'     => $isian ?? [],
            'galat'     => $galat,
            'pesan'     => $this->pesanDariQuery(self::PESAN),
        ], $status);
    }
}
