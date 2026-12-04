<?php

declare(strict_types=1);

namespace App\Database\Migrations;

use CodeIgniter\Database\Migration;

/**
 * Tahap K4b — tugas kelompok (SPEC-LOKAKELAS.md §8); KONTRAK.md §29.
 *
 *   set_kelompok      satu SET kelompok milik satu kelas ("Kelompok proyek akhir"); satu set bisa
 *                     dipakai beberapa tugas. Pendaftaran oleh mahasiswa terbuka selama
 *                     daftar_tutup_pada masih di masa depan (jam MySQL); sesudahnya set TERKUNCI.
 *   kelompok          satu kelompok di dalam set; namanya unik di dalam setnya.
 *   anggota_kelompok  keanggotaan sebagai RIWAYAT: keluar atau dipindah menutup satu baris
 *                     (keluar_pada) dan membuka baris baru. Kolom `terbuka` (1 atau NULL) dengan
 *                     kunci unik menjamin seorang mahasiswa paling banyak di SATU kelompok per set.
 *   tugas_anggota     anggota sebuah kelompok UNTUK SATU TUGAS, dibekukan pada kiriman atau nilai
 *                     pertama kelompok itu: kiriman dan nilai tetap milik mereka walaupun
 *                     keanggotaan set berubah sesudahnya.
 *   nilai_kelompok    nilai kelompok; nilai tiap anggota (tabel nilai) diturunkan darinya, kecuali
 *                     yang disesuaikan (nilai.disesuaikan = 1, dengan alasan).
 *
 * Tabel K4 mendapat kolom: tugas_kelas.set_kelompok_id, kiriman.kelompok_id (versi dihitung per
 * kelompok), perpanjangan.kelompok_id (user_id boleh NULL), nilai.kelompok_id, nilai.disesuaikan,
 * nilai.alasan_penyesuaian. Semuanya tambahan; tidak ada baris yang diubah atau dihapus.
 */
final class BuatKelompok extends Migration
{
    private const OPSI = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci';

    public function up(): void
    {
        $this->db->query('
            CREATE TABLE set_kelompok (
                id                BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                course_id         BIGINT UNSIGNED NOT NULL,
                academic_year_id  BIGINT UNSIGNED NOT NULL,
                class_id          BIGINT UNSIGNED NOT NULL,
                nama              VARCHAR(100) NOT NULL,
                ukuran_min        TINYINT UNSIGNED NULL,
                ukuran_maks       TINYINT UNSIGNED NULL,
                kelompok_maks     SMALLINT UNSIGNED NULL,
                daftar_tutup_pada DATETIME NULL,
                dibuat_oleh       CHAR(36) NOT NULL,
                dibuat_pada       DATETIME NOT NULL,
                diubah_oleh       CHAR(36) NOT NULL,
                diubah_pada       DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_set_nama (class_id, nama),
                CONSTRAINT ck_set_ukuran CHECK (ukuran_min IS NULL OR ukuran_maks IS NULL OR ukuran_min <= ukuran_maks),
                CONSTRAINT fk_set_matkul_tahun FOREIGN KEY (course_id, academic_year_id)
                    REFERENCES matkul_tahun (course_id, academic_year_id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE kelompok (
                id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                set_id        BIGINT UNSIGNED NOT NULL,
                nama          VARCHAR(60) NOT NULL,
                ketua_user_id CHAR(36) NULL,
                dibuat_oleh   CHAR(36) NOT NULL,
                dibuat_pada   DATETIME NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_kelompok_nama (set_id, nama),
                CONSTRAINT fk_kelompok_set FOREIGN KEY (set_id) REFERENCES set_kelompok (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE anggota_kelompok (
                id          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                set_id      BIGINT UNSIGNED NOT NULL,
                kelompok_id BIGINT UNSIGNED NOT NULL,
                user_id     CHAR(36) NOT NULL,
                masuk_pada  DATETIME NOT NULL,
                masuk_oleh  CHAR(36) NOT NULL,
                keluar_pada DATETIME NULL,
                keluar_oleh CHAR(36) NULL,
                terbuka     TINYINT GENERATED ALWAYS AS (IF(keluar_pada IS NULL, 1, NULL)) STORED,
                PRIMARY KEY (id),
                UNIQUE KEY uq_anggota_satu (set_id, user_id, terbuka),
                KEY ix_anggota_kelompok (kelompok_id),
                KEY ix_anggota_user (user_id),
                CONSTRAINT fk_anggota_set FOREIGN KEY (set_id) REFERENCES set_kelompok (id),
                CONSTRAINT fk_anggota_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE tugas_anggota (
                tugas_id       BIGINT UNSIGNED NOT NULL,
                user_id        CHAR(36) NOT NULL,
                kelompok_id    BIGINT UNSIGNED NOT NULL,
                class_id       BIGINT UNSIGNED NOT NULL,
                dibekukan_pada DATETIME NOT NULL,
                PRIMARY KEY (tugas_id, user_id),
                KEY ix_ta_kelompok (tugas_id, kelompok_id),
                KEY ix_ta_user (user_id),
                CONSTRAINT fk_ta_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id),
                CONSTRAINT fk_ta_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id)
            ) ' . self::OPSI);

        $this->db->query('
            CREATE TABLE nilai_kelompok (
                tugas_id      BIGINT UNSIGNED NOT NULL,
                kelompok_id   BIGINT UNSIGNED NOT NULL,
                class_id      BIGINT UNSIGNED NOT NULL,
                skor          DECIMAL(6,2) NOT NULL,
                umpan_balik   TEXT NOT NULL,
                dokumen_id    BIGINT UNSIGNED NULL,
                versi_dinilai INT UNSIGNED NULL,
                dinilai_oleh  CHAR(36) NOT NULL,
                dinilai_pada  DATETIME NOT NULL,
                PRIMARY KEY (tugas_id, kelompok_id),
                CONSTRAINT ck_nk_skor CHECK (skor >= 0),
                CONSTRAINT fk_nk_tugas FOREIGN KEY (tugas_id) REFERENCES tugas (id),
                CONSTRAINT fk_nk_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id),
                CONSTRAINT fk_nk_dokumen FOREIGN KEY (dokumen_id) REFERENCES dokumen (id)
            ) ' . self::OPSI);

        $this->db->query('ALTER TABLE tugas_kelas ADD COLUMN set_kelompok_id BIGINT UNSIGNED NULL AFTER batas_akhir,
            ADD CONSTRAINT fk_tk_set FOREIGN KEY (set_kelompok_id) REFERENCES set_kelompok (id)');
        $this->db->query('ALTER TABLE kiriman ADD COLUMN kelompok_id BIGINT UNSIGNED NULL AFTER user_id,
            ADD UNIQUE KEY uq_kiriman_kelompok (tugas_id, kelompok_id, versi),
            ADD CONSTRAINT fk_kiriman_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id)');
        $this->db->query('ALTER TABLE perpanjangan MODIFY user_id CHAR(36) NULL,
            ADD COLUMN kelompok_id BIGINT UNSIGNED NULL AFTER user_id,
            ADD KEY ix_perpanjangan_kelompok (tugas_id, kelompok_id, id),
            ADD CONSTRAINT ck_perpanjangan_milik CHECK ((user_id IS NULL) <> (kelompok_id IS NULL)),
            ADD CONSTRAINT fk_perpanjangan_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id)');
        $this->db->query('ALTER TABLE nilai ADD COLUMN kelompok_id BIGINT UNSIGNED NULL,
            ADD COLUMN disesuaikan TINYINT(1) NOT NULL DEFAULT 0,
            ADD COLUMN alasan_penyesuaian VARCHAR(500) NULL,
            ADD CONSTRAINT ck_nilai_sesuai CHECK (disesuaikan = 0 OR (kelompok_id IS NOT NULL AND alasan_penyesuaian IS NOT NULL)),
            ADD CONSTRAINT fk_nilai_kelompok FOREIGN KEY (kelompok_id) REFERENCES kelompok (id)');
    }

    public function down(): void
    {
        // Sengaja kosong: tidak ada penghapusan permanen kelompok, keanggotaan, kiriman atau nilai (CLAUDE.md).
    }
}
