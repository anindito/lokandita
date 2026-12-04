<?php

declare(strict_types=1);

namespace App\Controllers;

use App\Libraries\Berkas\Jenis;
use App\Libraries\Berkas\Penyimpanan;
use App\Libraries\Berkas\Unggah;
use App\Libraries\Pengumuman;
use App\Libraries\Roster;
use App\Policy\Akses;
use CodeIgniter\Controller;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\Current;
use Lokandita\Auth\Log;

/**
 * Dasar semua halaman bersesi LokaKelas. Setiap rute di sini berada di belakang filter
 * `masuk` (KONTRAK.md §4), jadi identitas selalu ada.
 */
abstract class BaseController extends Controller
{
    private ?Akses $akses = null;

    /** @var array<int, int>|null id kelas => jumlah pengumuman yang belum dibaca */
    private ?array $lencana = null;

    protected function akses(): Akses
    {
        if ($this->akses === null) {
            $identitas = Current::identity();
            if ($identitas === null) {
                throw new \LogicException('Rute ini tidak dipasangi filter masuk.');
            }
            $this->akses = new Akses($identitas);
        }

        return $this->akses;
    }

    protected function roster(): Roster
    {
        return new Roster($this->akses());
    }

    /**
     * Jawaban untuk baris yang tidak ada ATAU di luar hak pengguna. Keduanya sengaja tidak
     * dibedakan, supaya nomor di URL tidak bisa dipakai menebak kelas atau mata kuliah mana
     * yang ada (SPEC-LOKAKELAS.md §3).
     */
    protected function tidakDitemukan(string $apa): ResponseInterface
    {
        Log::event('access.denied', [
            'user'   => $this->akses()->identitas()->userId,
            'reason' => 'outside_scope_or_missing',
            'what'   => $apa,
            'path'   => $this->request->getUri()->getPath(),
        ]);

        return $this->response->setStatusCode(404)->setBody(view('Lokandita\Auth\Views\pesan', [
            'judul' => lang('Lokandita.tidakDitemukan'),
            'teks'  => lang('Kelas.tidakDitemukan'),
        ]));
    }

    /**
     * Jawaban untuk yang terlihat tetapi tidak boleh diubah oleh pengguna ini: pengajar pada isi
     * tingkat mata kuliah ('bukanPengampu'), atau siapa pun pada tahun akademik yang tidak aktif
     * atau kelas yang diarsipkan ('hanyaBaca').
     */
    protected function terlarang(string $alasan): ResponseInterface
    {
        Log::event('access.denied', [
            'user'   => $this->akses()->identitas()->userId,
            'reason' => $alasan === 'hanyaBaca' ? 'read_only' : 'role',
            'path'   => $this->request->getUri()->getPath(),
        ]);

        return $this->response->setStatusCode(403)->setBody(view('Lokandita\Auth\Views\pesan', [
            'judul' => lang('Lokandita.tidakBerhak'),
            'teks'  => lang('Kelas.tolak.' . $alasan),
        ]));
    }

    /**
     * Pesan sesudah pengalihan: ?pesan=<kode> yang dikenal halaman itu. Kode lain diabaikan.
     *
     * @param array<string, array{0: string, 1: string}> $dikenal kode => [jenis, kunci bahasa]
     *
     * @return list<array{jenis: string, teks: string}>
     */
    protected function pesanDariQuery(array $dikenal): array
    {
        $kode = (string) $this->request->getGet('pesan');

        return isset($dikenal[$kode]) ? [['jenis' => $dikenal[$kode][0], 'teks' => lang($dikenal[$kode][1])]] : [];
    }

    /**
     * Lencana pengumuman (SPEC-LOKAKELAS.md §9): untuk tiap kelas tempat pengguna ini MAHASISWA
     * sekarang, berapa pengumuman yang terlihat baginya dan belum dibacanya. Kelasnya dibaca dari
     * roster dengan syarat App\Policy\Akses pada permintaan ini, jadi pengumuman kelas lain — juga
     * kelas lamanya sesudah ia dipindah — tidak pernah terhitung. Staf tidak punya lencana.
     *
     * Dihitung satu kali per permintaan, dan baru SESUDAH controller mencatat pembukaan sebuah
     * pengumuman: halaman pengumuman yang baru dibuka sudah menampilkan lencana yang berkurang.
     *
     * @return array<int, int> id kelas => jumlah
     */
    protected function lencana(): array
    {
        if ($this->lencana === null) {
            $this->lencana = [];
            if ($this->akses()->mahasiswa()) {
                $userId = $this->akses()->identitas()->userId;
                foreach ($this->roster()->kelasSaya() as $k) {
                    $this->lencana[(int) $k['id']] = Pengumuman::belumDibaca((int) $k['course_id'], (int) $k['academic_year_id'], (int) $k['id'], $userId);
                }
            }
        }

        return $this->lencana;
    }

    /**
     * @param array<string, mixed> $data
     */
    protected function halaman(string $view, array $data = [], int $status = 200): ResponseInterface
    {
        $data['akses']   = $this->akses();
        $data['lencana'] = array_sum($this->lencana());

        return $this->response->setStatusCode($status)->setBody(view($view, $data));
    }

    /**
     * Mata kuliah-tahun atau kelas di alamat, dibaca dari roster dengan syarat hak pengguna ini.
     *
     * @param list<string> $a parameter rute; id konteksnya diambil dari depan
     *
     * @return array<string, mixed>|ResponseInterface konteks, atau 404 bila tidak ada / di luar hak
     */
    protected function konteks(string $asal, array &$a): array|ResponseInterface
    {
        $roster = $this->roster();
        if ($asal === 'matkul') {
            $mt = $this->akses()->staf() ? $roster->matkulTahun((int) array_shift($a), (int) array_shift($a)) : null;
            if ($mt === null) {
                return $this->tidakDitemukan('course');
            }

            return [
                'asal' => 'matkul', 'dasar' => '/mata-kuliah/' . (int) $mt['id'] . '/' . (int) $mt['tahun_id'], 'staf' => true,
                'matkul' => (int) $mt['id'], 'tahun' => (int) $mt['tahun_id'], 'kelas' => null,
                'diampu' => (int) $mt['diampu'] === 1, 'tahunAktif' => $mt['tahun_status'] === 'active', 'kelasAktif' => false,
                'nama' => $mt['code'] . ' — ' . $mt['tahun_label'], 'kode' => $mt['code'], 'namaKelas' => null,
            ];
        }
        $staf = $this->akses()->staf();
        $k    = $staf ? $roster->kelas((int) array_shift($a)) : $roster->kelasMahasiswa((int) array_shift($a));
        if ($k === null) {
            return $this->tidakDitemukan('class');
        }
        $tahunAktif = $k['tahun_status'] === 'active';

        return [
            'asal' => 'kelas', 'dasar' => '/kelas/' . (int) $k['id'], 'staf' => $staf,
            'matkul' => (int) $k['course_id'], 'tahun' => (int) $k['academic_year_id'], 'kelas' => (int) $k['id'],
            'diampu' => $staf && (int) $k['diampu'] === 1, 'tahunAktif' => $tahunAktif, 'kelasAktif' => $tahunAktif && $k['archived_at'] === null,
            'nama' => $k['matkul_kode'] . ' ' . $k['name'], 'kode' => $k['matkul_kode'], 'namaKelas' => $k['name'],
        ];
    }

    /**
     * Berkas sudah di volume tetapi barisnya tidak jadi ditulis. Berkas tidak pernah dihapus,
     * jadi ia tertinggal tanpa baris; dicatat supaya terlihat.
     *
     * @param array<string, mixed>|null $berkas
     */
    protected static function yatim(?array $berkas): void
    {
        if ($berkas !== null) {
            Log::event('berkas.yatim', ['kunci' => $berkas['kunci'], 'byte' => $berkas['byte']]);
        }
    }

    /**
     * Jawaban berkas (SPEC-LOKAKELAS.md §11). Jenis dan nama unduhannya berasal dari tipe hasil
     * pemeriksaan ISI saat diunggah. Hanya PDF dan gambar yang tampil di peramban; selain itu
     * selalu lampiran. Tidak boleh ditebak peramban (nosniff) dan tidak boleh disimpan cache.
     *
     * @param array<string, mixed> $d        baris dengan kunci, tipe, nama_asli
     * @param bool|null            $lampiran true = selalu lampiran, juga untuk PDF dan gambar
     */
    protected function jawabBerkas(array $d, ?bool $lampiran = null): ResponseInterface
    {
        $jalur = (new Penyimpanan())->jalur((string) $d['kunci']);
        if ($jalur === null || ! isset(Jenis::TIPE[$d['tipe']])) {
            // Baris ada tetapi berkasnya tidak: volume tidak terpasang atau belum dipulihkan.
            Log::event('berkas.hilang', ['kunci' => $d['kunci']]);

            return $this->tidakDitemukan('file_missing');
        }
        [$mime, , $tampil] = Jenis::TIPE[$d['tipe']];
        $nama              = Unggah::namaUnduh((string) $d['nama_asli'], (string) $d['tipe']);
        $ascii             = (string) preg_replace('/[^\x20-\x7E]/', '_', $nama);
        $jawab             = $this->response->download($jalur, null);
        $jawab->setContentType($mime, '');
        $jawab->setHeader('Content-Disposition', ($tampil && $lampiran !== true ? 'inline' : 'attachment') . '; filename="' . $ascii . '"; filename*=UTF-8\'\'' . rawurlencode($nama));
        $jawab->setHeader('Cache-Control', 'private, no-store');
        $jawab->setHeader('X-Content-Type-Options', 'nosniff');

        return $jawab;
    }
}
