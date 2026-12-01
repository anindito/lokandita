<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Jawaban 413 dari App\Filters\BatasUnggah: permintaan melebihi batas PHP, sehingga form dan
 * bahasa pengguna tidak terbaca. Kalimatnya ditampilkan dalam ketiga bahasa. Variabel: $maksMb.
 */
$judul = lang('Kelas.unggah.judulTerlaluBesar');
?>
<div class="isi-sempit">
    <div class="kartu" role="alert" data-terlalu-besar>
        <h1><?= esc($judul) ?></h1>
        <?php foreach (['id', 'en', 'ar'] as $b): ?>
            <p lang="<?= $b ?>" dir="<?= $b === 'ar' ? 'rtl' : 'ltr' ?>"><?= esc(lang('Kelas.unggah.terlalu_besar', [$maksMb], $b === 'ar' ? 'ar-u-nu-latn' : $b)) ?></p>
        <?php endforeach ?>
        <div class="baris-tombol">
            <a class="tombol tombol-sekunder" href="/beranda"><?= lang('Kelas.nav.kembaliBeranda') ?></a>
        </div>
    </div>
</div>
<?= $this->endSection() ?>
