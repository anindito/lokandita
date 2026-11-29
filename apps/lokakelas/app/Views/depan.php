<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<div class="isi-sempit">
    <div class="kartu">
        <h1><?= lang('Kelas.depan.judul') ?></h1>
        <p><?= lang('Kelas.depan.pembuka') ?></p>
        <div class="baris-tombol">
            <a class="tombol" href="/beranda" rel="nofollow"><?= lang('Lokandita.masuk') ?></a>
        </div>
    </div>
</div>
<?= $this->endSection() ?>
