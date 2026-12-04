<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Jejak akses satu materi untuk satu kelas (SPEC-LOKAKELAS.md §6). Variabel: $ctx, $m,
 * $mahasiswa (id mahasiswa AKTIF kelas itu), $orang, $dibuka (id => [pertama, terakhir], UTC).
 */
$belum = array_values(array_filter($mahasiswa, static fn (string $id): bool => ! isset($dibuka[$id])));
$sudah = array_values(array_filter($mahasiswa, static fn (string $id): bool => isset($dibuka[$id])));
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/materi/<?= (int) $m['id'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliMateri') ?></a></p>
<h1><?= lang('Kelas.materi.jejak.judul') ?></h1>
<div class="kartu">
    <p dir="auto"><strong><?= esc($m['judul']) ?></strong> <?= view('_materi_status', ['m' => $m]) ?></p>
    <p class="text-xl font-bold" data-jejak-jumlah><?= lang('Kelas.materi.jejak.xDariY', [count($sudah), count($mahasiswa)]) ?></p>
    <p class="redup"><?= lang('Kelas.materi.jejak.info') ?></p>
</div>

<h2><?= lang('Kelas.materi.jejak.belum') ?> (<?= count($belum) ?>)</h2>
<?php if ($belum === []): ?>
    <div class="kartu"><p><?= lang('Kelas.materi.jejak.semuaSudah') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-jejak-belum>
            <thead><tr><th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th><th scope="col"><?= lang('Kelas.mhs.nama') ?></th></tr></thead>
            <tbody>
            <?php foreach ($belum as $id): ?>
                <tr><td class="ltr"><?= esc($orang[$id]['nomor_induk'] ?? '—') ?></td><td><?= esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang')) ?></td></tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>

<h2><?= lang('Kelas.materi.jejak.sudah') ?> (<?= count($sudah) ?>)</h2>
<?php if ($sudah === []): ?>
    <div class="kartu"><p><?= lang('Kelas.materi.jejak.belumAda') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-jejak-sudah>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th>
                <th scope="col"><?= lang('Kelas.mhs.nama') ?></th>
                <th scope="col"><?= lang('Kelas.materi.jejak.pertama') ?></th>
                <th scope="col"><?= lang('Kelas.materi.jejak.terakhir') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($sudah as $id): ?>
                <tr>
                    <td class="ltr"><?= esc($orang[$id]['nomor_induk'] ?? '—') ?></td>
                    <td><?= esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang')) ?></td>
                    <td class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($dibuka[$id]['pertama'])) ?></td>
                    <td class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($dibuka[$id]['terakhir'])) ?></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
