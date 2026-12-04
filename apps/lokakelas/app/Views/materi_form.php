<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Form materi baru. Variabel: $ctx (konteks: mata kuliah atau kelas), $isian (jenis, judul,
 * pertemuan, tautan, teks), $pertemuan, $maksMb, $galat. Materi baru selalu tersimpan sebagai DRAF.
 */
$jenis = $isian['jenis'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($ctx['kelas'] === null ? 'Kelas.kelas.kembali' : 'Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang('Kelas.materi.baru.' . $jenis) ?></h1>
<p class="redup"><span class="ltr"><?= esc($ctx['nama']) ?></span> · <?= lang('Kelas.materi.untuk.' . ($ctx['kelas'] === null ? 'matkul' : 'kelas')) ?></p>

<?= view('_galat_form', ['galat' => $galat]) ?>

<form method="post" action="<?= $ctx['dasar'] ?>/materi" class="kartu" data-form-materi<?= $jenis === 'BERKAS' ? ' enctype="multipart/form-data"' : '' ?>>
    <?= csrf_field() ?>
    <input type="hidden" name="jenis" value="<?= esc($jenis, 'attr') ?>">
    <?= view('_materi_isian', ['jenis' => $jenis, 'isian' => $isian, 'pertemuan' => $pertemuan, 'awalan' => 'm']) ?>
    <?php if ($jenis === 'BERKAS'): ?><?= view('_materi_berkas', ['awalan' => 'm', 'maksMb' => $maksMb]) ?><?php endif ?>
    <p class="petunjuk"><?= lang('Kelas.materi.sebagaiDraf') ?></p>
    <div class="baris-tombol">
        <button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button>
        <a class="tombol tombol-sekunder" href="<?= $ctx['dasar'] ?>"><?= lang('Kelas.batal') ?></a>
    </div>
</form>
<?= $this->endSection() ?>
