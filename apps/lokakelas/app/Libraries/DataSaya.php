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

        $matkul = self::nama('roster_courses', 'code', array_merge(array_column($dibuka, 'course_id'), array_column($dibuat, 'course_id'), array_column($berkas, 'course_id')));
        $kelas  = self::nama('roster_classes', 'name', array_merge(array_column($dibuka, 'class_id'), array_column($dibuat, 'class_id'), array_column($berkas, 'class_id')));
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
