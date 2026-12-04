<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu set kelompok untuk MAHASISWA kelasnya. Variabel: $ctx, $set, $grup (yang boleh ia lihat:
 * id, nama, jumlah, milik, ketua — kelompok lain hanya selama pendaftaran terbuka, tanpa nama
 * anggota), $milik (id kelompoknya atau null), $teman (id anggota kelompoknya), $orang (HANYA
 * anggota kelompoknya), $saya, $bolehKelas, $galat, $pesan.
 */
use App\Libraries\Kelompok;

$ini     = $ctx['dasar'] . '/kelompok/' . (int) $set['id'];
$terbuka = (int) $set['terbuka'] === 1 && $bolehKelas;
$maks    = $set['ukuran_maks'] === null ? null : (int) $set['ukuran_maks'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/kelompok"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.kelompok.kembali') ?></a></p>
<h1><span dir="auto"><?= esc($set['nama']) ?></span> <?= view('_kelompok_status', ['set' => $set]) ?></h1>
<div class="kartu">
    <p data-keadaan-set="<?= $terbuka ? 'terbuka' : 'terkunci' ?>"><?= lang($terbuka ? 'Kelas.kelompok.mhs.terbukaInfo' : 'Kelas.kelompok.mhs.terkunciInfo') ?></p>
    <?php if ($terbuka && $set['ukuran_min'] !== null): ?><p class="redup"><?= lang('Kelas.kelompok.mhs.min', [(int) $set['ukuran_min']]) ?></p><?php endif ?>
    <?php if ($terbuka && $maks !== null): ?><p class="redup"><?= lang('Kelas.kelompok.mhs.maks', [$maks]) ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.kelompok.milikAnda') ?></h2>
<?php if ($milik === null): ?>
    <div class="kartu" data-belum-berkelompok><p><?= lang($terbuka ? 'Kelas.kelompok.belumAnda' : 'Kelas.kelompok.mhs.belumTerkunci') ?></p></div>
<?php else: ?>
    <?php foreach ($grup as $g): ?>
        <?php if (! $g['milik']) { continue; } ?>
        <div class="kartu" data-kelompok-saya="<?= (int) $g['id'] ?>">
            <p class="font-bold" dir="auto" data-nama-kelompok><?= esc($g['nama']) ?></p>
            <ul data-teman>
                <?php foreach ($teman as $u): ?>
                    <li><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?>
                        <?php if ($g['ketua'] === $u): ?> <span class="lencana keadaan-buka" data-ketua><?= lang('Kelas.kelompok.grup.ketua') ?></span><?php endif ?></li>
                <?php endforeach ?>
            </ul>
            <?php if ($terbuka): ?>
                <form method="post" action="<?= $ini ?>/ketua" class="flex flex-wrap items-end gap-2" data-form-ketua>
                    <?= csrf_field() ?>
                    <div class="min-w-0">
                        <label for="m-ketua"><?= lang('Kelas.kelompok.grup.ketua') ?></label>
                        <select id="m-ketua" name="user">
                            <option value=""><?= lang('Kelas.kelompok.mhs.tanpaKetua') ?></option>
                            <?php foreach ($teman as $u): ?>
                                <option value="<?= esc($u, 'attr') ?>"<?= $g['ketua'] === $u ? ' selected' : '' ?>><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></option>
                            <?php endforeach ?>
                        </select>
                    </div>
                    <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.mhs.pilihKetua') ?></button>
                </form>
                <form method="post" action="<?= $ini ?>/keluar" data-form-keluar>
                    <?= csrf_field() ?>
                    <div class="baris-tombol"><button type="submit" class="tombol tombol-bahaya"><?= lang('Kelas.kelompok.mhs.keluar') ?></button></div>
                </form>
            <?php endif ?>
        </div>
    <?php endforeach ?>
<?php endif ?>

<?php if ($terbuka): ?>
    <h2><?= lang('Kelas.kelompok.mhs.kelompokLain') ?></h2>
    <div class="kartu" data-kelompok-lain>
        <?php $lain = array_filter($grup, static fn (array $g): bool => ! $g['milik']); ?>
        <?php if ($lain === []): ?>
            <p><?= lang('Kelas.kelompok.mhs.belumAdaLain') ?></p>
        <?php else: ?>
            <ul class="grid list-none gap-2 ps-0">
                <?php foreach ($lain as $g): ?>
                    <?php $penuh = $maks !== null && $g['jumlah'] >= $maks; ?>
                    <li data-kelompok="<?= (int) $g['id'] ?>">
                        <span dir="auto"><?= esc($g['nama']) ?></span>
                        <span class="redup">(<?= lang('Kelas.kelompok.grup.anggota', [(int) $g['jumlah']]) ?>)</span>
                        <?php if ($penuh): ?>
                            <span class="lencana" data-penuh><?= lang('Kelas.kelompok.mhs.penuh') ?></span>
                        <?php elseif ($milik === null): ?>
                            <form method="post" action="<?= $ini ?>/gabung" class="inline">
                                <?= csrf_field() ?>
                                <input type="hidden" name="grup" value="<?= (int) $g['id'] ?>">
                                <button type="submit" class="tombol tombol-sekunder" data-gabung><?= lang('Kelas.kelompok.mhs.gabung') ?></button>
                            </form>
                        <?php endif ?>
                    </li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <p class="petunjuk"><?= lang('Kelas.kelompok.mhs.lainInfo') ?></p>
    </div>

    <?php if ($milik === null): ?>
        <h2><?= lang('Kelas.kelompok.mhs.buatJudul') ?></h2>
        <form method="post" action="<?= $ini ?>/buat" class="kartu" data-form-buat>
            <?= csrf_field() ?>
            <label for="m-nama"><?= lang('Kelas.kelompok.grup.nama') ?></label>
            <input type="text" id="m-nama" name="nama" required maxlength="<?= Kelompok::NAMA_MAKS ?>" dir="auto">
            <p class="petunjuk"><?= lang('Kelas.kelompok.mhs.buatInfo') ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.kelompok.mhs.buat') ?></button></div>
        </form>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
