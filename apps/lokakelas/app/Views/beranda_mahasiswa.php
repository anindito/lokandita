<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Beranda mahasiswa: kelas tempat ia terdaftar AKTIF pada tahun akademik aktif.
 * Variabel: $kelas (Roster::kelasSaya).
 */
?>
<?= view('_nav', ['akses' => $akses]) ?>
<h1><?= lang('Lokandita.halo', [esc($akses->identitas()->nama)]) ?></h1>

<h2><?= lang('Kelas.saya.judul') ?></h2>
<?php if ($kelas === []): ?>
    <div class="kartu" data-kelas-kosong><p><?= lang('Kelas.saya.kosong') ?></p></div>
<?php else: ?>
    <ul class="grid list-none gap-3 ps-0 sm:grid-cols-2" data-kelas-saya>
        <?php foreach ($kelas as $k): ?>
            <li class="kartu">
                <a class="font-bold" href="/kelas/<?= (int) $k['id'] ?>"><span class="ltr"><?= esc($k['matkul_kode']) ?></span> — <?= esc($k['matkul_nama']) ?></a>
                <p class="redup"><?= lang('Kelas.kelas.satu') ?> <?= esc($k['name']) ?></p>
            </li>
        <?php endforeach ?>
    </ul>
<?php endif ?>
<?= $this->endSection() ?>
