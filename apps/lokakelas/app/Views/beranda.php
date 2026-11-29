<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Beranda sementara tahap K1. Variabel: $nama (nama pengguna yang masuk).
 */
?>
<h1><?= lang('Lokandita.halo', [esc($nama)]) ?></h1>
<div class="kartu">
    <h2><?= lang('Kelas.beranda.judul') ?></h2>
    <p><?= lang('Kelas.beranda.disiapkan') ?></p>
</div>
<?= $this->endSection() ?>
