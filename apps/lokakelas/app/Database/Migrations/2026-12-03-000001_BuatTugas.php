<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K4 — tugas perorangan (SPEC-LOKAKELAS.md §7, §12); KONTRAK.md §27.
 *
 *   tugas           tingkat mata kuliah (class_id NULL) atau tingkat kelas; menempel ke satu
 *                   pertemuan atau umum; bentuk kiriman, tipe berkas yang boleh, skala nilai.
 *   tugas_kelas     per tugas per kelas: waktu buka, tenggat, batas akhir kiriman terlambat, dan
 *                   rilis nilai. Tugas baru terbuka bagi sebuah kelas bila baris ini berisi waktu.
 *   perpanjangan    tenggat baru untuk satu mahasiswa; hanya bertambah, baris terbaru yang berlaku.
 *   kiriman         satu baris per VERSI kiriman seorang mahasiswa; tidak pernah diubah.
 *   kiriman_berkas  berkas sebuah versi kiriman (baris `dokumen`).
 *   nilai           per tugas per mahasiswa: skor, umpan balik, berkas umpan balik.
 *
 * Tidak ada kunci asing lintas skema; tidak ada kolom yang menyalin isi roster. `class_id` pada
 * kiriman dan nilai adalah kelas mahasiswa itu SAAT baris ditulis (SPEC-LOKAKELAS.md §18 butir 7).
 */
final class BuatTugas extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    public function up(): void
    {
        $this->db->query("
            CREATE TABLE tugas (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                class_id         BIGINT UNSIGNED NULL,
                pertemuan_id     BIGINT UNSIGNED NULL,
                judul            VARCHAR(190) NOT NULL,
                petunjuk         MEDIUMTEXT NOT NULL,
                mode             ENUM('INDIVIDU','KELOMPOK') NOT NULL DEFAULT 'INDIVIDU',
                bentuk           ENUM('BERKAS','TEKS','KEDUANYA') NOT NULL,
                tipe_boleh       SET('pdf','pptx','docx','xlsx','zip','jpeg','png','webp') NOT NULL,
                maks_berkas      TINYINT UNSIGNED NOT NULL DEFAULT 1,
                skor_maks        SMALLINT UNSIGNED NOT NULL DEFAULT 100,
                terima_terlambat TINYINT(1) NOT NULL DEFAULT 0,
                status           ENUM('DRAF','TERBIT','ARSIP') NOT NULL DEFAULT 'DRAF',
                dibuat_oleh      CHAR(36) NOT NULL,
                dibuat_pada      DATETIME NOT NULL,
                diubah_oleh      CHAR(36) NOT NULL,
                diubah_pada      DATETIME NOT NULL,
                PRIMARY KEY (id),
                KEY ix_tugas_matkul (course_id, academic_year_id, class_id),
                CONSTRAINT ck_tugas_berkas CHECK (maks_berkas BETWEEN 1 AND 5),
                CONSTRAINT ck_tugas_skor CHECK (skor_maks BETWEEN 1 AND 1000),
                CONSTRAINT fk_tugas_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id),
                CONSTRAINT fk_tugas_pertemuan FOREIGN KEY (pertemuan_id) REFERENCES pertemuan (id)
            ) " . self::OPSI);

        $this->db->query('
            CREATE TABLE tugas_kelas (
                tugas_id     BIGINT UNSIGNED NOT NULL,
                class_id     BIGINT UNSIGNED NOT NULL,
                buka_pada    DATETIME NULL,
                tenggat      DATETIME NULL,
                batas_akhir  DATETIME NULL,
                dirilis_pada DATETIME NULL,
                dirilis_oleh CHAR(36) NULL,
                diubah_oleh  CHAR(36) NOT NULL,
                diubah_pada  DATETIME NOT NULL,
                PRIMARY KEY (tugas_id, class_id),
                KEY ix_tugas_kelas_kelas (class_id),
                CONSTRAINT ck_tk_lengkap CHECK ((buka_pada IS NULL) = (tenggat IS NULL)),
                CONSTRAINT ck_tk_urutan CHECK (tenggat IS NULL OR tenggat > buka_pada),
                CONSTRAINT ck_tk_akhir CHECK (batas_akhir IS NULL OR (tenggat IS NOT NULL AND batas_akhir > tenggat)),
                CONSTRAINT fk_tk_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE perpanjangan (
                id          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                tugas_id    BIGINT UNSIGNED NOT NULL,
                class_id    BIGINT UNSIGNED NOT NULL,
                user_id     CHAR(36) NOT NULL,
                tenggat     DATETIME NOT NULL,
                alasan      VARCHAR(500) NOT NULL,
                dibuat_oleh CHAR(36) NOT NULL,
                dibuat_pada DATETIME NOT NULL,
                PRIMARY KEY (id),
                KEY ix_perpanjangan (tugas_id, user_id, id),
                CONSTRAINT fk_perpanjangan_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE kiriman (
                id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                tugas_id        BIGINT UNSIGNED NOT NULL,
                class_id        BIGINT UNSIGNED NOT NULL,
                user_id         CHAR(36) NOT NULL,
                versi           INT UNSIGNED NOT NULL,
                teks            MEDIUMTEXT NULL,
                tautan          VARCHAR(2000) NULL,
                terlambat       TINYINT(1) NOT NULL,
                tenggat_berlaku DATETIME NOT NULL,
                dikirim_pada    DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_kiriman_versi (tugas_id, user_id, versi),
                KEY ix_kiriman_kelas (tugas_id, class_id),
                KEY ix_kiriman_user (user_id),
                CONSTRAINT fk_kiriman_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE kiriman_berkas (
                kiriman_id BIGINT UNSIGNED NOT NULL,
                urutan     TINYINT UNSIGNED NOT NULL,
                dokumen_id BIGINT UNSIGNED NOT NULL,
                PRIMARY KEY (kiriman_id, urutan),
                CONSTRAINT fk_kb_kiriman FOREIGN KEY (kiriman_id) REFERENCES kiriman (id),
                CONSTRAINT fk_kb_dokumen FOREIGN KEY (dokumen_id) REFERENCES dokumen (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE nilai (
                tugas_id      BIGINT UNSIGNED NOT NULL,
                user_id       CHAR(36) NOT NULL,
                class_id      BIGINT UNSIGNED NOT NULL,
                skor          DECIMAL(6,2) NOT NULL,
                umpan_balik   TEXT NOT NULL,
                dokumen_id    BIGINT UNSIGNED NULL,
                versi_dinilai INT UNSIGNED NULL,
                dinilai_oleh  CHAR(36) NOT NULL,
                dinilai_pada  DATETIME NOT NULL,
                PRIMARY KEY (tugas_id, user_id),
                KEY ix_nilai_user (user_id),
                CONSTRAINT ck_nilai_skor CHECK (skor >= 0),
                CONSTRAINT fk_nilai_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id),
                CONSTRAINT fk_nilai_dokumen FOREIGN KEY (dokumen_id) REFERENCES dokumen (id)
            ) ' . self::OPSI);
    }

    public function down(): void
    {
        // Sengaja kosong: tidak ada penghapusan permanen tugas, kiriman atau nilai (CLAUDE.md).
    }
}
