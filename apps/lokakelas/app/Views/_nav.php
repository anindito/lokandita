<?php
/**
 * Navigasi LokaKelas. Variabel: $akses (App\Policy\Akses). Menu akun bersama tidak diubah
 * (KONTRAK.md §4).
 */
?>
<nav class="admin-nav" aria-label="<?= lang('Kelas.navigasi') ?>">
    <a href="/beranda"><?= lang('Kelas.nav.beranda') ?></a>
    <a href="/data-saya"><?= lang('Kelas.nav.dataSaya') ?></a>
    <?php if ($akses->superadmin()): ?><a href="/audit"><?= lang('Kelas.audit.judul') ?></a><?php endif ?>
</nav>
