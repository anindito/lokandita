<?php

declare(strict_types=1);

namespace Tests\Kelompok;

use Lokandita\Auth\Testing\Http;
use Lokandita\Auth\Testing\RosterFixtures;
use Tests\Support\KelasCase;

/**
 * Tahap K4b — tugas kelompok (SPEC-LOKAKELAS.md §8; KONTRAK.md §29), lewat HTTP sungguhan ke
 * lokakelas-tes dengan MySQL, Redis dan berkas sungguhan. Gerbangnya ada di sini: tiga mahasiswa
 * membentuk kelompok dan yang keempat ditolak pada batas 3; tidak bisa keluar sesudah terkunci;
 * satu anggota mengirim dan yang lain melihatnya; orang di luar kelompok tidak bisa membukanya;
 * penyesuaian nilai tercatat beserta alasannya.
 */
final class KelompokTest extends KelasCase
{
    /**
     * dunia() dengan X disiapkan, dan enam mahasiswa di XA (mhsA dan m2..m6).
     *
     * @return array<string, mixed>
     */
    private function duniaKelompok(int $tambahan = 5): array
    {
        $d = $this->dunia();
        $this->isiLangsung($d['matkulX'], $d['tahun'], 'Topik');
        $d['m'] = [$d['mhsA']];
        foreach (array_slice(['Bima', 'Cici', 'Dodi', 'Eka', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko'], 0, $tambahan) as $nama) {
            $u = $this->user('mahasiswa', "Mahasiswa {$nama}");
            RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $u['id']);
            $d['m'][] = $u;
        }
        $d['mt'] = "/mata-kuliah/{$d['matkulX']}/{$d['tahun']}";
        $d['a']  = "/kelas/{$d['kelasXA']}";
        $d['b']  = "/kelas/{$d['kelasXB']}";

        return $d;
    }

    private function jumlah(string $tabel, string $syarat = '1 = 1'): int
    {
        return (int) $this->db->query("SELECT COUNT(*) AS n FROM {$tabel} WHERE {$syarat}")->fetch_assoc()['n'];
    }

    /** @return array<string, int> nama kelompok => id */
    private function grup(int $set): array
    {
        return array_map('intval', array_column($this->db->query("SELECT id, nama FROM kelompok WHERE set_id = {$set} ORDER BY id")->fetch_all(MYSQLI_ASSOC), 'id', 'nama'));
    }

    /** @return list<string> id anggota terbuka sebuah kelompok */
    private function anggota(int $grup): array
    {
        return array_column($this->db->query("SELECT user_id FROM anggota_kelompok WHERE kelompok_id = {$grup} AND keluar_pada IS NULL ORDER BY id")->fetch_all(MYSQLI_ASSOC), 'user_id');
    }

    private function bukaPendaftaran(Http $staf, string $alamatSet, array $batas = []): void
    {
        [$t, $j] = self::wib('+2 days');
        $r       = $this->kirim($staf, "{$alamatSet}/pendaftaran", ['tindakan' => 'buka', 'tanggal' => $t, 'jam' => $j] + $batas);
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
    }

    /**
     * Gerbang K4b: tiga membentuk kelompok; yang keempat ditolak pada batas 3; sesudah terkunci
     * tidak ada yang bisa keluar. Dan siapa melihat nama siapa.
     */
    public function testTigaMembentukKelompokYangKeempatDitolakDanTerkunciTidakBisaKeluar(): void
    {
        $d    = $this->duniaKelompok();
        $ajar = $this->sebagai($d['pengajarA']);
        $set  = $this->buatSet($ajar, $d['kelasXA'], 'Proyek akhir');
        $s    = "{$d['a']}/kelompok/{$set}";
        [$ani, $bima, $cici, $dodi] = array_map(fn (array $u): Http => $this->sebagai($u), array_slice($d['m'], 0, 4));

        // Pendaftaran belum dibuka: mahasiswa melihat set terkunci dan tidak bisa membuat kelompok.
        $this->assertStringContainsString('data-keadaan-set="terkunci"', $ani->get($s)->body);
        $sidik = $this->sidik();
        $this->assertSame(403, $this->kirim($ani, "{$s}/buat", ['nama' => 'Tim Elang'])->status);
        $this->assertSame($sidik, $this->sidik());

        $this->bukaPendaftaran($ajar, $s, ['min' => '2', 'maks' => '3']);
        $this->assertCount(1, $this->audit('kelompok.pendaftaran_dibuka'));

        // Ani membuat kelompok dan langsung menjadi anggotanya; Bima dan Cici bergabung.
        $this->assertSame(303, $this->kirim($ani, "{$s}/buat", ['nama' => 'Tim Elang'])->status);
        $elang = $this->grup($set)['Tim Elang'];
        $this->assertSame(303, $this->kirim($bima, "{$s}/gabung", ['grup' => (string) $elang])->status);
        $this->assertSame(303, $this->kirim($cici, "{$s}/gabung", ['grup' => (string) $elang])->status);
        $this->assertSame([(string) $d['m'][0]['id'], (string) $d['m'][1]['id'], (string) $d['m'][2]['id']], $this->anggota($elang));

        // Yang keempat ditolak: kelompoknya penuh, dan tidak ada yang berubah.
        $sidik = $this->sidik();
        $r     = $this->kirim($dodi, "{$s}/gabung", ['grup' => (string) $elang]);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('sudah penuh', $r->body);
        $this->assertSame($sidik, $this->sidik());
        $this->assertCount(3, $this->anggota($elang));

        // Nama yang sama ditolak; sudah berkelompok tidak bisa membuat atau bergabung lagi.
        $this->assertSame(422, $this->kirim($dodi, "{$s}/buat", ['nama' => 'Tim Elang'])->status);
        $this->assertSame(422, $this->kirim($ani, "{$s}/buat", ['nama' => 'Tim Lain'])->status);
        $this->assertSame(303, $this->kirim($dodi, "{$s}/buat", ['nama' => 'Tim Rajawali'])->status);
        $this->assertSame(2, $this->jumlah('kelompok'));

        // Anggota melihat nama anggota kelompoknya; orang di luar hanya nama kelompok dan jumlahnya.
        $r = $ani->get($s);
        $this->assertStringContainsString('Mahasiswa Bima', $r->body);
        $this->assertStringContainsString('Mahasiswa Cici', $r->body);
        $this->assertStringContainsString('Tim Rajawali', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Dodi', $r->body);
        $r = $dodi->get($s);
        $this->assertStringContainsString('Tim Elang', $r->body);
        $this->assertStringContainsString('data-penuh', $r->body);
        foreach (['Mahasiswa Ani', 'Mahasiswa Bima', 'Mahasiswa Cici'] as $nama) {
            $this->assertStringNotContainsString($nama, $r->body);
        }

        // Anggota memilih ketua; orang di luar kelompok tidak bisa dijadikan ketua.
        $this->assertSame(303, $this->kirim($bima, "{$s}/ketua", ['user' => (string) $d['m'][2]['id']])->status);
        $this->assertSame((string) $d['m'][2]['id'], $this->db->query("SELECT ketua_user_id FROM kelompok WHERE id = {$elang}")->fetch_assoc()['ketua_user_id']);
        $this->assertSame(404, $this->kirim($bima, "{$s}/ketua", ['user' => (string) $d['m'][3]['id']])->status);

        // Cici (ketua) keluar selama masih terbuka: barisnya ditutup, bukan dihapus; kelompok tanpa ketua.
        $this->assertSame(303, $this->kirim($cici, "{$s}/keluar")->status);
        $this->assertCount(2, $this->anggota($elang));
        $this->assertSame(1, $this->jumlah('anggota_kelompok', "kelompok_id = {$elang} AND keluar_pada IS NOT NULL"));
        $this->assertNull($this->db->query("SELECT ketua_user_id FROM kelompok WHERE id = {$elang}")->fetch_assoc()['ketua_user_id']);
        $this->assertSame(303, $this->kirim($cici, "{$s}/gabung", ['grup' => (string) $elang])->status);

        // Staf menutup pendaftaran: set terkunci. Tidak ada yang bisa keluar, bergabung atau membuat.
        $this->assertSame(303, $this->kirim($ajar, "{$s}/pendaftaran", ['tindakan' => 'tutup'])->status);
        $this->assertCount(1, $this->audit('kelompok.pendaftaran_ditutup'));
        $sidik = $this->sidik();
        foreach ([[$ani, 'keluar', []], [$this->sebagai($d['m'][4]), 'gabung', ['grup' => (string) $elang]], [$this->sebagai($d['m'][4]), 'buat', ['nama' => 'Tim Baru']], [$ani, 'ketua', ['user' => '']]] as [$http, $aksi, $isian]) {
            $r = $this->kirim($http, "{$s}/{$aksi}", $isian);
            $this->assertSame(403, $r->status, $aksi);
            $this->assertStringContainsString('Pendaftaran sudah ditutup', $r->body);
        }
        $this->assertSame($sidik, $this->sidik());

        // Sesudah terkunci: anggota tetap melihat kelompoknya; yang di luar tidak lagi melihat kelompok lain.
        $this->assertStringContainsString('Mahasiswa Bima', $ani->get($s)->body);
        $r = $this->sebagai($d['m'][4])->get($s);
        $this->assertStringNotContainsString('Tim Elang', $r->body);
        $this->assertStringContainsString('data-belum-berkelompok', $r->body);

        // Staf tetap bisa menempatkan mahasiswa yang belum berkelompok, juga melewati batas 3; tercatat di audit.
        $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => (string) $d['m'][4]['id'], 'grup' => (string) $elang])->status);
        $this->assertCount(4, $this->anggota($elang));
        $audit = $this->audit('kelompok.anggota_dipindah');
        $this->assertCount(1, $audit);
        $this->assertSame((string) $d['m'][4]['id'], $audit[0]['sesudah']['mahasiswa']);
        // Mahasiswa kelas lain tidak bisa ditempatkan: sama seperti tidak ada.
        $this->assertSame(404, $this->kirim($ajar, "{$s}/anggota", ['user' => (string) $d['mhsB']['id'], 'grup' => (string) $elang])->status);
    }

    /**
     * Dua mahasiswa berebut tempat terakhir pada saat yang sama: tepat satu yang masuk.
     */
    public function testDuaMahasiswaBerebutTempatTerakhirHanyaSatuYangMasuk(): void
    {
        $d    = $this->duniaKelompok();
        $ajar = $this->sebagai($d['pengajarA']);
        $set  = $this->buatSet($ajar, $d['kelasXA']);
        $s    = "{$d['a']}/kelompok/{$set}";
        $this->bukaPendaftaran($ajar, $s, ['maks' => '2']);
        $this->assertSame(303, $this->kirim($this->sebagai($d['m'][0]), "{$s}/buat", ['nama' => 'Tim Sempit'])->status);
        $grup = $this->grup($set)['Tim Sempit'];

        for ($putaran = 0; $putaran < 3; $putaran++) {
            $multi = curl_multi_init();
            $h     = [];
            foreach ([$d['m'][1], $d['m'][2]] as $u) {
                $http = $this->sebagai($u);
                $csrf = $this->csrf($http); // dulu: cookie CSRF baru ada sesudah halaman pertama dibuka
                $kuki = [];
                foreach ($http->cookies as $n => $v) {
                    $kuki[] = "{$n}={$v}";
                }
                $c = curl_init(rtrim((string) getenv('APP_TES_URL'), '/') . "{$s}/gabung");
                curl_setopt_array($c, [
                    CURLOPT_POST => true, CURLOPT_POSTFIELDS => http_build_query(['grup' => $grup, 'csrf' => $csrf]), CURLOPT_RETURNTRANSFER => true, CURLOPT_HEADER => true, CURLOPT_TIMEOUT => 20,
                    CURLOPT_HTTPHEADER => ['X-Forwarded-Proto: https', 'X-Forwarded-For: ' . $http->ip, 'Cookie: ' . implode('; ', $kuki)],
                ]);
                curl_multi_add_handle($multi, $c);
                $h[] = $c;
            }
            do {
                curl_multi_exec($multi, $jalan);
                curl_multi_select($multi, 0.2);
            } while ($jalan > 0);
            $kode = array_map(static fn ($c): int => (int) curl_getinfo($c, CURLINFO_RESPONSE_CODE), $h);
            sort($kode);
            $this->assertSame([303, 422], $kode, "putaran {$putaran}");
            $isi = $this->anggota($grup);
            $this->assertCount(2, $isi, "putaran {$putaran}: kelompok berbatas 2 berisi " . count($isi));
            // Yang menang dikeluarkan staf, supaya putaran berikutnya berebut lagi.
            $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => $isi[1], 'grup' => ''])->status);
        }
    }

    /**
     * Bagi acak: 10 mahasiswa dengan ukuran 3 menjadi 4, 3, 3; hanya yang belum berkelompok yang dibagi.
     */
    public function testBagiAcakMenyebarSisaDanTidakMenyentuhYangSudahBerkelompok(): void
    {
        $d    = $this->duniaKelompok(9);
        $ajar = $this->sebagai($d['pengajarA']);
        $set  = $this->buatSet($ajar, $d['kelasXA']);
        $s    = "{$d['a']}/kelompok/{$set}";

        $this->assertSame(303, $this->kirim($ajar, "{$s}/acak", ['cara' => 'baru', 'ukuran' => '3'])->status);
        $grup   = $this->grup($set);
        $this->assertSame(['Kelompok 1', 'Kelompok 2', 'Kelompok 3'], array_keys($grup));
        $ukuran = array_map(fn (int $g): int => count($this->anggota($g)), array_values($grup));
        rsort($ukuran);
        $this->assertSame([4, 3, 3], $ukuran);
        $this->assertSame(10, $this->jumlah('anggota_kelompok', 'keluar_pada IS NULL'));
        // Mahasiswa yang mundur tidak ikut dibagi.
        $this->assertSame(0, $this->jumlah('anggota_kelompok', "user_id = '{$d['mhsMundur']['id']}'"));
        $this->assertCount(1, $this->audit('kelompok.diacak'));

        // Semua sudah berkelompok: tidak ada yang dibagi, tidak ada yang tertulis.
        $sidik = $this->sidik();
        $this->assertSame(422, $this->kirim($ajar, "{$s}/acak", ['cara' => 'baru', 'ukuran' => '3'])->status);
        $this->assertSame($sidik, $this->sidik());

        // Mahasiswa baru masuk kelas: "sebar ke kelompok yang ada" menaruhnya di kelompok terkecil, yang lain tetap.
        $sebelum = $this->db->query('SELECT user_id, kelompok_id FROM anggota_kelompok WHERE keluar_pada IS NULL ORDER BY id')->fetch_all(MYSQLI_ASSOC);
        $baru    = $this->user('mahasiswa', 'Mahasiswa Susulan');
        RosterFixtures::daftar($this->roster, $d['kelasXA'], (string) $baru['id']);
        $this->assertStringContainsString('data-belum-mahasiswa="' . $baru['id'] . '"', $ajar->get($s)->body);
        $this->assertSame(303, $this->kirim($ajar, "{$s}/acak", ['cara' => 'ada'])->status);
        $this->assertSame($sebelum, array_slice($this->db->query('SELECT user_id, kelompok_id FROM anggota_kelompok WHERE keluar_pada IS NULL ORDER BY id')->fetch_all(MYSQLI_ASSOC), 0, 10));
        $ukuran = array_map(fn (int $g): int => count($this->anggota($g)), array_values($grup));
        rsort($ukuran);
        $this->assertSame([4, 4, 3], $ukuran);

        // Staf menambah kelompok kosong dan mengubah namanya; nama yang sudah dipakai ditolak.
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup", ['jumlah' => '2'])->status);
        $grup = $this->grup($set);
        $this->assertSame(['Kelompok 1', 'Kelompok 2', 'Kelompok 3', 'Kelompok 4', 'Kelompok 5'], array_keys($grup));
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup/{$grup['Kelompok 5']}", ['nama' => 'Tim Cadangan'])->status);
        $this->assertSame(422, $this->kirim($ajar, "{$s}/grup/{$grup['Kelompok 4']}", ['nama' => 'Tim Cadangan'])->status);
        $this->assertArrayHasKey('Tim Cadangan', $this->grup($set));
    }

    /**
     * Gerbang K4b: satu anggota mengirim dan yang lain melihatnya; orang di luar kelompok tidak
     * bisa membukanya; nilai kelompok sampai ke tiap anggota; penyesuaian tercatat dengan alasannya;
     * anggota yang dipindah sesudah kiriman tidak membawa atau mendapat kiriman itu.
     */
    public function testSatuAnggotaMengirimSemuaMelihatNilaiKelompokDanPenyesuaian(): void
    {
        $d    = $this->duniaKelompok();
        $ajar = $this->sebagai($d['pengajarA']);
        $ampu = $this->sebagai($d['pengampuX']);
        [$ani, $bima, $cici, $dodi, $eka] = array_map(fn (array $u): Http => $this->sebagai($u), array_slice($d['m'], 0, 5));
        $idm = array_map(static fn (array $u): string => (string) $u['id'], $d['m']);

        // Set dengan dua kelompok: Satu = Ani, Bima, Cici; Dua = Dodi. Eka dan Fajar belum berkelompok.
        $set = $this->buatSet($ajar, $d['kelasXA']);
        $s   = "{$d['a']}/kelompok/{$set}";
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup", ['jumlah' => '2'])->status);
        [$satu, $dua] = array_values($this->grup($set));
        foreach ([[0, $satu], [1, $satu], [2, $satu], [3, $dua]] as [$i, $g]) {
            $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => $idm[$i], 'grup' => (string) $g])->status);
        }

        // Tugas kelompok tingkat mata kuliah, terbit. Kelas A diberi waktu TANPA set: ditolak.
        $id = $this->buatTugas($ampu, $d['mt'], ['judul' => 'Proyek akhir', 'mode' => 'KELOMPOK'], true);
        $t  = "{$d['a']}/tugas/{$id}";
        [$tb, $jb] = self::wib('-1 day');
        [$tt, $jt] = self::wib('+1 day');
        $waktu     = ['buka_tanggal' => $tb, 'buka_jam' => $jb, 'tenggat_tanggal' => $tt, 'tenggat_jam' => $jt];
        $r         = $this->kirim($ajar, "{$t}/waktu", $waktu);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('Pilih set kelompok', $r->body);
        $this->assertSame(404, $ani->get($t)->status);
        // Set kelas lain tidak bisa dipakai.
        $setB = $this->buatSet($this->sebagai($d['pengajarB']), $d['kelasXB']);
        $this->assertSame(422, $this->kirim($ajar, "{$t}/waktu", $waktu + ['set' => (string) $setB])->status);
        $this->assertSame(0, $this->jumlah('tugas_kelas'));
        // Dengan setnya: terbuka bagi kelas A. Kelas B (tanpa waktu) tetap tidak melihatnya.
        $this->assertSame(303, $this->kirim($ajar, "{$t}/waktu", $waktu + ['set' => (string) $set])->status);
        $this->assertSame(200, $ani->get($t)->status);
        $this->assertSame(404, $this->sebagai($d['mhsB'])->get("{$d['b']}/tugas/{$id}")->status);

        // Eka belum berkelompok: melihat tugasnya, tetapi tidak bisa mengirim.
        $r = $eka->get($t);
        $this->assertStringContainsString('data-keadaan="tanpa-kelompok"', $r->body);
        $this->assertStringNotContainsString('data-form-kirim', $r->body);
        $sidik = $this->sidik();
        $this->assertSame(422, $this->kirim($eka, "{$t}/kiriman", ['teks' => 'Sendirian'])->status);
        $this->assertSame($sidik, $this->sidik());

        // Lencana "belum dikumpulkan" di beranda: anggota kelompok ya, yang tanpa kelompok tidak.
        $this->assertStringContainsString('data-lencana-kelas-tugas', $ani->get('/beranda')->body);
        $this->assertStringNotContainsString('data-lencana-kelas-tugas', $eka->get('/beranda')->body);

        // Bima mengirim untuk kelompoknya: satu berkas dan teks.
        $r = $this->unggahBanyak($bima, "{$t}/kiriman", ['teks' => 'Laporan Kelompok Satu'], [['laporan.pdf', self::pdf('ISI-KELOMPOK-SATU')]]);
        $this->assertSame(303, $r->status, substr(strip_tags($r->body), 0, 300));
        $k = $this->db->query("SELECT * FROM kiriman WHERE tugas_id = {$id}")->fetch_all(MYSQLI_ASSOC);
        $this->assertCount(1, $k);
        $this->assertSame([(string) $satu, $idm[1], '1'], [(string) $k[0]['kelompok_id'], (string) $k[0]['user_id'], (string) $k[0]['versi']]);
        // Anggotanya dibekukan untuk tugas ini.
        $this->assertSame(3, $this->jumlah('tugas_anggota', "tugas_id = {$id} AND kelompok_id = {$satu}"));

        // Ani dan Cici melihat kiriman itu, pengirimnya, dan bisa membuka berkasnya.
        foreach ([$ani, $cici] as $http) {
            $r = $http->get($t);
            $this->assertStringContainsString('Laporan Kelompok Satu', $r->body);
            $this->assertMatchesRegularExpression('/data-pengirim>Mahasiswa Bima</', $r->body);
            $this->assertStringContainsString('ISI-KELOMPOK-SATU', $http->get("{$t}/kiriman/1/berkas/1")->body);
        }
        // Lencana beranda Ani hilang: kelompoknya sudah mengirim.
        $this->assertStringNotContainsString('data-lencana-kelas-tugas', $ani->get('/beranda')->body);
        $this->assertStringContainsString('data-keadaan="dikirim"', $ani->get($d['a'])->body);

        // Orang di luar kelompok — kelompok lain, tanpa kelompok, kelas lain — tidak bisa membukanya.
        foreach ([$dodi, $eka, $this->sebagai($d['mhsB'])] as $http) {
            $this->assertSame(404, $http->get("{$t}/kiriman/1/berkas/1")->status);
        }
        $r = $dodi->get($t);
        $this->assertStringNotContainsString('Laporan Kelompok Satu', $r->body);
        $this->assertStringNotContainsString('Mahasiswa Bima', $r->body);
        $this->assertStringContainsString('data-belum-mengirim', $r->body);

        // Cici mengirim ulang: versi 2 milik kelompok yang sama.
        $this->assertSame(303, $this->kirim($cici, "{$t}/kiriman", ['teks' => 'Perbaikan oleh Cici'])->status);
        $this->assertSame(['1', '2'], array_column($this->db->query("SELECT versi FROM kiriman WHERE tugas_id = {$id} AND kelompok_id = {$satu} ORDER BY versi")->fetch_all(MYSQLI_ASSOC), 'versi'));

        // Sudah ada kiriman: cara pengerjaan dan set kelas ini terkunci.
        $r = $this->kirim($ampu, "{$d['mt']}/tugas/{$id}", ['judul' => 'Proyek akhir', 'mode' => 'INDIVIDU'] + self::TUGAS);
        $this->assertSame(422, $r->status);
        $set2 = $this->buatSet($ajar, $d['kelasXA'], 'Set lain');
        $r    = $this->kirim($ajar, "{$t}/waktu", $waktu + ['set' => (string) $set2]);
        $this->assertSame(422, $r->status);
        $this->assertStringContainsString('set kelompoknya tidak bisa diganti', $r->body);

        // Dipindah SESUDAH kiriman: Cici ke Kelompok Dua. Kiriman tetap milik Kelompok Satu DAN Cici
        // (anggota saat kiriman); Cici tidak menjadi anggota Dua untuk tugas ini. Eka masuk ke Satu
        // sesudah kiriman: tidak ikut memiliki kirimannya.
        $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => $idm[2], 'grup' => (string) $dua])->status);
        $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => $idm[4], 'grup' => (string) $satu])->status);
        $this->assertStringContainsString('Perbaikan oleh Cici', $cici->get($t)->body);
        $this->assertStringContainsString('data-keadaan="tanpa-kelompok"', $eka->get($t)->body);
        $this->assertSame(404, $eka->get("{$t}/kiriman/1/berkas/1")->status);

        // Staf: daftar per kelompok, halaman kelompok dengan semua versi dan berkasnya.
        $r = $ajar->get($t);
        $this->assertStringContainsString('data-kiriman-kelompok', $r->body);
        $this->assertMatchesRegularExpression('/data-kelompok="' . $satu . '" data-keadaan="dikirim"/', $r->body);
        $this->assertMatchesRegularExpression('/data-kelompok="' . $dua . '" data-keadaan="belum"/', $r->body);
        $this->assertStringContainsString('data-tanpa-kelompok-tugas', $r->body);
        $r = $ajar->get("{$t}/kelompok/{$satu}");
        $this->assertSame(200, $r->status);
        $this->assertStringContainsString('Perbaikan oleh Cici', $r->body);
        $this->assertStringContainsString('data-beku="1"', $r->body);
        $this->assertStringContainsString('Mahasiswa Cici', $r->body);
        $this->assertStringNotContainsString('data-anggota="' . $idm[4] . '"', $r->body);
        $this->assertStringContainsString('ISI-KELOMPOK-SATU', $ajar->get("{$t}/kelompok/{$satu}/kiriman/1/berkas/1")->body);
        // Alamat per mahasiswa tidak ada untuk tugas kelompok.
        $this->assertSame(404, $ajar->get("{$t}/mahasiswa/{$idm[0]}")->status);

        // Nilai kelompok 80: sampai ke Ani, Bima, Cici — bukan Eka. Belum dirilis: mahasiswa belum melihat.
        $this->assertSame(303, $this->kirim($ajar, "{$t}/kelompok/{$satu}/nilai", ['skor' => '80', 'umpan_balik' => 'Bagus, lengkapi bab 3.'])->status);
        $nilai = array_column($this->db->query("SELECT user_id, skor FROM nilai WHERE tugas_id = {$id}")->fetch_all(MYSQLI_ASSOC), 'skor', 'user_id');
        ksort($nilai);
        $harap = [$idm[0] => '80.00', $idm[1] => '80.00', $idm[2] => '80.00'];
        ksort($harap);
        $this->assertSame($harap, $nilai);
        $this->assertCount(1, $this->audit('nilai.kelompok_diberikan'));
        $this->assertStringNotContainsString('data-nilai-saya', $ani->get($t)->body);

        // Penyesuaian: tanpa alasan ditolak; dengan alasan tercatat di audit, hanya nilai Bima yang berubah.
        $sidik = $this->sidik();
        $this->assertSame(422, $this->kirim($ajar, "{$t}/kelompok/{$satu}/penyesuaian", ['user' => $idm[1], 'skor' => '60', 'alasan' => ''])->status);
        $this->assertSame(404, $this->kirim($ajar, "{$t}/kelompok/{$satu}/penyesuaian", ['user' => $idm[3], 'skor' => '60', 'alasan' => 'Bukan anggota'])->status);
        $this->assertSame($sidik, $this->sidik());
        $this->assertSame(303, $this->kirim($ajar, "{$t}/kelompok/{$satu}/penyesuaian", ['user' => $idm[1], 'skor' => '60', 'alasan' => 'Tidak ikut presentasi'])->status);
        $audit = $this->audit('nilai.disesuaikan');
        $this->assertCount(1, $audit);
        $this->assertSame(['80.00', false], [$audit[0]['sebelum']['skor'], $audit[0]['sebelum']['disesuaikan']]);
        $this->assertSame([$idm[1], '60.00', '80.00', 'Tidak ikut presentasi'], [$audit[0]['sesudah']['mahasiswa'], $audit[0]['sesudah']['skor'], $audit[0]['sesudah']['skor_kelompok'], $audit[0]['sesudah']['alasan']]);
        $this->assertSame((string) $d['pengajarA']['id'], (string) $audit[0]['pelaku_id']);

        // Nilai kelompok diubah menjadi 90: Ani dan Cici ikut, nilai Bima yang disesuaikan tetap 60.
        $this->assertSame(303, $this->kirim($ajar, "{$t}/kelompok/{$satu}/nilai", ['skor' => '90', 'umpan_balik' => 'Bagus, lengkapi bab 3.'])->status);
        $nilai = array_column($this->db->query("SELECT user_id, skor FROM nilai WHERE tugas_id = {$id}")->fetch_all(MYSQLI_ASSOC), 'skor', 'user_id');
        $this->assertSame(['90.00', '60.00', '90.00'], [$nilai[$idm[0]], $nilai[$idm[1]], $nilai[$idm[2]]]);

        // Dirilis: tiap anggota melihat nilainya sendiri; Bima melihat alasan penyesuaiannya.
        $this->assertSame(303, $this->kirim($ajar, "{$t}/rilis", ['tindakan' => 'rilis'])->status);
        $this->assertMatchesRegularExpression('#data-skor>90 / 100<#', $ani->get($t)->body);
        $r = $bima->get($t);
        $this->assertMatchesRegularExpression('#data-skor>60 / 100<#', $r->body);
        $this->assertStringContainsString('Tidak ikut presentasi', $r->body);
        $this->assertMatchesRegularExpression('#data-skor>90 / 100<#', $cici->get($t)->body);
        $this->assertStringNotContainsString('data-nilai-saya', $eka->get($t)->body);
        $this->assertStringNotContainsString('data-nilai-saya', $dodi->get($t)->body);

        // Penyesuaian dibatalkan: nilai Bima kembali mengikuti kelompok.
        $this->assertSame(303, $this->kirim($ajar, "{$t}/kelompok/{$satu}/penyesuaian", ['user' => $idm[1], 'skor' => '', 'alasan' => ''])->status);
        $this->assertSame('90.00', $this->db->query("SELECT skor FROM nilai WHERE tugas_id = {$id} AND user_id = '{$idm[1]}'")->fetch_assoc()['skor']);
        $this->assertCount(1, $this->audit('nilai.penyesuaian_dibatalkan'));

        // Perpanjangan untuk Kelompok Dua (Dodi; Cici tidak ikut karena dibekukan di Satu).
        [$pt, $pj] = self::wib('+3 days');
        $this->assertSame(303, $this->kirim($ajar, "{$t}/kelompok/{$dua}/perpanjangan", ['tanggal' => $pt, 'jam' => $pj, 'alasan' => 'Anggota sakit'])->status);
        $this->assertSame(1, $this->jumlah('perpanjangan', "tugas_id = {$id} AND kelompok_id = {$dua} AND user_id IS NULL"));
        $this->assertStringContainsString('data-perpanjangan', $dodi->get($t)->body);
        $this->assertStringNotContainsString('diperpanjang untuk kelompok', $ani->get($t)->body);

        // Ekspor: CSV memuat kolom kelompok; ZIP dinamai menurut kelompok.
        $csv = $this->kirim($ajar, "{$t}/csv")->body;
        $this->assertStringContainsString('Kelompok', strtok($csv, "\n"));
        $this->assertMatchesRegularExpression('/Mahasiswa Ani;"?Kelompok 1"?;/', $csv);
        $zip    = $this->kirim($ajar, "{$t}/zip");
        $this->assertSame(200, $zip->status);
        $berkas = tempnam(sys_get_temp_dir(), 'zip');
        file_put_contents($berkas, $zip->body);
        $z = new \ZipArchive();
        $this->assertTrue($z->open($berkas, \ZipArchive::CHECKCONS));
        $nama = [];
        for ($i = 0; $i < $z->numFiles; $i++) {
            $nama[] = (string) $z->getNameIndex($i);
        }
        $z->close();
        unlink($berkas);
        $this->assertSame(['Kelompok 1_kiriman.txt'], $nama, 'ZIP memuat versi terakhir (teks saja) Kelompok 1');
    }

    /**
     * Tugas perorangan K4 tidak berubah oleh adanya kelompok; /data-saya memuat riwayat kelompok sendiri.
     */
    public function testTugasPeroranganTetapDanDataSayaMemuatRiwayatKelompok(): void
    {
        $d    = $this->duniaKelompok();
        $ajar = $this->sebagai($d['pengajarA']);
        $ani  = $this->sebagai($d['m'][0]);
        $set  = $this->buatSet($ajar, $d['kelasXA'], 'Set data');
        $s    = "{$d['a']}/kelompok/{$set}";
        $this->assertSame(303, $this->kirim($ajar, "{$s}/grup", ['jumlah' => '1'])->status);
        $grup = array_values($this->grup($set))[0];
        $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => (string) $d['m'][0]['id'], 'grup' => (string) $grup])->status);
        $this->assertSame(303, $this->kirim($ajar, "{$s}/anggota", ['user' => (string) $d['m'][1]['id'], 'grup' => (string) $grup])->status);

        $id = $this->buatTugas($ajar, $d['a'], ['judul' => 'Tugas sendiri'], true);
        $this->bukaTugas($id, $d['kelasXA']);
        $this->assertSame(303, $this->kirim($ani, "{$d['a']}/tugas/{$id}/kiriman", ['teks' => 'Jawaban Ani'])->status);
        $this->assertNull($this->db->query("SELECT kelompok_id FROM kiriman WHERE tugas_id = {$id}")->fetch_assoc()['kelompok_id']);
        $this->assertSame(0, $this->jumlah('tugas_anggota'));
        $this->assertStringNotContainsString('Jawaban Ani', $this->sebagai($d['m'][1])->get("{$d['a']}/tugas/{$id}")->body);
        $this->assertSame(200, $ajar->get("{$d['a']}/tugas/{$id}/mahasiswa/{$d['m'][0]['id']}")->status);
        $this->assertSame(404, $ajar->get("{$d['a']}/tugas/{$id}/kelompok/{$grup}")->status);

        $r = new \Redis();
        $u = parse_url((string) getenv('REDIS_URL'));
        $r->connect((string) $u['host'], (int) ($u['port'] ?? 6379));
        if (($u['pass'] ?? '') !== '') {
            $r->auth($u['pass']);
        }
        $this->assertSame(15, (int) ltrim((string) $u['path'], '/'), 'tes hanya memakai Redis DB 15');
        $r->select(15);
        $r->del('ekspor:' . $d['m'][0]['id']);
        $j = json_decode($this->kirim($ani, '/data-saya/unduh')->body, true);
        $this->assertCount(1, $j['kelompok']);
        $this->assertSame(['Set data', 'Kelompok 1', 'UJX101', 'XA', null], [$j['kelompok'][0]['set'], $j['kelompok'][0]['kelompok'], $j['kelompok'][0]['mata_kuliah'], $j['kelompok'][0]['kelas'], $j['kelompok'][0]['keluar']]);
        $this->assertStringNotContainsString('Mahasiswa Bima', json_encode($j));
    }
}
