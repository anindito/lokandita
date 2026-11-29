<?php

use CodeIgniter\Router\RouteCollection;
use Lokandita\Auth\Routes as RuteBersama;

/** @var RouteCollection $routes */

// LokaKelas tahap K1 (SPEC-LOKAKELAS.md §15): kerangka di belakang halaman pemeliharaan.
// Jalan masuk dan satu beranda sementara; kelas, materi, tugas, pengumuman dan presensi
// datang pada tahap K2–K6. Tidak ada rute yang menjawab berkas: /srv/berkas bukan berkas statis.

// KONTRAK.md §11: dipakai infra/deploy.sh untuk memastikan commit yang berjalan.
$routes->get('healthz', '\Lokandita\Auth\Controllers\Healthz::index');

// Menu akun: keluar, perpanjang sesi, preferensi (KONTRAK.md §4).
RuteBersama::akun($routes);

// Setiap rute baru WAJIB didaftarkan juga di tests/Policy/MatriksAksesTest.php;
// tes itu gagal bila ada rute di sini yang tidak ada di matriksnya.

// Tanpa sesi (KONTRAK.md §4 "Public routes"): halaman depan singkat dan pilihan bahasa.
// Tidak membaca basis data apa pun. /robots.txt adalah berkas statis di public/.
$routes->get('/', 'Depan::index');
RuteBersama::publik($routes);

// Semua pengguna yang masuk dan punya akses `lokakelas`.
$routes->get('beranda', 'Beranda::index', ['filter' => 'masuk']);
