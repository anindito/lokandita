<?php

declare(strict_types=1);

namespace App\Libraries;

use App\Policy\Akses;
use Lokandita\Auth\RosterDb;

/**
 * Pembacaan struktur akademik lewat lima view roster (KONTRAK.md §18), sebagai `roster_reader`.
 * Setiap kueri yang menyentuh mata kuliah, kelas atau pendaftaran memuat syarat dari
 * App\Policy\Akses; tidak ada fungsi di sini yang mengambil mata kuliah atau kelas hanya
 * berdasarkan id.
 *
 * Hanya nama view yang disebut, tanpa nama skema; tidak ada join dengan skema LokaKelas dan
 * tidak ada yang ditulis: LokaKelas tidak pernah mengubah dan tidak pernah menyalin roster.
 */
final class Roster
{
    public function __construct(private readonly Akses $akses)
    {
    }

    /**
     * @param list<int|string> $ikat
     *
     * @return list<array<string, mixed>>
     */
    private function baris(string $sql, array $ikat = []): array
    {
        return RosterDb::conn()->execute_query($sql, $ikat)->fetch_all(MYSQLI_ASSOC);
    }

    /**
     * @return array<string, mixed>|null
     */
    public function tahunAktif(): ?array
    {
        return $this->baris("SELECT id, label, starts_on, status FROM roster_academic_years WHERE status = 'active'")[0] ?? null;
    }

    /**
     * Mata kuliah yang boleh dilihat pengguna ini pada satu tahun akademik, dengan tanda `diampu`.
     *
     * @return list<array<string, mixed>>
     */
    public function daftarMatkul(int $tahunId): array
    {
        return $this->baris("
            SELECT c.id, c.code, c.name, c.owner_id, ({$this->akses->ampuMatkul()}) AS diampu
            FROM roster_courses c JOIN roster_academic_years t ON t.id = ?
            WHERE {$this->akses->lihatMatkulTahun()}
            ORDER BY c.code", [$tahunId]);
    }

    /**
     * Satu mata kuliah pada satu tahun akademik.
     *
     * @return array<string, mixed>|null null bila mata kuliah atau tahunnya tidak ada ATAU di luar hak pengguna
     */
    public function matkulTahun(int $matkulId, int $tahunId): ?array
    {
        return $this->baris("
            SELECT c.id, c.code, c.name, c.owner_id, ({$this->akses->ampuMatkul()}) AS diampu,
                   t.id AS tahun_id, t.label AS tahun_label, t.starts_on AS tahun_mulai, t.status AS tahun_status
            FROM roster_courses c JOIN roster_academic_years t ON t.id = ?
            WHERE c.id = ? AND {$this->akses->lihatMatkulTahun()}", [$tahunId, $matkulId])[0] ?? null;
    }

    /**
     * Tahun akademik yang dimulai SEBELUM tahun $tahunId, terbaru lebih dulu — calon sumber
     * penyalinan. Tahun sendiri bukan data yang dibatasi; mata kuliahnya sudah diperiksa pemanggil.
     *
     * @return list<array<string, mixed>>
     */
    public function tahunSebelum(int $tahunId): array
    {
        return $this->baris('
            SELECT s.id, s.label, s.starts_on
            FROM roster_academic_years s JOIN roster_academic_years t ON t.id = ?
            WHERE s.starts_on < t.starts_on
            ORDER BY s.starts_on DESC, s.id DESC', [$tahunId]);
    }

    /**
     * Kelas yang boleh dilihat staf ini pada satu tahun akademik; bila $matkulId diisi, hanya
     * kelas mata kuliah itu.
     *
     * @return list<array<string, mixed>>
     */
    public function daftarKelas(int $tahunId, ?int $matkulId = null): array
    {
        $ikat   = [$tahunId];
        $syarat = '';
        if ($matkulId !== null) {
            $syarat = ' AND k.course_id = ?';
            $ikat[] = $matkulId;
        }

        return $this->baris("
            SELECT k.id, k.course_id, k.academic_year_id, k.name, k.archived_at,
                   c.code AS matkul_kode, c.name AS matkul_nama, c.owner_id,
                   (SELECT COUNT(*) FROM roster_enrollments ex WHERE ex.class_id = k.id AND ex.status = 'AKTIF') AS jumlah_aktif
            FROM roster_classes k JOIN roster_courses c ON c.id = k.course_id
            WHERE k.academic_year_id = ?{$syarat} AND {$this->akses->lihatKelas()}
            ORDER BY c.code, k.name", $ikat);
    }

    /**
     * Satu kelas untuk STAF.
     *
     * @return array<string, mixed>|null null bila tidak ada ATAU di luar hak pengguna
     */
    public function kelas(int $id): ?array
    {
        return $this->baris("
            SELECT k.id, k.course_id, k.academic_year_id, k.name, k.archived_at,
                   c.code AS matkul_kode, c.name AS matkul_nama, c.owner_id, ({$this->akses->ampuMatkul()}) AS diampu,
                   t.label AS tahun_label, t.status AS tahun_status
            FROM roster_classes k
            JOIN roster_courses c ON c.id = k.course_id
            JOIN roster_academic_years t ON t.id = k.academic_year_id
            WHERE k.id = ? AND {$this->akses->lihatKelas()}", [$id])[0] ?? null;
    }

    /**
     * Satu kelas untuk MAHASISWA-nya: hanya kelas tempat ia terdaftar AKTIF, tidak diarsipkan,
     * pada tahun akademik aktif.
     *
     * @return array<string, mixed>|null null bila tidak ada ATAU ia bukan mahasiswa kelas itu
     */
    public function kelasMahasiswa(int $id): ?array
    {
        return $this->baris("
            SELECT k.id, k.course_id, k.academic_year_id, k.name, k.archived_at,
                   c.code AS matkul_kode, c.name AS matkul_nama, c.owner_id,
                   t.label AS tahun_label, t.status AS tahun_status
            FROM roster_enrollments e
            JOIN roster_classes k ON k.id = e.class_id
            JOIN roster_courses c ON c.id = k.course_id
            JOIN roster_academic_years t ON t.id = k.academic_year_id
            WHERE k.id = ? AND {$this->akses->kelasMahasiswa()}", [$id])[0] ?? null;
    }

    /**
     * Kelas-kelas pengguna ini sebagai mahasiswa.
     *
     * @return list<array<string, mixed>>
     */
    public function kelasSaya(): array
    {
        return $this->baris("
            SELECT k.id, k.course_id, k.academic_year_id, k.name, c.code AS matkul_kode, c.name AS matkul_nama
            FROM roster_enrollments e
            JOIN roster_classes k ON k.id = e.class_id
            JOIN roster_courses c ON c.id = k.course_id
            JOIN roster_academic_years t ON t.id = k.academic_year_id
            WHERE {$this->akses->kelasMahasiswa()}
            ORDER BY c.code, k.name");
    }

    /**
     * id pengajar per kelas, untuk staf. Syarat lihat ikut di kueri: kelas di luar hak pengguna
     * tidak menghasilkan baris.
     *
     * @param list<int> $kelasIds
     *
     * @return array<int, list<string>>
     */
    public function pengajar(array $kelasIds): array
    {
        $kelasIds = array_values(array_unique(array_map('intval', $kelasIds)));
        if ($kelasIds === []) {
            return [];
        }
        $tanda = implode(',', array_fill(0, count($kelasIds), '?'));
        $hasil = [];
        $baris = $this->baris("
            SELECT ct.class_id, ct.user_id
            FROM roster_class_teachers ct
            JOIN roster_classes k ON k.id = ct.class_id
            JOIN roster_courses c ON c.id = k.course_id
            WHERE ct.class_id IN ({$tanda}) AND {$this->akses->lihatKelas()}
            ORDER BY ct.class_id, ct.user_id", $kelasIds);
        foreach ($baris as $b) {
            $hasil[(int) $b['class_id']][] = (string) $b['user_id'];
        }

        return $hasil;
    }

    /**
     * id pengajar kelas tempat pengguna ini mahasiswa. Kelas lain tidak menghasilkan baris.
     *
     * @return list<string>
     */
    public function pengajarKelasSaya(int $kelasId): array
    {
        return array_map('strval', array_column($this->baris("
            SELECT ct.user_id
            FROM roster_class_teachers ct
            JOIN roster_classes k ON k.id = ct.class_id
            JOIN roster_academic_years t ON t.id = k.academic_year_id
            JOIN roster_enrollments e ON e.class_id = k.id
            WHERE ct.class_id = ? AND {$this->akses->kelasMahasiswa()}
            ORDER BY ct.user_id", [$kelasId]), 'user_id'));
    }

    /**
     * id mahasiswa AKTIF satu kelas, untuk staf, dengan syarat lihat yang sama.
     *
     * @return list<string>
     */
    public function mahasiswaAktif(int $kelasId): array
    {
        return array_map('strval', array_column($this->baris("
            SELECT e.user_id
            FROM roster_enrollments e
            JOIN roster_classes k ON k.id = e.class_id
            JOIN roster_courses c ON c.id = k.course_id
            WHERE e.class_id = ? AND e.status = 'AKTIF' AND {$this->akses->lihatKelas()}
            ORDER BY e.id", [$kelasId]), 'user_id'));
    }

    /**
     * id mahasiswa AKTIF satu kelas, untuk siapa pun yang boleh di kelas itu: staf dengan syarat
     * lihat yang sama, MAHASISWA hanya untuk kelas tempat ia sendiri terdaftar aktif (teman
     * sekelasnya). Dipakai tugas kelompok: siapa anggota kelompok yang masih di kelas ini.
     * Untuk kelas lain hasilnya kosong.
     *
     * @return list<string>
     */
    public function aktifDiKelas(int $kelasId): array
    {
        if (! $this->akses->mahasiswa()) {
            return $this->mahasiswaAktif($kelasId);
        }
        if ($this->kelasMahasiswa($kelasId) === null) {
            return [];
        }

        return array_map('strval', array_column($this->baris("
            SELECT e.user_id FROM roster_enrollments e WHERE e.class_id = ? AND e.status = 'AKTIF' ORDER BY e.id", [$kelasId]), 'user_id'));
    }
}
