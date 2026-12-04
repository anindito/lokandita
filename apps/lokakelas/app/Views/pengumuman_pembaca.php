<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Siapa di satu kelas yang sudah dan belum membaca satu pengumuman (SPEC-LOKAKELAS.md §9).
 * Variabel: $ctx, $n, $mahasiswa (id mahasiswa AKTIF kelas itu), $orang, $dibaca (id => waktu
 * baca pertama, UTC).
 */
$belum = array_values(array_filter($mahasiswa, static fn (string $id): bool => ! isset($dibaca[$id])));
$sudah = array_values(array_filter($mahasiswa, static fn (string $id): bool => isset($dibaca[$id])));
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/pengumuman/<?= (int) $n['id'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.pengumuman.kembaliPengumuman') ?></a></p>
<h1><?= lang('Kelas.pengumuman.pembaca.judul') ?></h1>
<div class="kartu">
    <p dir="auto"><strong><?= esc($n['judul']) ?></strong> <?= view('_pengumuman_status', ['n' => $n]) ?></p>
    <p class="text-xl font-bold" data-pembaca-jumlah><?= lang('Kelas.materi.jejak.xDariY', [count($sudah), count($mahasiswa)]) ?></p>
    <p class="redup"><?= lang('Kelas.pengumuman.pembaca.info') ?></p>
</div>

<h2><?= lang('Kelas.pengumuman.pembaca.belum') ?> (<?= count($belum) ?>)</h2>
<?php if ($belum === []): ?>
    <div class="kartu"><p><?= lang('Kelas.pengumuman.pembaca.semuaSudah') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-pembaca-belum>
            <thead><tr><th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th><th scope="col"><?= lang('Kelas.mhs.nama') ?></th></tr></thead>
            <tbody>
            <?php foreach ($belum as $id): ?>
                <tr><td class="ltr"><?= esc($orang[$id]['nomor_induk'] ?? '—') ?></td><td><?= esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang')) ?></td></tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>

<h2><?= lang('Kelas.pengumuman.pembaca.sudah') ?> (<?= count($sudah) ?>)</h2>
<?php if ($sudah === []): ?>
    <div class="kartu"><p><?= lang('Kelas.pengumuman.pembaca.belumAda') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-pembaca-sudah>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th>
                <th scope="col"><?= lang('Kelas.mhs.nama') ?></th>
                <th scope="col"><?= lang('Kelas.pengumuman.pembaca.pertama') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($sudah as $id): ?>
                <tr>
                    <td class="ltr"><?= esc($orang[$id]['nomor_induk'] ?? '—') ?></td>
                    <td><?= esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang')) ?></td>
                    <td class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($dibaca[$id])) ?></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
