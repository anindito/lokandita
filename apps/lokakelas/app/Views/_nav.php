<?php
/**
 * Navigasi LokaKelas. Variabel: $akses (App\Policy\Akses), $lencana (int: pengumuman yang terlihat
 * bagi mahasiswa ini dan belum dibacanya, di semua kelasnya; 0 untuk staf). Menu akun bersama
 * tidak diubah (KONTRAK.md §4).
 */
?>
<nav class="admin-nav" aria-label="<?= lang('Kelas.navigasi') ?>">
    <a href="/beranda"><?= lang('Kelas.nav.beranda') ?><?php if ((int) $lencana > 0): ?> <span class="lencana keadaan-buka" data-lencana-pengumuman="<?= (int) $lencana ?>"><span aria-hidden="true"><?= (int) $lencana ?></span><span class="sr-only"><?= lang('Kelas.pengumuman.lencana', [(int) $lencana]) ?></span></span><?php endif ?></a>
    <a href="/data-saya"><?= lang('Kelas.nav.dataSaya') ?></a>
    <?php if ($akses->superadmin()): ?><a href="/audit"><?= lang('Kelas.audit.judul') ?></a><?php endif ?>
</nav>
