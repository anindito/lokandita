<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu materi untuk mahasiswa kelasnya. Variabel: $ctx, $m (sudah lolos syarat TERLIHAT),
 * $html (teks Markdown yang sudah diolah aman; kosong untuk berkas dan tautan).
 */
$alamat = $ctx['dasar'] . '/materi/' . (int) $m['id'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliKelas') ?></a></p>
<h1 dir="auto"><?= esc($m['judul']) ?></h1>
<p class="redup"><?= $m['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $m['pertemuan_nomor']]) ?></p>

<?php if ($m['jenis'] === 'TEKS'): ?>
    <article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-materi-teks><?= $html ?></article>
<?php elseif ($m['jenis'] === 'BERKAS'): ?>
    <div class="kartu">
        <p><span dir="auto" class="break-all"><?= esc($m['nama_asli']) ?></span> <span class="redup ltr">(<?= esc(strtoupper((string) $m['tipe'])) ?>, <?= esc(\App\Libraries\Berkas\Unggah::ukuran((int) $m['byte'])) ?>)</span></p>
        <div class="baris-tombol"><a class="tombol" href="<?= $alamat ?>/berkas" target="_blank" rel="noopener noreferrer" data-buka-berkas><?= lang('Kelas.materi.bukaBerkas') ?></a></div>
    </div>
<?php else: ?>
    <div class="kartu">
        <p><?= lang('Kelas.materi.tautanInfo') ?></p>
        <div class="baris-tombol"><a class="tombol" href="<?= $alamat ?>/buka" target="_blank" rel="noopener noreferrer" data-buka-tautan><?= lang('Kelas.materi.bukaTautan') ?></a></div>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
