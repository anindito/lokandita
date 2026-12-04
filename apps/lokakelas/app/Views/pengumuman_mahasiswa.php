<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu pengumuman untuk mahasiswa kelasnya. Variabel: $ctx, $n (sudah lolos syarat TERLIHAT),
 * $html (isi Markdown yang sudah diolah aman), $lampiran (yang masih terpasang), $orang.
 */
use App\Libraries\Berkas\Unggah;
use Lokandita\Auth\Waktu;

$alamat = $ctx['dasar'] . '/pengumuman/' . (int) $n['id'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/pengumuman"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.pengumuman.kembaliDaftar') ?></a></p>
<h1 dir="auto"><?= esc($n['judul']) ?></h1>
<p class="redup" data-pengumuman-keterangan>
    <?= esc($orang[$n['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($n['terbit_pada'])) ?></span>
    <?php if ($n['pertemuan_nomor'] !== null): ?> · <?= lang('Kelas.pertemuan.ke', [(int) $n['pertemuan_nomor']]) ?><?php endif ?>
    <?php if ($n['disunting_pada'] !== null): ?> · <span data-diubah><?= lang('Kelas.pengumuman.diubahPada') ?> <span class="ltr"><?= esc(Waktu::lokal($n['disunting_pada'])) ?></span></span><?php endif ?>
</p>

<article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-pengumuman-isi><?= $html ?></article>

<?php if ($lampiran !== []): ?>
    <h2><?= lang('Kelas.pengumuman.lampiran') ?></h2>
    <ul class="kartu grid list-none gap-1 ps-0" data-lampiran-saya>
        <?php foreach ($lampiran as $l): ?>
            <li>
                <a href="<?= $alamat ?>/lampiran/<?= (int) $l['nomor'] ?>" target="_blank" rel="noopener noreferrer" dir="auto" class="break-all"><?= esc($l['nama_asli']) ?></a>
                <span class="redup ltr">(<?= esc(strtoupper((string) $l['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $l['byte'])) ?>)</span>
            </li>
        <?php endforeach ?>
    </ul>
<?php endif ?>
<?= $this->endSection() ?>
