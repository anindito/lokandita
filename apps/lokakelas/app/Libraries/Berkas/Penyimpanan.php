<?php

declare(strict_types=1);

namespace App\Libraries\Berkas;

/**
 * Satu-satunya jalan ke berkas LokaKelas di disk (SPEC-LOKAKELAS.md §11, KONTRAK.md §9
 * "File volume"). Pemanggil hanya mengenal KUNCI; letak di disk hanya diketahui kelas ini,
 * supaya tahun ajaran lama kelak bisa dipindah ke penyimpanan lain tanpa mengubah pemanggil.
 *
 * Aturannya:
 *   - kunci = 32 karakter heksadesimal acak, tidak pernah berasal dari nama unggahan;
 *   - letak = <akar>/<dua karakter pertama kunci>/<kunci>, tanpa akhiran;
 *   - berkas ditulis SEKALI: tidak pernah ditimpa, diubah, atau dihapus. Kelas ini tidak punya
 *     fungsi hapus;
 *   - berkas yang sedang ditulis ada di <akar>/.sementara/ dan baru mendapat namanya sesudah
 *     lengkap, jadi backup tidak pernah melihat berkas setengah jadi di bawah sebuah kunci.
 *
 * Kelas ini TIDAK memutuskan siapa boleh membaca berkas mana: itu tugas lapisan kebijakan,
 * sebelum kunci sampai ke sini.
 */
final class Penyimpanan
{
    public const AKAR = '/srv/berkas';

    /**
     * Berkas uji pemulihan (KONTRAK.md §11 "Backup coverage"): satu berkas kecil dengan kunci
     * dan isi yang tetap, bukan data siapa pun. Ada supaya setiap backup dan setiap uji restore
     * memeriksa sekurangnya satu berkas sungguhan. Kunci acak tidak akan pernah sama dengannya.
     */
    public const KUNCI_UJI = '00000000000000000000000000000000';
    public const ISI_UJI   = "Lokandita LokaKelas - berkas uji pemulihan. Bukan data pengguna.\n";

    public function __construct(private readonly string $akar = self::AKAR)
    {
    }

    public static function kunciSah(string $kunci): bool
    {
        return preg_match('/^[0-9a-f]{32}$/', $kunci) === 1;
    }

    /**
     * Menyimpan salinan berkas $sumber di bawah kunci acak yang baru.
     *
     * @return array{kunci: string, byte: int, sha256: string}
     */
    public function simpan(string $sumber): array
    {
        return $this->taruh($sumber, bin2hex(random_bytes(16)));
    }

    /**
     * Memastikan berkas uji pemulihan ada dan utuh. Membuatnya bila belum ada; bila sudah ada,
     * hanya memeriksanya. Gagal (RuntimeException) bila isinya bukan isi yang ditetapkan.
     *
     * @return array{kunci: string, byte: int, sha256: string, baru: bool}
     */
    public function pastikanBerkasUji(): array
    {
        $harap = hash('sha256', self::ISI_UJI);
        $jalur = $this->jalur(self::KUNCI_UJI);
        $baru  = false;
        if ($jalur === null) {
            $sumber = tempnam(sys_get_temp_dir(), 'uji');
            if ($sumber === false || file_put_contents($sumber, self::ISI_UJI) !== strlen(self::ISI_UJI)) {
                throw new \RuntimeException('Berkas uji tidak dapat disiapkan.');
            }
            try {
                $this->taruh($sumber, self::KUNCI_UJI);
            } finally {
                @unlink($sumber);
            }
            $jalur = $this->jalur(self::KUNCI_UJI);
            $baru  = true;
        }
        if ($jalur === null || hash_file('sha256', $jalur) !== $harap) {
            throw new \RuntimeException('Berkas uji pemulihan tidak ada atau isinya berubah.');
        }

        return ['kunci' => self::KUNCI_UJI, 'byte' => strlen(self::ISI_UJI), 'sha256' => $harap, 'baru' => $baru];
    }

    /**
     * Letak berkas untuk dibaca, atau null bila kuncinya tidak sah atau berkasnya tidak ada.
     */
    public function jalur(string $kunci): ?string
    {
        if (! self::kunciSah($kunci)) {
            return null;
        }
        $jalur = $this->letak($kunci);

        return is_file($jalur) ? $jalur : null;
    }

    private function letak(string $kunci): string
    {
        return $this->akar . '/' . substr($kunci, 0, 2) . '/' . $kunci;
    }

    /**
     * Salin ke .sementara/, hitung ukuran dan SHA-256 dari SALINAN itu, lalu beri namanya dengan
     * link(): link() gagal bila nama itu sudah ada, jadi berkas yang ada tidak pernah tertimpa.
     *
     * @return array{kunci: string, byte: int, sha256: string}
     */
    private function taruh(string $sumber, string $kunci): array
    {
        if (! self::kunciSah($kunci)) {
            throw new \InvalidArgumentException('Kunci berkas tidak sah.');
        }
        if (! is_file($sumber) || ! is_readable($sumber)) {
            throw new \RuntimeException('Berkas sumber tidak dapat dibaca.');
        }
        $sementara = $this->akar . '/.sementara';
        $tujuan    = $this->letak($kunci);
        foreach ([$sementara, dirname($tujuan)] as $dir) {
            if (! is_dir($dir) && ! @mkdir($dir, 0750, true) && ! is_dir($dir)) {
                throw new \RuntimeException('Direktori penyimpanan tidak dapat dibuat.');
            }
        }
        $antara = $sementara . '/' . $kunci . '.' . bin2hex(random_bytes(6));
        try {
            if (! @copy($sumber, $antara)) {
                throw new \RuntimeException('Berkas tidak dapat disalin ke penyimpanan.');
            }
            $byte   = filesize($antara);
            $sha256 = hash_file('sha256', $antara);
            if ($byte === false || $sha256 === false || $byte !== filesize($sumber)) {
                throw new \RuntimeException('Salinan di penyimpanan tidak lengkap.');
            }
            chmod($antara, 0440);
            if (! @link($antara, $tujuan)) {
                throw new \RuntimeException('Kunci berkas sudah dipakai, atau berkas tidak dapat diberi nama.');
            }
        } finally {
            @unlink($antara);
        }

        return ['kunci' => $kunci, 'byte' => $byte, 'sha256' => $sha256];
    }
}
