<?php

declare(strict_types=1);

namespace App\Policy;

use Lokandita\Auth\Identity;
use Lokandita\Auth\RosterDb;

/**
 * Satu-satunya tempat aturan "siapa boleh apa" LokaKelas (SPEC-LOKAKELAS.md §3).
 *
 * Aturannya berbentuk syarat SQL yang ditempelkan ke kueri roster (App\Libraries\Roster),
 * sehingga baris di luar hak pengguna tidak pernah terbaca — bukan dibaca dulu lalu
 * disembunyikan. Peran global berasal dari LokaAuth. Peran lingkup diturunkan dari view
 * roster (KONTRAK.md §18) pada setiap permintaan; tidak ada kolom peran dan tidak ada yang
 * disimpan melewati satu permintaan:
 *   pengampu  = roster_courses.owner_id (juga bertindak sebagai pengajar semua kelasnya)
 *   pengajar  = roster_class_teachers
 *   mahasiswa = roster_enrollments berstatus AKTIF, kelas tidak diarsipkan, tahun akademik aktif
 *
 * Alias yang dipakai syarat: `c` = roster_courses, `k` = roster_classes,
 * `e` = roster_enrollments, `t` = roster_academic_years. Kueri yang memakai syarat ini wajib
 * memakai alias yang sama.
 *
 * Tabel LokaKelas sendiri tidak pernah di-join dengan roster (KONTRAK.md §18): mata kuliah,
 * tahun atau kelasnya lebih dulu dibaca dari roster DENGAN syarat di sini, lalu kueri pada
 * tabel LokaKelas diikat ke id yang lolos itu.
 */
final class Akses
{
    private const SEMUA = '1 = 1';
    private const TIDAK = '1 = 0';

    private readonly string $u; // id pengguna, sudah di-escape dan berkutip untuk SQL

    public function __construct(private readonly Identity $identitas)
    {
        $this->u = "'" . RosterDb::conn()->real_escape_string($identitas->userId) . "'";
    }

    public function identitas(): Identity
    {
        return $this->identitas;
    }

    public function superadmin(): bool
    {
        return $this->identitas->globalRole === 'superadmin';
    }

    public function dosen(): bool
    {
        return $this->identitas->globalRole === 'dosen';
    }

    /**
     * Superadmin atau dosen. Mahasiswa tidak pernah mendapat tindakan staf.
     */
    public function staf(): bool
    {
        return $this->superadmin() || $this->dosen();
    }

    public function mahasiswa(): bool
    {
        return $this->identitas->globalRole === 'mahasiswa';
    }

    /**
     * Mata kuliah PADA SATU TAHUN (alias `c` dan `t`) yang boleh DILIHAT: superadmin semua;
     * pengampunya; dosen yang mengajar salah satu kelasnya PADA TAHUN ITU.
     */
    public function lihatMatkulTahun(): string
    {
        if ($this->superadmin()) {
            return self::SEMUA;
        }
        if (! $this->dosen()) {
            return self::TIDAK;
        }

        return "(c.owner_id = {$this->u} OR EXISTS (
            SELECT 1 FROM roster_classes kx JOIN roster_class_teachers ctx ON ctx.class_id = kx.id
            WHERE kx.course_id = c.id AND kx.academic_year_id = t.id AND ctx.user_id = {$this->u}))";
    }

    /**
     * Mata kuliah yang DIAMPU — isi tingkat mata kuliah (pertemuan; materi dan tugas di tahap
     * berikutnya) dan penyalinan dari tahun sebelumnya: superadmin semua; dosen hanya yang
     * diampunya. Pengajar tidak termasuk (SPEC-LOKAKELAS.md §17 butir 3).
     */
    public function ampuMatkul(): string
    {
        if ($this->superadmin()) {
            return self::SEMUA;
        }

        return $this->dosen() ? "c.owner_id = {$this->u}" : self::TIDAK;
    }

    /**
     * Kelas yang boleh DILIHAT dan DIJALANKAN staf (jadwal per kelas): superadmin semua;
     * pengampu semua kelas mata kuliahnya; pengajar kelas yang ditugaskan kepadanya.
     */
    public function lihatKelas(): string
    {
        if ($this->superadmin()) {
            return self::SEMUA;
        }
        if (! $this->dosen()) {
            return self::TIDAK;
        }

        return "(c.owner_id = {$this->u} OR EXISTS (
            SELECT 1 FROM roster_class_teachers ctx WHERE ctx.class_id = k.id AND ctx.user_id = {$this->u}))";
    }

    /**
     * Kelas tempat pengguna ini MAHASISWA (SPEC-LOKAKELAS.md §3): pendaftaran AKTIF miliknya,
     * kelas tidak diarsipkan, tahun akademik aktif.
     */
    public function kelasMahasiswa(): string
    {
        if (! $this->mahasiswa()) {
            return self::TIDAK;
        }

        return "(e.user_id = {$this->u} AND e.status = 'AKTIF' AND k.archived_at IS NULL AND t.status = 'active')";
    }
}
