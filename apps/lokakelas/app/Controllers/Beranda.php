<?php

declare(strict_types=1);

namespace App\Controllers;

use CodeIgniter\Controller;
use CodeIgniter\HTTP\ResponseInterface;
use Lokandita\Auth\Current;

/**
 * Beranda sementara tahap K1: menyapa pengguna yang masuk dan mengatakan bahwa LokaKelas sedang
 * disiapkan. Tidak membaca roster dan tidak membaca skema LokaKelas; daftar kelas datang di K2
 * (SPEC-LOKAKELAS.md §15). Rutenya berada di belakang filter `masuk` (KONTRAK.md §4).
 */
final class Beranda extends Controller
{
    public function index(): ResponseInterface
    {
        $identitas = Current::identity();
        if ($identitas === null) {
            throw new \LogicException('Rute ini tidak dipasangi filter masuk.');
        }

        return $this->response->setBody(view('beranda', [
            'judul' => lang('Lokandita.beranda'),
            'nama'  => $identitas->nama,
        ]));
    }
}
