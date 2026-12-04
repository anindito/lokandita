<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Form tugas baru. Variabel: $ctx (konteks: mata kuliah atau kelas), $isian, $pertemuan, $galat.
 * Tugas baru selalu tersimpan sebagai DRAF dan belum punya waktu untuk kelas mana pun.
 */
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($ctx['kelas'] === null ? 'Kelas.kelas.kembali' : 'Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang('Kelas.tugas.baru') ?></h1>
<p class="redup"><span class="ltr"><?= esc($ctx['nama']) ?></span> · <?= lang('Kelas.tugas.untuk.' . ($ctx['kelas'] === null ? 'matkul' : 'kelas')) ?></p>

<?= view('_galat_form', ['galat' => $galat]) ?>

<form method="post" action="<?= $ctx['dasar'] ?>/tugas" class="kartu" data-form-tugas>
    <?= csrf_field() ?>
    <?= view('_tugas_isian', ['isian' => $isian, 'pertemuan' => $pertemuan, 'awalan' => 'g', 'terkunci' => false]) ?>
    <p class="petunjuk"><?= lang('Kelas.tugas.sebagaiDraf') ?></p>
    <div class="baris-tombol">
        <button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button>
        <a class="tombol tombol-sekunder" href="<?= $ctx['dasar'] ?>"><?= lang('Kelas.batal') ?></a>
    </div>
</form>
<?= $this->endSection() ?>
