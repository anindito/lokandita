<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K2 — akses dan struktur (SPEC-LOKAKELAS.md §3, §4, §5); KONTRAK.md §25.
 *
 *   log_audit         hanya bertambah; ditulis dalam transaksi yang sama dengan perubahannya.
 *   matkul_tahun      satu baris per mata kuliah PADA SATU tahun akademik, sejak isinya disiapkan
 *                     (mulai kosong atau disalin). Tanpa baris = "belum disiapkan".
 *   pertemuan         pertemuan 1–16 satu mata kuliah pada satu tahun akademik.
 *   jadwal_pertemuan  jadwal satu pertemuan untuk satu kelas (mulai, selesai, ruang).
 *
 * Isi tingkat mata kuliah selalu berkunci course_id + academic_year_id: mata kuliah di roster
 * adalah baris yang sama setiap tahun, jadi tanpa tahun isinya akan dipakai bersama semua tahun.
 *
 * course_id, academic_year_id dan class_id adalah id roster (KONTRAK.md §18) dan id pengguna
 * adalah users.id LokaAuth: BIGINT/CHAR biasa, tanpa kunci asing lintas skema. Tidak ada kolom
 * yang menyalin isi roster (nama kelas, nama mata kuliah, daftar mahasiswa).
 */
final class BuatStruktur extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    public function up(): void
    {
        $this->db->query('
            CREATE TABLE log_audit (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                pelaku_id        CHAR(36)     NOT NULL,
                aksi             VARCHAR(60)  NOT NULL,
                target_tipe      VARCHAR(30)  NULL,
                target_id        VARCHAR(36)  NULL,
                course_id        BIGINT UNSIGNED NULL,
                academic_year_id BIGINT UNSIGNED NULL,
                class_id         BIGINT UNSIGNED NULL,
                sebelum          JSON         NULL,
                sesudah          JSON         NULL,
                ip               VARCHAR(45)  NULL,
                user_agent       VARCHAR(255) NULL,
                dibuat_pada      DATETIME     NOT NULL,
                PRIMARY KEY (id),
                KEY ix_audit_waktu (dibuat_pada),
                KEY ix_audit_pelaku (pelaku_id, dibuat_pada),
                KEY ix_audit_aksi (aksi, dibuat_pada),
                KEY ix_audit_matkul (course_id, academic_year_id, dibuat_pada)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE matkul_tahun (
                course_id             BIGINT UNSIGNED NOT NULL,
                academic_year_id      BIGINT UNSIGNED NOT NULL,
                asal_academic_year_id BIGINT UNSIGNED NULL,
                disiapkan_oleh        CHAR(36) NOT NULL,
                disiapkan_pada        DATETIME NOT NULL,
                PRIMARY KEY (course_id, academic_year_id)
            ) ' . self::OPSI);

        $this->db->query("
            CREATE TABLE pertemuan (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                nomor            TINYINT UNSIGNED NOT NULL,
                jenis            ENUM('BIASA','UTS','UAS') NOT NULL DEFAULT 'BIASA',
                judul            VARCHAR(190) NOT NULL DEFAULT '',
                diubah_oleh      CHAR(36) NOT NULL,
                diubah_pada      DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_pertemuan (course_id, academic_year_id, nomor),
                CONSTRAINT ck_pertemuan_nomor CHECK (nomor BETWEEN 1 AND 16),
                CONSTRAINT fk_pertemuan_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id)
            ) " . self::OPSI);

        $this->db->query("
            CREATE TABLE jadwal_pertemuan (
                id           BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                pertemuan_id BIGINT UNSIGNED NOT NULL,
                class_id     BIGINT UNSIGNED NOT NULL,
                mulai        DATETIME NULL,
                selesai      DATETIME NULL,
                ruang        VARCHAR(60) NOT NULL DEFAULT '',
                diubah_oleh  CHAR(36) NOT NULL,
                diubah_pada  DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_jadwal (pertemuan_id, class_id),
                KEY ix_jadwal_kelas (class_id),
                CONSTRAINT ck_jadwal_urut CHECK (mulai IS NULL OR selesai IS NULL OR selesai > mulai),
                CONSTRAINT fk_jadwal_pertemuan FOREIGN KEY (pertemuan_id) REFERENCES pertemuan (id)
            ) " . self::OPSI);
    }

    public function down(): void
    {
        // Sengaja kosong: tidak ada penghapusan permanen baris audit (CLAUDE.md).
    }
}
