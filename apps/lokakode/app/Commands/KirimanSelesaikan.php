<?php

declare(strict_types=1);

namespace App\Commands;

use App\Libraries\Penilaian;
use CodeIgniter\CLI\BaseCommand;
use CodeIgniter\CLI\CLI;

/**
 * Menyalin hasil judge ke kiriman yang masih MENUNGGU padahal pekerjaan judge-nya sudah berakhir.
 *
 *   docker exec lokakode php spark kiriman:selesaikan
 *
 * Hasil judge biasanya disalin ketika mahasiswanya membuka LokaKode lagi atau staf membuka
 * halaman analitik (Penilaian::selesaikan). Bila tidak seorang pun melakukannya, kirimannya
 * tetap MENUNGGU walau sudah dinilai judge. Perintah ini memanggil kode yang sama untuk semua
 * kiriman seperti itu: nilai, percobaan dan papan peringkat dihitung persis seperti lewat web.
 * Kiriman yang pekerjaannya belum berakhir tidak disentuh. Aman dijalankan berulang.
 *
 * Keluar 0; yang dicetak hanya jumlah, tidak ada data mahasiswa.
 */
final class KirimanSelesaikan extends BaseCommand
{
    protected $group = 'Lokandita';

    protected $name = 'kiriman:selesaikan';

    protected $description = 'Menyalin hasil judge ke kiriman yang masih MENUNGGU padahal pekerjaannya sudah berakhir.';

    protected $usage = 'kiriman:selesaikan';

    public function run(array $params)
    {
        $jumlah = 0;
        // Penilaian::selesaikan() mengerjakan paling banyak 200 kiriman per panggilan.
        do {
            $kali = Penilaian::selesaikan();
            $jumlah += $kali;
        } while ($kali > 0);
        $sisa = (int) db_connect()->query("SELECT COUNT(*) AS n FROM submissions WHERE status = 'MENUNGGU'")->getRowArray()['n'];
        CLI::write("kiriman:selesaikan: {$jumlah} kiriman diselesaikan; {$sisa} masih MENUNGGU (pekerjaan judge-nya belum berakhir)");

        return EXIT_SUCCESS;
    }
}
