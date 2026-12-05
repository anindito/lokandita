<?php

declare(strict_types=1);

namespace App\Libraries;

use Lokandita\Auth\Ekspor;
use Lokandita\Auth\RosterDb;

/**
 * Isi ekspor data sendiri LokaKelas (KONTRAK.md §14). SETIAP kueri diikat ke id pengguna yang
 * diberikan pemanggil — pemilik sesi — dan tidak ada yang menerima id dari permintaan.
 *
 * Tahap K3: materi yang dibuka pengguna ini (jejak aksesnya sendiri), dan untuk staf materi yang
 * dibuatnya, berkas yang diunggahnya, dan tindakannya di log audit (waktu dan aksi saja).
 * Tahap K4: kiriman tugasnya sendiri (versi, waktu, teks, tautan, nama dan ukuran berkas), nilai
 * dan umpan baliknya — HANYA yang sudah dirilis untuk kelas tempat nilai itu diberikan — dan
 * perpanjangan yang diterimanya; untuk staf tugas yang dibuatnya. Tahap K4b: riwayat keanggotaan
 * kelompoknya sendiri (set, kelompok, masuk, keluar) — tanpa nama anggota lain.
 * Tahap K5: pengumuman yang dibukanya (judul dan waktu pertama dibuka), dan untuk staf pengumuman
 * yang ditulisnya (judul, isi, sasaran, status, waktu).
 * Tahap K6: presensinya sendiri dengan riwayat perubahannya, dan untuk staf lembar presensi yang
 * dibukanya (kelas, pertemuan, tanggal) — tanpa baris mahasiswa.
 * Tidak pernah ada: isi berkas, jejak orang lain, dan `sebelum`/`sesudah` baris audit.
 */
final class DataSaya
{
    /**
     * @return array{0: array<string, mixed>, 1: list<string>}
     */
    public static function susun(string $userId): array
    {
        $db        = db_connect();
        $terpotong = [];
        $batas     = Ekspor::BATAS + 1;

        $dibuka = Ekspor::potong('materi_dibuka', $db->query(
            "SELECT m.judul, m.jenis, m.course_id, a.class_id, a.pertama_dibuka, a.terakhir_dibuka
             FROM akses_materi a JOIN materi m ON m.id = a.materi_id
             WHERE a.user_id = ? ORDER BY a.terakhir_dibuka DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $dibuat = Ekspor::potong('materi_dibuat', $db->query(
            "SELECT judul, jenis, course_id, class_id, status, dibuat_pada FROM materi WHERE dibuat_oleh = ? ORDER BY id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $berkas = Ekspor::potong('berkas_diunggah', $db->query(
            "SELECT nama_asli, tipe, byte, course_id, class_id, diunggah_pada FROM dokumen WHERE diunggah_oleh = ? ORDER BY id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $tindakan = Ekspor::potong('tindakan', $db->query(
            "SELECT dibuat_pada, aksi FROM log_audit WHERE pelaku_id = ? ORDER BY id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);

        $kiriman = Ekspor::potong('kiriman', $db->query(
            "SELECT k.id, g.judul, g.course_id, k.class_id, k.versi, k.dikirim_pada, k.terlambat, k.teks, k.tautan
             FROM kiriman k JOIN tugas g ON g.id = k.tugas_id
             WHERE k.user_id = ? ORDER BY k.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $berkasKiriman = [];
        foreach ($db->query(
            'SELECT kb.kiriman_id, d.nama_asli, d.tipe, d.byte
             FROM kiriman k JOIN kiriman_berkas kb ON kb.kiriman_id = k.id JOIN dokumen d ON d.id = kb.dokumen_id
             WHERE k.user_id = ? ORDER BY kb.kiriman_id, kb.urutan',
            [$userId],
        )->getResultArray() as $b) {
            $berkasKiriman[(int) $b['kiriman_id']][] = ['nama' => $b['nama_asli'], 'tipe' => $b['tipe'], 'byte' => (int) $b['byte']];
        }
        // Nilai: hanya yang sudah dirilis untuk kelas tempat nilai itu diberikan — syaratnya di kueri.
        $nilai = Ekspor::potong('nilai', $db->query(
            "SELECT g.judul, g.course_id, n.class_id, n.skor, g.skor_maks, n.umpan_balik, n.dinilai_pada, n.disesuaikan, n.alasan_penyesuaian
             FROM nilai n JOIN tugas g ON g.id = n.tugas_id
             JOIN tugas_kelas tk ON tk.tugas_id = n.tugas_id AND tk.class_id = n.class_id AND tk.dirilis_pada IS NOT NULL
             WHERE n.user_id = ? ORDER BY n.dinilai_pada DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $perpanjangan = Ekspor::potong('perpanjangan', $db->query(
            "SELECT g.judul, g.course_id, px.class_id, px.tenggat, px.alasan, px.dibuat_pada
             FROM perpanjangan px JOIN tugas g ON g.id = px.tugas_id
             WHERE px.user_id = ? ORDER BY px.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $tugasDibuat = Ekspor::potong('tugas_dibuat', $db->query(
            "SELECT judul, course_id, class_id, status, dibuat_pada FROM tugas WHERE dibuat_oleh = ? ORDER BY id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);

        $dibaca = Ekspor::potong('pengumuman_dibaca', $db->query(
            "SELECT n.judul, n.course_id, b.class_id, b.dibaca_pada
             FROM pengumuman_baca b JOIN pengumuman n ON n.id = b.pengumuman_id
             WHERE b.user_id = ? ORDER BY b.dibaca_pada DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $ditulis = Ekspor::potong('pengumuman_dibuat', $db->query(
            "SELECT n.judul, n.isi, n.course_id, n.class_id, p.nomor AS pertemuan_nomor, n.status, n.dibuat_pada, n.terbit_pada
             FROM pengumuman n LEFT JOIN pertemuan p ON p.id = n.pertemuan_id
             WHERE n.dibuat_oleh = ? ORDER BY n.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);

        // Keanggotaan kelompoknya sendiri (K4b), sebagai riwayat. Tidak memuat nama anggota lain.
        $kelompok = Ekspor::potong('kelompok', $db->query(
            "SELECT s.nama AS set_nama, k.nama, s.course_id, s.class_id, a.masuk_pada, a.keluar_pada
             FROM anggota_kelompok a JOIN kelompok k ON k.id = a.kelompok_id JOIN set_kelompok s ON s.id = a.set_id
             WHERE a.user_id = ? ORDER BY a.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);

        // Presensinya sendiri (K6) dan riwayat perubahannya; untuk staf: lembar yang dibukanya — tanpa baris mahasiswa.
        $presensi = Ekspor::potong('presensi', $db->query(
            "SELECT pr.id, l.course_id, l.class_id, p.nomor, l.tanggal, pr.status, pr.keterangan, pr.diubah_pada
             FROM presensi pr JOIN lembar_presensi l ON l.id = pr.lembar_id JOIN pertemuan p ON p.id = l.pertemuan_id
             WHERE pr.user_id = ? ORDER BY l.tanggal DESC, pr.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);
        $riwayatPresensi = [];
        foreach ($db->query(
            'SELECT r.presensi_id, r.status_lama, r.status_baru, r.keterangan_lama, r.keterangan_baru, r.pada
             FROM presensi_riwayat r JOIN presensi pr ON pr.id = r.presensi_id
             WHERE pr.user_id = ? ORDER BY r.id',
            [$userId],
        )->getResultArray() as $b) {
            $riwayatPresensi[(int) $b['presensi_id']][] = [
                'waktu' => Ekspor::waktu($b['pada']), 'dari' => $b['status_lama'], 'menjadi' => $b['status_baru'],
                'keterangan_dari' => $b['keterangan_lama'], 'keterangan_menjadi' => $b['keterangan_baru'],
            ];
        }
        $lembarDibuka = Ekspor::potong('lembar_presensi_dibuka', $db->query(
            "SELECT l.course_id, l.class_id, p.nomor, l.tanggal, l.dibuka_pada
             FROM lembar_presensi l JOIN pertemuan p ON p.id = l.pertemuan_id
             WHERE l.dibuka_oleh = ? ORDER BY l.id DESC LIMIT {$batas}",
            [$userId],
        )->getResultArray(), $terpotong);

        $matkul = self::nama('roster_courses', 'code', array_merge(array_column($presensi, 'course_id'), array_column($lembarDibuka, 'course_id'), array_column($kelompok, 'course_id'), array_column($dibuka, 'course_id'), array_column($dibuat, 'course_id'), array_column($berkas, 'course_id'), array_column($kiriman, 'course_id'), array_column($nilai, 'course_id'), array_column($perpanjangan, 'course_id'), array_column($tugasDibuat, 'course_id'), array_column($dibaca, 'course_id'), array_column($ditulis, 'course_id')));
        $kelas  = self::nama('roster_classes', 'name', array_merge(array_column($presensi, 'class_id'), array_column($lembarDibuka, 'class_id'), array_column($kelompok, 'class_id'), array_column($dibuka, 'class_id'), array_column($dibuat, 'class_id'), array_column($berkas, 'class_id'), array_column($kiriman, 'class_id'), array_column($nilai, 'class_id'), array_column($perpanjangan, 'class_id'), array_column($tugasDibuat, 'class_id'), array_column($dibaca, 'class_id'), array_column($ditulis, 'class_id')));
        $mk     = static fn (array $b): ?string => $matkul[(int) $b['course_id']] ?? null;
        $kl     = static fn (array $b): ?string => $b['class_id'] === null ? null : ($kelas[(int) $b['class_id']] ?? null);

        return [[
            'materi_dibuka' => array_map(static fn (array $b): array => [
                'judul' => $b['judul'], 'jenis' => $b['jenis'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b),
                'pertama_dibuka' => Ekspor::waktu($b['pertama_dibuka']), 'terakhir_dibuka' => Ekspor::waktu($b['terakhir_dibuka']),
            ], $dibuka),
            'materi_dibuat' => array_map(static fn (array $b): array => [
                'judul' => $b['judul'], 'jenis' => $b['jenis'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b),
                'status' => $b['status'], 'dibuat' => Ekspor::waktu($b['dibuat_pada']),
            ], $dibuat),
            'berkas_diunggah' => array_map(static fn (array $b): array => [
                'nama' => $b['nama_asli'], 'tipe' => $b['tipe'], 'byte' => (int) $b['byte'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b),
                'diunggah' => Ekspor::waktu($b['diunggah_pada']),
            ], $berkas),
            'kiriman' => array_map(static fn (array $b): array => [
                'tugas' => $b['judul'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'versi' => (int) $b['versi'], 'dikirim' => Ekspor::waktu($b['dikirim_pada']),
                'terlambat' => (int) $b['terlambat'] === 1, 'teks' => $b['teks'], 'tautan' => $b['tautan'], 'berkas' => $berkasKiriman[(int) $b['id']] ?? [],
            ], $kiriman),
            'nilai' => array_map(static fn (array $b): array => [
                'tugas' => $b['judul'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'skor' => (float) $b['skor'], 'skor_maks' => (int) $b['skor_maks'],
                'umpan_balik' => $b['umpan_balik'], 'dinilai' => Ekspor::waktu($b['dinilai_pada']),
                'disesuaikan' => (int) $b['disesuaikan'] === 1, 'alasan_penyesuaian' => $b['alasan_penyesuaian'],
            ], $nilai),
            'perpanjangan' => array_map(static fn (array $b): array => [
                'tugas' => $b['judul'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'tenggat' => Ekspor::waktu($b['tenggat']), 'alasan' => $b['alasan'], 'diberikan' => Ekspor::waktu($b['dibuat_pada']),
            ], $perpanjangan),
            'tugas_dibuat' => array_map(static fn (array $b): array => [
                'judul' => $b['judul'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'status' => $b['status'], 'dibuat' => Ekspor::waktu($b['dibuat_pada']),
            ], $tugasDibuat),
            'kelompok' => array_map(static fn (array $b): array => [
                'set' => $b['set_nama'], 'kelompok' => $b['nama'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b),
                'masuk' => Ekspor::waktu($b['masuk_pada']), 'keluar' => $b['keluar_pada'] === null ? null : Ekspor::waktu($b['keluar_pada']),
            ], $kelompok),
            'pengumuman_dibaca' => array_map(static fn (array $b): array => [
                'judul' => $b['judul'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'dibaca' => Ekspor::waktu($b['dibaca_pada']),
            ], $dibaca),
            'pengumuman_dibuat' => array_map(static fn (array $b): array => [
                'judul' => $b['judul'], 'isi' => $b['isi'], 'mata_kuliah' => $mk($b), 'kelas' => $kl($b),
                'sasaran' => Pengumuman::sasaran($b['class_id'] === null ? null : (int) $b['class_id'], $b['pertemuan_nomor'] === null ? null : (int) $b['pertemuan_nomor']),
                'pertemuan' => $b['pertemuan_nomor'] === null ? null : (int) $b['pertemuan_nomor'],
                'status' => $b['status'], 'dibuat' => Ekspor::waktu($b['dibuat_pada']), 'terbit' => $b['terbit_pada'] === null ? null : Ekspor::waktu($b['terbit_pada']),
            ], $ditulis),
            'presensi' => array_map(static fn (array $b): array => [
                'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'pertemuan' => (int) $b['nomor'], 'tanggal' => $b['tanggal'],
                'status' => $b['status'], 'keterangan' => $b['keterangan'],
                'diubah' => $b['diubah_pada'] === null ? null : Ekspor::waktu($b['diubah_pada']),
                'riwayat' => $riwayatPresensi[(int) $b['id']] ?? [],
            ], $presensi),
            'lembar_presensi_dibuka' => array_map(static fn (array $b): array => [
                'mata_kuliah' => $mk($b), 'kelas' => $kl($b), 'pertemuan' => (int) $b['nomor'], 'tanggal' => $b['tanggal'], 'dibuka' => Ekspor::waktu($b['dibuka_pada']),
            ], $lembarDibuka),
            'tindakan' => array_map(static fn (array $b): array => ['waktu' => Ekspor::waktu($b['dibuat_pada']), 'aksi' => $b['aksi']], $tindakan),
        ], $terpotong];
    }

    /**
     * Nama mata kuliah atau kelas untuk id yang SUDAH ada di baris milik pengguna ini.
     *
     * @param list<mixed> $ids
     *
     * @return array<int, string>
     */
    private static function nama(string $view, string $kolom, array $ids): array
    {
        $ids = array_values(array_unique(array_map('intval', array_filter($ids, static fn ($i): bool => $i !== null))));
        if ($ids === []) {
            return [];
        }
        $peta = [];
        foreach (RosterDb::conn()->query("SELECT id, {$kolom} AS nama FROM {$view} WHERE id IN (" . implode(',', $ids) . ')')->fetch_all(MYSQLI_ASSOC) as $b) {
            $peta[(int) $b['id']] = (string) $b['nama'];
        }

        return $peta;
    }
}
