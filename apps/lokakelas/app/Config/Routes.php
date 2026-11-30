<?php

use CodeIgniter\Router\RouteCollection;
use Lokandita\Auth\Routes as RuteBersama;

/** @var RouteCollection $routes */

// LokaKelas tahap K2 (SPEC-LOKAKELAS.md §15; KONTRAK.md §25): akses dan struktur — beranda,
// mata kuliah pada satu tahun akademik dengan pertemuan 1–16, kelas dengan jadwalnya, salinan
// dari tahun sebelumnya. Materi, tugas, pengumuman dan presensi datang pada tahap K3–K6.
// Tidak ada rute yang menjawab berkas: /srv/berkas bukan berkas statis.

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

// Semua pengguna yang masuk dan punya akses `lokakelas`. Kelas mana yang terbuka diputuskan
// App\Policy\Akses di dalam kueri roster: staf dalam lingkupnya, mahasiswa kelasnya sendiri.
$routes->group('', ['filter' => 'masuk'], static function (RouteCollection $routes): void {
    $routes->get('beranda', 'Beranda::index');
    $routes->get('kelas/(:num)', 'Kelas::lihat/$1');
});

// Staf. Mata kuliah atau kelas di luar lingkup dijawab 404 oleh controller, sama seperti
// nomor yang tidak ada; mahasiswa ditolak filter (403).
$routes->group('', ['filter' => 'masuk:superadmin,dosen'], static function (RouteCollection $routes): void {
    // (:num)/(:num) = id mata kuliah / id tahun akademik (keduanya id roster).
    $routes->get('mata-kuliah/(:num)/(:num)', 'Matkul::lihat/$1/$2');
    $routes->post('mata-kuliah/(:num)/(:num)/siapkan', 'Matkul::siapkan/$1/$2');
    $routes->get('mata-kuliah/(:num)/(:num)/salin', 'Matkul::salinForm/$1/$2');
    $routes->post('mata-kuliah/(:num)/(:num)/salin', 'Matkul::salin/$1/$2');
    // Angka terakhir = NOMOR pertemuan (1–16) di dalam mata kuliah-tahun atau kelas itu, bukan id
    // baris: tidak ada id pertemuan milik mata kuliah lain yang bisa diselipkan ke alamat.
    $routes->post('mata-kuliah/(:num)/(:num)/pertemuan/(:num)', 'Matkul::ubahPertemuan/$1/$2/$3');
    $routes->post('kelas/(:num)/jadwal/(:num)', 'Kelas::jadwal/$1/$2');
});

// Log audit: superadmin saja, hanya dibaca.
$routes->get('audit', 'AuditLog::daftar', ['filter' => 'masuk:superadmin']);
