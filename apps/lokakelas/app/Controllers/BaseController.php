<?php

declare(strict_types=1);

namespace App\Controllers;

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
     * @param array<string, mixed> $data
     */
    protected function halaman(string $view, array $data = [], int $status = 200): ResponseInterface
    {
        $data['akses'] = $this->akses();

        return $this->response->setStatusCode($status)->setBody(view($view, $data));
    }
}
