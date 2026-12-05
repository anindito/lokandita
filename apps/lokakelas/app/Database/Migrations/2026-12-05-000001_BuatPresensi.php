<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K6 — presensi (SPEC-LOKAKELAS.md §10); KONTRAK.md §30.
 *
 *   lembar_presensi   satu lembar per kelas per pertemuan (kunci unik). `tanggal` adalah tanggal
 *                     Asia/Jakarta yang dipilih saat lembar dibuka; jendela koreksi pengajar
 *                     dihitung dari tanggal itu.
 *   presensi          keadaan SEKARANG satu mahasiswa pada satu lembar. status NULL = belum diisi.
 *   presensi_riwayat  setiap perubahan status atau keterangan: siapa, kapan, dari apa ke apa, dan
 *                     apakah dilakukan sesudah jendela koreksi. Hanya bertambah.
 *
 * matkul_tahun mendapat kolom ambang_presensi (persen 1–100, NULL = belum diatur).
 *
 * Semuanya tambahan; tidak ada baris yang diubah atau dihapus. Tidak ada rute yang menghapus
 * baris ketiga tabel ini.
 */
final class BuatPresensi extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    private const STATUS = "ENUM('HADIR','TERLAMBAT','IZIN','SAKIT','ALPA')";

    public function up(): void
    {
        $this->db->query('
            ALTER TABLE matkul_tahun
                ADD COLUMN ambang_presensi TINYINT UNSIGNED NULL,
                ADD CONSTRAINT ck_matkul_ambang CHECK (ambang_presensi IS NULL OR ambang_presensi BETWEEN 1 AND 100)');

        $this->db->query('
            CREATE TABLE lembar_presensi (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                pertemuan_id     BIGINT UNSIGNED NOT NULL,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                class_id         BIGINT UNSIGNED NOT NULL,
                tanggal          DATE NOT NULL,
                dibuka_oleh      CHAR(36) NOT NULL,
                dibuka_pada      DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_lembar (pertemuan_id, class_id),
                KEY ix_lembar_kelas (class_id),
                KEY ix_lembar_matkul (course_id, academic_year_id),
                CONSTRAINT fk_lembar_pertemuan FOREIGN KEY (pertemuan_id) REFERENCES pertemuan (id),
                CONSTRAINT fk_lembar_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE presensi (
                id          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                lembar_id   BIGINT UNSIGNED NOT NULL,
                user_id     CHAR(36) NOT NULL,
                status      ' . self::STATUS . ' NULL,
                keterangan  VARCHAR(100) NOT NULL DEFAULT \'\',
                diubah_oleh CHAR(36) NULL,
                diubah_pada DATETIME NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_presensi (lembar_id, user_id),
                KEY ix_presensi_user (user_id),
                CONSTRAINT fk_presensi_lembar FOREIGN KEY (lembar_id) REFERENCES lembar_presensi (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE presensi_riwayat (
                id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                presensi_id     BIGINT UNSIGNED NOT NULL,
                status_lama     ' . self::STATUS . ' NULL,
                status_baru     ' . self::STATUS . ' NOT NULL,
                keterangan_lama VARCHAR(100) NOT NULL DEFAULT \'\',
                keterangan_baru VARCHAR(100) NOT NULL DEFAULT \'\',
                setelah_batas   TINYINT UNSIGNED NOT NULL DEFAULT 0,
                oleh            CHAR(36) NOT NULL,
                pada            DATETIME NOT NULL,
                PRIMARY KEY (id),
                KEY ix_riwayat_presensi (presensi_id),
                KEY ix_riwayat_oleh (oleh),
                CONSTRAINT fk_riwayat_presensi FOREIGN KEY (presensi_id) REFERENCES presensi (id)
            ) ' . self::OPSI);
    }

    public function down(): void
    {
        // Sengaja kosong: presensi adalah bukti (SPEC-LOKAKELAS.md §10) dan tidak pernah dihapus (CLAUDE.md).
    }
}
