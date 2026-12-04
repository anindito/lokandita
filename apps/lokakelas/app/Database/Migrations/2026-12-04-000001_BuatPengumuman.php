<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K5 — pengumuman (SPEC-LOKAKELAS.md §9); KONTRAK.md §28.
 *
 *   pengumuman           judul dan isi Markdown; sasarannya satu kelas (class_id), semua kelas
 *                        sebuah mata kuliah pada satu tahun (class_id NULL), atau satu pertemuan
 *                        sebuah kelas (class_id dan pertemuan_id). Tidak pernah dihapus: yang
 *                        dibuang dari tampilan menjadi ARSIP.
 *   pengumuman_lampiran  berkas lampiran (baris dokumen, KONTRAK.md §26), bernomor di dalam
 *                        pengumumannya. Lampiran yang dilepas tetap ada barisnya dan berkasnya.
 *   pengumuman_baca      kapan seorang mahasiswa PERTAMA membuka sebuah pengumuman.
 *
 * Pengumuman terjadwal = status TERBIT dengan terbit_pada di masa depan. Mahasiswa hanya melihat
 * baris dengan status TERBIT dan terbit_pada <= UTC_TIMESTAMP() (App\Libraries\Pengumuman::TERLIHAT).
 *
 * Tidak ada kunci asing lintas skema; tidak ada kolom yang menyalin isi roster.
 */
final class BuatPengumuman extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    public function up(): void
    {
        $this->db->query("
            CREATE TABLE pengumuman (
                id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                course_id        BIGINT UNSIGNED NOT NULL,
                academic_year_id BIGINT UNSIGNED NOT NULL,
                class_id         BIGINT UNSIGNED NULL,
                pertemuan_id     BIGINT UNSIGNED NULL,
                judul            VARCHAR(190) NOT NULL,
                isi              MEDIUMTEXT NOT NULL,
                status           ENUM('DRAF','TERBIT','ARSIP') NOT NULL DEFAULT 'DRAF',
                terbit_pada      DATETIME NULL,
                disematkan       TINYINT(1) NOT NULL DEFAULT 0,
                disunting_pada   DATETIME NULL,
                dibuat_oleh      CHAR(36) NOT NULL,
                dibuat_pada      DATETIME NOT NULL,
                diubah_oleh      CHAR(36) NOT NULL,
                diubah_pada      DATETIME NOT NULL,
                PRIMARY KEY (id),
                KEY ix_pengumuman_matkul (course_id, academic_year_id, class_id),
                KEY ix_pengumuman_kelas (class_id),
                CONSTRAINT ck_pengumuman_terbit CHECK (status <> 'TERBIT' OR terbit_pada IS NOT NULL),
                CONSTRAINT ck_pengumuman_pertemuan CHECK (pertemuan_id IS NULL OR class_id IS NOT NULL),
                CONSTRAINT ck_pengumuman_semat CHECK (disematkan = 0 OR status <> 'ARSIP'),
                CONSTRAINT fk_pengumuman_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id),
                CONSTRAINT fk_pengumuman_pertemuan FOREIGN KEY (pertemuan_id) REFERENCES pertemuan (id)
            ) " . self::OPSI);

        $this->db->query('
            CREATE TABLE pengumuman_lampiran (
                id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                pengumuman_id BIGINT UNSIGNED NOT NULL,
                nomor         INT UNSIGNED NOT NULL,
                dokumen_id    BIGINT UNSIGNED NOT NULL,
                dibuat_oleh   CHAR(36) NOT NULL,
                dibuat_pada   DATETIME NOT NULL,
                dilepas_oleh  CHAR(36) NULL,
                dilepas_pada  DATETIME NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_lampiran_nomor (pengumuman_id, nomor),
                CONSTRAINT fk_lampiran_pengumuman FOREIGN KEY (pengumuman_id) REFERENCES pengumuman (id),
                CONSTRAINT fk_lampiran_dokumen FOREIGN KEY (dokumen_id) REFERENCES dokumen (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE pengumuman_baca (
                pengumuman_id BIGINT UNSIGNED NOT NULL,
                user_id       CHAR(36) NOT NULL,
                class_id      BIGINT UNSIGNED NOT NULL,
                dibaca_pada   DATETIME NOT NULL,
                PRIMARY KEY (pengumuman_id, user_id),
                KEY ix_baca_user (user_id),
                CONSTRAINT fk_baca_pengumuman FOREIGN KEY (pengumuman_id) REFERENCES pengumuman (id)
            ) ' . self::OPSI);
    }

    public function down(): void
    {
        // Sengaja kosong: tidak ada penghapusan permanen pengumuman, lampiran atau catatan bacanya (CLAUDE.md).
    }
}
