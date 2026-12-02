<?php

use CodeIgniter\Router\RouteCollection;
use Lokandita\Auth\Routes as RuteBersama;

/** @var RouteCollection $routes */

// LokaKelas (SPEC-LOKAKELAS.md §15). K2 (KONTRAK.md §25): akses dan struktur — beranda, mata
// kuliah pada satu tahun akademik dengan pertemuan 1–16, kelas dengan jadwalnya, salinan dari
// tahun sebelumnya. K3 (KONTRAK.md §26): materi. Tugas, pengumuman dan presensi: K4–K6.
// /srv/berkas bukan berkas statis: berkas hanya keluar lewat App\Controllers\Materi, lewat
// materinya, sesudah hak diperiksa. Tidak ada rute yang menerima id atau kunci dokumen.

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
    // Materi dari sisi kelas: staf kelas itu semuanya; mahasiswanya hanya yang sudah terbit.
    // Angka kedua = id materi, selalu dibaca TERIKAT ke kelas di angka pertama.
    $routes->get('kelas/(:num)/materi/(:num)', 'Materi::lihat/kelas/$1/$2');
    $routes->get('kelas/(:num)/materi/(:num)/berkas', 'Materi::berkas/kelas/$1/$2');
    $routes->get('kelas/(:num)/materi/(:num)/buka', 'Materi::buka/kelas/$1/$2');
    // Ekspor data sendiri (KONTRAK.md §14): tanpa id di alamat.
    $routes->get('data-saya', 'DataSaya::index');
    $routes->post('data-saya/unduh', 'DataSaya::unduh');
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

    // Materi tingkat kelas (K3): staf yang melihat kelas itu.
    $routes->get('kelas/(:num)/materi/baru', 'Materi::baru/kelas/$1');
    $routes->post('kelas/(:num)/materi', 'Materi::buat/kelas/$1');
    $routes->post('kelas/(:num)/materi/(:num)', 'Materi::ubah/kelas/$1/$2');
    $routes->post('kelas/(:num)/materi/(:num)/versi', 'Materi::versi/kelas/$1/$2');
    $routes->post('kelas/(:num)/materi/(:num)/status', 'Materi::status/kelas/$1/$2');
    $routes->get('kelas/(:num)/materi/(:num)/jejak', 'Materi::jejak/kelas/$1/$2');
    // Angka terakhir = NOMOR versi di dalam materi itu, bukan id dokumen.
    $routes->get('kelas/(:num)/materi/(:num)/versi/(:num)/berkas', 'Materi::berkasVersi/kelas/$1/$2/$3');

    // Materi tingkat mata kuliah (K3): dilihat staf mata kuliah itu, diubah pengampu dan superadmin.
    $routes->get('mata-kuliah/(:num)/(:num)/materi/baru', 'Materi::baru/matkul/$1/$2');
    $routes->post('mata-kuliah/(:num)/(:num)/materi', 'Materi::buat/matkul/$1/$2');
    $routes->get('mata-kuliah/(:num)/(:num)/materi/(:num)', 'Materi::lihat/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/materi/(:num)', 'Materi::ubah/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/materi/(:num)/versi', 'Materi::versi/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/materi/(:num)/status', 'Materi::status/matkul/$1/$2/$3');
    $routes->get('mata-kuliah/(:num)/(:num)/materi/(:num)/berkas', 'Materi::berkas/matkul/$1/$2/$3');
    $routes->get('mata-kuliah/(:num)/(:num)/materi/(:num)/versi/(:num)/berkas', 'Materi::berkasVersi/matkul/$1/$2/$3/$4');
});

// Log audit: superadmin saja, hanya dibaca.
$routes->get('audit', 'AuditLog::daftar', ['filter' => 'masuk:superadmin']);
