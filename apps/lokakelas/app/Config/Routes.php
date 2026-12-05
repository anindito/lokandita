<?php

use CodeIgniter\Router\RouteCollection;
use Lokandita\Auth\Routes as RuteBersama;

/** @var RouteCollection $routes */

// LokaKelas (SPEC-LOKAKELAS.md §15). K2 (KONTRAK.md §25): akses dan struktur — beranda, mata
// kuliah pada satu tahun akademik dengan pertemuan 1–16, kelas dengan jadwalnya, salinan dari
// tahun sebelumnya. K3 (KONTRAK.md §26): materi. K4 (KONTRAK.md §27): tugas perorangan.
// K5 (KONTRAK.md §28): pengumuman. Tugas kelompok dan presensi: K4b, K6.
// /srv/berkas bukan berkas statis: berkas hanya keluar lewat App\Controllers\Materi,
// App\Controllers\Tugas dan App\Controllers\Pengumuman, lewat materi, kiriman atau pengumumannya,
// sesudah hak diperiksa. Tidak ada rute yang menerima id atau kunci dokumen.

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
    // Tugas dari sisi kelas (K4): staf kelas itu semuanya; mahasiswanya hanya yang sudah terbuka
    // bagi kelasnya. Angka kedua = id tugas, selalu dibaca TERIKAT ke kelas di angka pertama.
    $routes->get('kelas/(:num)/tugas/(:num)', 'Tugas::lihat/kelas/$1/$2');
    // Pengumuman dari sisi kelas (K5): staf kelas itu semuanya; mahasiswanya hanya yang sudah terbit
    // dan sudah waktunya. Angka kedua = id pengumuman, selalu dibaca TERIKAT ke kelas di angka
    // pertama; angka ketiga = NOMOR lampiran di dalam pengumuman itu, bukan id dokumen.
    $routes->get('kelas/(:num)/pengumuman', 'Pengumuman::daftar/kelas/$1');
    $routes->get('kelas/(:num)/pengumuman/(:num)', 'Pengumuman::lihat/kelas/$1/$2');
    $routes->get('kelas/(:num)/pengumuman/(:num)/lampiran/(:num)', 'Pengumuman::lampiran/kelas/$1/$2/$3');
    // Set kelompok kelas (K4b, KONTRAK.md §29): staf kelas itu mengelola; mahasiswanya melihat
    // kelompoknya sendiri dan, selama pendaftaran terbuka, nama dan jumlah anggota kelompok lain.
    $routes->get('kelas/(:num)/kelompok', 'Kelompok::daftar/$1');
    $routes->get('kelas/(:num)/kelompok/(:num)', 'Kelompok::lihat/$1/$2');
    // Presensi (K6, KONTRAK.md §30): staf kelas itu melihat ke-16 lembar dan rekap kelas;
    // mahasiswanya hanya rekapnya sendiri.
    $routes->get('kelas/(:num)/presensi', 'Presensi::daftar/$1');
    // Ekspor data sendiri (KONTRAK.md §14): tanpa id di alamat.
    $routes->get('data-saya', 'DataSaya::index');
    $routes->post('data-saya/unduh', 'DataSaya::unduh');
});

// Mahasiswa saja: mengirim tugas, dan berkas kiriman serta berkas umpan balik MILIK SENDIRI
// (nomor versi / nomor urut berkas). Staf ditolak filter (403): staf membuka berkas seorang
// mahasiswa lewat alamat …/mahasiswa/{id pengguna}/… di bawah.
$routes->group('', ['filter' => 'masuk:mahasiswa'], static function (RouteCollection $routes): void {
    $routes->post('kelas/(:num)/tugas/(:num)/kiriman', 'Tugas::kirim/$1/$2');
    $routes->get('kelas/(:num)/tugas/(:num)/kiriman/(:num)/berkas/(:num)', 'Tugas::berkasSaya/$1/$2/$3/$4');
    $routes->get('kelas/(:num)/tugas/(:num)/umpan-balik', 'Tugas::umpanBalikSaya/$1/$2');
    // Pendaftaran kelompok oleh mahasiswa (K4b): hanya selama pendaftaran set itu terbuka.
    $routes->post('kelas/(:num)/kelompok/(:num)/buat', 'Kelompok::buatSendiri/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/gabung', 'Kelompok::gabung/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/keluar', 'Kelompok::keluar/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/ketua', 'Kelompok::pilihKetua/$1/$2');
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

    // Tugas tingkat kelas (K4), dan pekerjaan PER KELAS untuk tugas apa pun yang berlaku di kelas
    // itu: waktu, rilis nilai, ekspor, dan — per mahasiswa — kiriman, nilai, perpanjangan.
    $routes->get('kelas/(:num)/tugas/baru', 'Tugas::baru/kelas/$1');
    $routes->post('kelas/(:num)/tugas', 'Tugas::buat/kelas/$1');
    $routes->post('kelas/(:num)/tugas/csv', 'Tugas::csvKelas/$1');
    $routes->post('kelas/(:num)/tugas/(:num)', 'Tugas::ubah/kelas/$1/$2');
    $routes->post('kelas/(:num)/tugas/(:num)/status', 'Tugas::status/kelas/$1/$2');
    $routes->post('kelas/(:num)/tugas/(:num)/waktu', 'Tugas::waktu/$1/$2');
    $routes->post('kelas/(:num)/tugas/(:num)/rilis', 'Tugas::rilis/$1/$2');
    $routes->post('kelas/(:num)/tugas/(:num)/csv', 'Tugas::csv/$1/$2');
    $routes->post('kelas/(:num)/tugas/(:num)/zip', 'Tugas::zip/$1/$2');
    // Bagian sesudah /mahasiswa/ = id pengguna (UUID); harus mahasiswa kelas di angka pertama.
    $routes->get('kelas/(:num)/tugas/(:num)/mahasiswa/([0-9a-f-]{36})', 'Tugas::mahasiswa/$1/$2/$3');
    $routes->post('kelas/(:num)/tugas/(:num)/mahasiswa/([0-9a-f-]{36})/nilai', 'Tugas::nilai/$1/$2/$3');
    $routes->post('kelas/(:num)/tugas/(:num)/mahasiswa/([0-9a-f-]{36})/perpanjangan', 'Tugas::perpanjangan/$1/$2/$3');
    $routes->get('kelas/(:num)/tugas/(:num)/mahasiswa/([0-9a-f-]{36})/kiriman/(:num)/berkas/(:num)', 'Tugas::berkasStaf/$1/$2/$3/$4/$5');
    $routes->get('kelas/(:num)/tugas/(:num)/mahasiswa/([0-9a-f-]{36})/umpan-balik', 'Tugas::umpanBalikStaf/$1/$2/$3');
    // Tugas KELOMPOK (K4b, KONTRAK.md §29): per kelompok. Angka ketiga = id kelompok, selalu
    // dibaca terikat ke set yang dipakai tugas itu di kelas pada angka pertama.
    $routes->get('kelas/(:num)/tugas/(:num)/kelompok/(:num)', 'Tugas::kelompok/$1/$2/$3');
    $routes->post('kelas/(:num)/tugas/(:num)/kelompok/(:num)/nilai', 'Tugas::nilaiKelompok/$1/$2/$3');
    $routes->post('kelas/(:num)/tugas/(:num)/kelompok/(:num)/penyesuaian', 'Tugas::penyesuaian/$1/$2/$3');
    $routes->post('kelas/(:num)/tugas/(:num)/kelompok/(:num)/perpanjangan', 'Tugas::perpanjanganKelompok/$1/$2/$3');
    $routes->get('kelas/(:num)/tugas/(:num)/kelompok/(:num)/kiriman/(:num)/berkas/(:num)', 'Tugas::berkasKelompok/$1/$2/$3/$4/$5');
    $routes->get('kelas/(:num)/tugas/(:num)/kelompok/(:num)/umpan-balik', 'Tugas::umpanBalikKelompok/$1/$2/$3');
    // Set kelompok kelas (K4b): dikelola staf kelas itu.
    $routes->post('kelas/(:num)/kelompok', 'Kelompok::buatSet/$1');
    $routes->post('kelas/(:num)/kelompok/(:num)', 'Kelompok::ubahSet/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/pendaftaran', 'Kelompok::pendaftaran/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/grup', 'Kelompok::tambahGrup/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/acak', 'Kelompok::acak/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/anggota', 'Kelompok::anggota/$1/$2');
    $routes->post('kelas/(:num)/kelompok/(:num)/grup/(:num)', 'Kelompok::ubahGrup/$1/$2/$3');
    $routes->post('kelas/(:num)/kelompok/(:num)/grup/(:num)/ketua', 'Kelompok::ketua/$1/$2/$3');

    // Presensi (K6): lembar per pertemuan, diisi staf kelas itu. Angka kedua = NOMOR pertemuan
    // (1–16), bukan id lembar; bagian sesudah /mahasiswa/ = id pengguna (UUID) mahasiswa kelas itu.
    // Tidak ada rute yang menghapus lembar, baris presensi atau riwayatnya.
    $routes->post('kelas/(:num)/presensi/csv', 'Presensi::csv/$1');
    $routes->get('kelas/(:num)/presensi/mahasiswa/([0-9a-f-]{36})', 'Presensi::mahasiswa/$1/$2');
    $routes->get('kelas/(:num)/presensi/(:num)', 'Presensi::lembar/$1/$2');
    $routes->post('kelas/(:num)/presensi/(:num)', 'Presensi::buka/$1/$2');
    $routes->post('kelas/(:num)/presensi/(:num)/semua-hadir', 'Presensi::semuaHadir/$1/$2');
    $routes->post('kelas/(:num)/presensi/(:num)/mahasiswa/([0-9a-f-]{36})', 'Presensi::simpan/$1/$2/$3');
    $routes->post('kelas/(:num)/presensi/(:num)/tanggal', 'Presensi::tanggal/$1/$2');
    $routes->get('kelas/(:num)/presensi/(:num)/riwayat', 'Presensi::riwayat/$1/$2');
    // Ambang kehadiran mata kuliah pada tahun itu (K6): pengampu dan superadmin.
    $routes->post('mata-kuliah/(:num)/(:num)/ambang', 'Matkul::ambang/$1/$2');

    // Tugas tingkat mata kuliah (K4): dilihat staf mata kuliah itu, diubah pengampu dan superadmin.
    $routes->get('mata-kuliah/(:num)/(:num)/tugas/baru', 'Tugas::baru/matkul/$1/$2');
    $routes->post('mata-kuliah/(:num)/(:num)/tugas', 'Tugas::buat/matkul/$1/$2');
    $routes->get('mata-kuliah/(:num)/(:num)/tugas/(:num)', 'Tugas::lihat/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/tugas/(:num)', 'Tugas::ubah/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/tugas/(:num)/status', 'Tugas::status/matkul/$1/$2/$3');

    // Pengumuman kelas, atau satu pertemuan kelas itu (K5): staf yang melihat kelas itu.
    $routes->get('kelas/(:num)/pengumuman/baru', 'Pengumuman::baru/kelas/$1');
    $routes->post('kelas/(:num)/pengumuman', 'Pengumuman::buat/kelas/$1');
    $routes->post('kelas/(:num)/pengumuman/(:num)', 'Pengumuman::ubah/kelas/$1/$2');
    $routes->post('kelas/(:num)/pengumuman/(:num)/status', 'Pengumuman::status/kelas/$1/$2');
    $routes->post('kelas/(:num)/pengumuman/(:num)/lampiran', 'Pengumuman::lampiranTambah/kelas/$1/$2');
    $routes->post('kelas/(:num)/pengumuman/(:num)/lampiran/(:num)/lepas', 'Pengumuman::lampiranLepas/kelas/$1/$2/$3');
    $routes->get('kelas/(:num)/pengumuman/(:num)/pembaca', 'Pengumuman::pembaca/kelas/$1/$2');

    // Pengumuman untuk semua kelas sebuah mata kuliah (K5): dilihat staf mata kuliah itu, diubah
    // pengampu dan superadmin.
    $routes->get('mata-kuliah/(:num)/(:num)/pengumuman', 'Pengumuman::daftar/matkul/$1/$2');
    $routes->get('mata-kuliah/(:num)/(:num)/pengumuman/baru', 'Pengumuman::baru/matkul/$1/$2');
    $routes->post('mata-kuliah/(:num)/(:num)/pengumuman', 'Pengumuman::buat/matkul/$1/$2');
    $routes->get('mata-kuliah/(:num)/(:num)/pengumuman/(:num)', 'Pengumuman::lihat/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/pengumuman/(:num)', 'Pengumuman::ubah/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/pengumuman/(:num)/status', 'Pengumuman::status/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/pengumuman/(:num)/lampiran', 'Pengumuman::lampiranTambah/matkul/$1/$2/$3');
    $routes->post('mata-kuliah/(:num)/(:num)/pengumuman/(:num)/lampiran/(:num)/lepas', 'Pengumuman::lampiranLepas/matkul/$1/$2/$3/$4');
    $routes->get('mata-kuliah/(:num)/(:num)/pengumuman/(:num)/lampiran/(:num)', 'Pengumuman::lampiran/matkul/$1/$2/$3/$4');
});

// Log audit: superadmin saja, hanya dibaca.
$routes->get('audit', 'AuditLog::daftar', ['filter' => 'masuk:superadmin']);
