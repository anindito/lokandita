<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Struktur;
use App\Libraries\Tugas;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\UserDirectory;

/**
 * Beranda (SPEC-LOKAKELAS.md §3): staf melihat mata kuliah dan kelas yang boleh dilihatnya pada
 * tahun akademik aktif; mahasiswa melihat kelas tempat ia terdaftar AKTIF, dengan lencana pengumuman yang belum
 * dibaca dan tugas yang terbuka dan belum dikirim (SPEC-LOKAKELAS.md §9). Hanya membaca.
 */
final class Beranda extends BaseController
{
    public function index(): ResponseInterface
    {
        $roster = $this->roster();
        if (! $this->akses()->staf()) {
            $kelas  = $roster->kelasSaya();
            $userId = $this->akses()->identitas()->userId;
            $tugas  = [];
            foreach ($kelas as $k) {
                $tugas[(int) $k['id']] = Tugas::belumDikumpulkan((int) $k['course_id'], (int) $k['academic_year_id'], (int) $k['id'], $userId);
            }

            return $this->halaman('beranda_mahasiswa', [
                'judul'      => lang('Lokandita.beranda'),
                'kelas'      => $kelas,
                // Lencana per kelas: pengumuman yang belum dibaca, dan tugas yang terbuka dan belum dikirim.
                'pengumuman' => $this->lencana(),
                'tugas'      => $tugas,
            ]);
        }

        $tahun    = $roster->tahunAktif();
        $matkul   = $tahun === null ? [] : $roster->daftarMatkul((int) $tahun['id']);
        $kelas    = $tahun === null ? [] : $roster->daftarKelas((int) $tahun['id']);
        $pengajar = $roster->pengajar(array_map(static fn ($k) => (int) $k['id'], $kelas));

        return $this->halaman('beranda_staf', [
            'judul'     => lang('Lokandita.beranda'),
            'tahun'     => $tahun,
            'matkul'    => $matkul,
            'disiapkan' => $tahun === null ? [] : Struktur::disiapkanDari(array_map(static fn ($m) => (int) $m['id'], $matkul), (int) $tahun['id']),
            'kelas'     => $kelas,
            'pengajar'  => $pengajar,
            // Nama pengajar dibaca dari direktori LokaAuth; tidak disalin.
            'orang'     => UserDirectory::byIds(array_merge([], ...array_values($pengajar))),
        ]);
    }
}
