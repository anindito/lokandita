<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K3 — materi (SPEC-LOKAKELAS.md §6, §11); KONTRAK.md §26.
 *
 *   dokumen       satu berkas di volume /srv/berkas: kunci acak, ukuran, SHA-256, nama asli
 *                 (sebagai teks saja) dan tipe menurut ISI-nya. Ditulis sekali, tidak pernah
 *                 diubah atau dihapus. Kolom kunci, byte dan sha256 dipakai infra/uji-restore.sh.
 *   materi        berkas, tautan atau teks; tingkat mata kuliah (class_id NULL) atau tingkat
 *                 kelas; menempel ke satu pertemuan atau umum (pertemuan_id NULL).
 *   materi_versi  versi berkas sebuah materi BERKAS; mahasiswa hanya mendapat yang terbaru.
 *   akses_materi  jejak: kapan seorang mahasiswa pertama dan terakhir membuka sebuah materi.
 *
 * Materi terjadwal = status TERBIT dengan terbit_pada di masa depan. Mahasiswa hanya melihat
 * baris dengan status TERBIT dan terbit_pada <= UTC_TIMESTAMP() (App\Libraries\Materi::TERLIHAT).
 *
 * Tidak ada kunci asing lintas skema; tidak ada kolom yang menyalin isi roster.
 */
final class BuatMateri extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    public function up(): void
    {
        $this->db->query("
            CREATE TABLE dokumen (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                kunci            CHAR(32) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
                byte             BIGINT UNSIGNED NOT NULL,
                sha256           CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
                nama_asli        VARCHAR(255) NOT NULL,
                tipe             ENUM('pdf','pptx','docx','xlsx','zip','jpeg','png','webp') NOT NULL,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                class_id         BIGINT UNSIGNED NULL,
                diunggah_oleh    CHAR(36) NOT NULL,
                diunggah_pada    DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_dokumen_kunci (kunci),
                KEY ix_dokumen_matkul (course_id, academic_year_id)
            ) " . self::OPSI);

        $this->db->query("
            CREATE TABLE materi (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                class_id         BIGINT UNSIGNED NULL,
                pertemuan_id     BIGINT UNSIGNED NULL,
                jenis            ENUM('BERKAS','TAUTAN','TEKS') NOT NULL,
                judul            VARCHAR(190) NOT NULL,
                tautan           VARCHAR(2000) NULL,
                teks             MEDIUMTEXT NULL,
                status           ENUM('DRAF','TERBIT','ARSIP') NOT NULL DEFAULT 'DRAF',
                terbit_pada      DATETIME NULL,
                dibuat_oleh      CHAR(36) NOT NULL,
                dibuat_pada      DATETIME NOT NULL,
                diubah_oleh      CHAR(36) NOT NULL,
                diubah_pada      DATETIME NOT NULL,
                PRIMARY KEY (id),
                KEY ix_materi_matkul (course_id, academic_year_id, class_id),
                KEY ix_materi_kelas (class_id),
                CONSTRAINT ck_materi_terbit CHECK (status <> 'TERBIT' OR terbit_pada IS NOT NULL),
                CONSTRAINT fk_materi_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id),
                CONSTRAINT fk_materi_pertemuan FOREIGN KEY (pertemuan_id) REFERENCES pertemuan (id)
            ) " . self::OPSI);

        $this->db->query('
            CREATE TABLE materi_versi (
                id          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                materi_id   BIGINT UNSIGNED NOT NULL,
                versi       INT UNSIGNED NOT NULL,
                dokumen_id  BIGINT UNSIGNED NOT NULL,
                dibuat_oleh CHAR(36) NOT NULL,
                dibuat_pada DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_materi_versi (materi_id, versi),
                CONSTRAINT fk_versi_materi FOREIGN KEY (materi_id) REFERENCES materi (id),
                CONSTRAINT fk_versi_dokumen FOREIGN KEY (dokumen_id) REFERENCES dokumen (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE akses_materi (
                materi_id       BIGINT UNSIGNED NOT NULL,
                user_id         CHAR(36) NOT NULL,
                class_id        BIGINT UNSIGNED NOT NULL,
                pertama_dibuka  DATETIME NOT NULL,
                terakhir_dibuka DATETIME NOT NULL,
                PRIMARY KEY (materi_id, user_id),
                KEY ix_akses_user (user_id),
                CONSTRAINT fk_akses_materi FOREIGN KEY (materi_id) REFERENCES materi (id)
            ) ' . self::OPSI);
    }

    public function down(): void
    {
        // Sengaja kosong: tidak ada penghapusan permanen materi, dokumen atau jejaknya (CLAUDE.md).
    }
}
