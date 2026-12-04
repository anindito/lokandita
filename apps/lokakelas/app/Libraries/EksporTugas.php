<?php

declare(strict_types=1);

namespace App\Libraries;

use App\Libraries\Berkas\Penyimpanan;
use App\Libraries\Berkas\Unggah;
use Lokandita\Auth\Log;

/**
 * Isi ekspor tugas untuk staf (SPEC-LOKAKELAS.md §12; KONTRAK.md §27): baris CSV nilai dan daftar
 * isi ZIP kiriman. Tidak memutuskan hak: pemanggil memberi tugas yang sudah lolos lingkup dan id
 * mahasiswa yang dibacanya dari roster kelas itu. Nilai ikut diekspor baik sudah dirilis atau belum.
 */
final class EksporTugas
{
    /**
     * @return list<string>
     */
    public static function kepala(bool $denganTugas, bool $denganKelompok = false): array
    {
        // Kolom kelompok hanya ada bila yang diekspor memuat tugas kelompok (KONTRAK.md §29).
        $k = ['kelas', 'nomorInduk', 'nama', 'status', 'waktu', 'versi', 'terlambat', 'tautan', 'nilai', 'skorMaks', 'umpanBalik'];
        if ($denganKelompok) {
            // nilai = nilai yang berlaku bagi mahasiswa itu; nilai kelompok dan alasan penyesuaian di sebelahnya.
            array_splice($k, 10, 0, ['nilaiKelompok', 'alasanPenyesuaian']);
            array_splice($k, 3, 0, ['kelompok']);
        }
        if ($denganTugas) {
            array_unshift($k, 'tugas');
        }

        return array_map(static fn (string $x): string => lang('Kelas.tugas.csv.' . $x), $k);
    }

    /**
     * Satu baris per mahasiswa untuk satu tugas.
     *
     * @param array<string, mixed>                $g
     * @param list<string>                        $userIds   urutan baris
     * @param array<string, array<string, mixed>> $orang     id => nomor_induk, nama (UserDirectory)
     * @param array<string, array<string, mixed>> $ringkasan Tugas::ringkasan
     *
     * @return list<list<string|int|float|null>>
     */
    public static function baris(array $g, string $namaKelas, array $userIds, array $orang, array $ringkasan, bool $denganTugas, bool $denganKelompok = false): array
    {
        $baris = [];
        foreach ($userIds as $u) {
            $r = $ringkasan[$u] ?? ['kiriman' => null, 'nilai' => null];
            $k = $r['kiriman'];
            $n = $r['nilai'];
            $b = [
                $namaKelas,
                (string) ($orang[$u]['nomor_induk'] ?? ''),
                (string) ($orang[$u]['nama'] ?? lang('Kelas.akunHilang')),
                lang('Kelas.tugas.keadaan.' . self::keadaan($k, $n)),
                $k === null ? null : Wib::dariUtc((string) $k['dikirim_pada'], 'Y-m-d H:i'),
                $k === null ? null : (int) $k['versi'],
                $k === null ? null : lang('Kelas.tugas.csv.' . ((int) $k['terlambat'] === 1 ? 'ya' : 'tidak')),
                $k === null ? null : (string) ($k['tautan'] ?? ''),
                $n === null ? null : (float) $n['skor'],
                (int) $g['skor_maks'],
                $n === null ? null : (string) $n['umpan_balik'],
            ];
            if ($denganKelompok) {
                array_splice($b, 10, 0, [
                    ($r['skor_kelompok'] ?? null) === null ? null : (float) $r['skor_kelompok'],
                    $n !== null && (int) ($n['disesuaikan'] ?? 0) === 1 ? (string) $n['alasan_penyesuaian'] : null,
                ]);
                array_splice($b, 3, 0, [(string) ($r['kelompok'] ?? '')]);
            }
            if ($denganTugas) {
                array_unshift($b, (string) $g['judul']);
            }
            $baris[] = $b;
        }

        return $baris;
    }

    /**
     * @param array<string, mixed>|null $kiriman
     * @param array<string, mixed>|null $nilai
     */
    public static function keadaan(?array $kiriman, ?array $nilai): string
    {
        return match (true) {
            $nilai !== null                                   => 'dinilai',
            $kiriman === null                                 => 'belum',
            (int) $kiriman['terlambat'] === 1                 => 'terlambat',
            default                                           => 'dikirim',
        };
    }

    /**
     * Isi ZIP: versi TERAKHIR tiap mahasiswa. Berkas dinamai `NIM_Nama_namaasli`; kiriman yang
     * memuat teks atau tautan mendapat `NIM_Nama_kiriman.txt`. Nama dibuat aman untuk sistem
     * berkas, dan dua nama yang sama dinomori.
     *
     * @param array<string, mixed>                $g
     * @param list<string>                        $userIds
     * @param array<string, array<string, mixed>> $orang
     * @param array<int, string>|null             $kelompok id kelompok => nama, untuk tugas kelompok
     *
     * @return list<array{nama: string, jalur?: string, isi?: string}>
     */
    public static function isiZip(array $g, array $userIds, array $orang, ?array $kelompok = null): array
    {
        $simpanan = new Penyimpanan();
        $isi      = [];
        $terpakai = [];
        $hilang   = [];
        // Tugas kelompok ($kelompok: id => nama): satu kiriman per KELOMPOK, berkasnya `NamaKelompok_namaasli`.
        $pemilik = [];
        foreach ($kelompok ?? [] as $id => $nama) {
            $pemilik[] = [self::aman((string) $nama), Tugas::kirimanMilik((int) $g['id'], null, (int) $id)[0] ?? null];
        }
        if ($kelompok === null) {
            foreach ($userIds as $u) {
                $pemilik[] = [self::aman(($orang[$u]['nomor_induk'] ?? 'tanpa-nomor') . '_' . ($orang[$u]['nama'] ?? 'tanpa-nama')), Tugas::kirimanMilik((int) $g['id'], $u)[0] ?? null];
            }
        }
        foreach ($pemilik as [$awalan, $k]) {
            if ($k === null) {
                continue;
            }
            foreach ($k['berkas'] as $b) {
                $nama  = self::unik($awalan . '_' . Unggah::namaUnduh((string) $b['nama_asli'], (string) $b['tipe']), $terpakai);
                $jalur = $simpanan->jalur((string) $b['kunci']);
                if ($jalur === null) {
                    Log::event('berkas.hilang', ['kunci' => $b['kunci']]);
                    $hilang[] = $nama;

                    continue;
                }
                $isi[] = ['nama' => $nama, 'jalur' => $jalur];
            }
            if (trim((string) $k['teks']) !== '' || (string) $k['tautan'] !== '') {
                $teks = lang('Kelas.tugas.zip.dikirim') . ': ' . Wib::dariUtc((string) $k['dikirim_pada'], 'd-m-Y H:i') . " WIB\r\n"
                    . lang('Kelas.tugas.versi') . ': ' . (int) $k['versi'] . "\r\n"
                    . ((string) $k['tautan'] !== '' ? lang('Kelas.tugas.tautan') . ': ' . $k['tautan'] . "\r\n" : '')
                    . (trim((string) $k['teks']) !== '' ? "\r\n" . str_replace("\n", "\r\n", (string) $k['teks']) . "\r\n" : '');
                $isi[] = ['nama' => self::unik($awalan . '_kiriman.txt', $terpakai), 'isi' => "\xEF\xBB\xBF" . $teks];
            }
        }
        if ($hilang !== []) {
            $isi[] = ['nama' => self::unik('_BERKAS_HILANG.txt', $terpakai), 'isi' => implode("\r\n", $hilang) . "\r\n"];
        }

        return $isi;
    }

    /** Nama yang aman di Windows, macOS dan Linux: tanpa pemisah jalur, karakter kendali, atau titik di tepi. */
    public static function aman(string $nama): string
    {
        $nama = (string) preg_replace('/[\/\\\\:*?"<>|\x00-\x1F\x7F]+/u', '_', mb_scrub($nama, 'UTF-8'));
        $nama = trim((string) preg_replace('/\s+/u', ' ', $nama), " .\t");

        return $nama === '' ? 'tanpa-nama' : mb_substr($nama, 0, 120);
    }

    /**
     * @param array<string, true> $terpakai nama huruf kecil yang sudah dipakai
     */
    private static function unik(string $nama, array &$terpakai): string
    {
        $batang  = pathinfo($nama, PATHINFO_FILENAME);
        $akhiran = pathinfo($nama, PATHINFO_EXTENSION);
        $calon   = $nama;
        for ($i = 2; isset($terpakai[mb_strtolower($calon)]); $i++) {
            $calon = $batang . ' (' . $i . ')' . ($akhiran === '' ? '' : '.' . $akhiran);
        }
        $terpakai[mb_strtolower($calon)] = true;

        return $calon;
    }
}
