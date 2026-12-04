<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Form pengumuman baru. Variabel: $ctx (konteks: mata kuliah atau kelas), $isian (judul, isi,
 * pertemuan), $pertemuan (kosong di halaman mata kuliah), $maksMb, $galat. Pengumuman baru selalu
 * tersimpan sebagai DRAF.
 */
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/pengumuman"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.pengumuman.kembaliDaftar') ?></a></p>
<h1><?= lang('Kelas.pengumuman.baru') ?></h1>
<p class="redup"><span class="ltr"><?= esc($ctx['nama']) ?></span> · <?= lang('Kelas.pengumuman.untuk.' . ($ctx['kelas'] === null ? 'matkul' : 'kelas')) ?></p>

<?= view('_galat_form', ['galat' => $galat]) ?>

<form method="post" action="<?= $ctx['dasar'] ?>/pengumuman" class="kartu" enctype="multipart/form-data" data-form-pengumuman>
    <?= csrf_field() ?>
    <?= view('_pengumuman_isian', ['isian' => $isian, 'pertemuan' => $pertemuan, 'diKelas' => $ctx['kelas'] !== null, 'awalan' => 'n']) ?>
    <?= view('_pengumuman_berkas', ['awalan' => 'n', 'maksMb' => $maksMb, 'wajib' => false]) ?>
    <p class="petunjuk"><?= lang('Kelas.pengumuman.lampiranLagi', [\App\Libraries\Pengumuman::LAMPIRAN_MAKS]) ?></p>
    <p class="petunjuk"><?= lang('Kelas.pengumuman.sebagaiDraf') ?></p>
    <div class="baris-tombol">
        <button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button>
        <a class="tombol tombol-sekunder" href="<?= $ctx['dasar'] ?>/pengumuman"><?= lang('Kelas.batal') ?></a>
    </div>
</form>
<?= $this->endSection() ?>
