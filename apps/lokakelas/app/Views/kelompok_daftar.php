<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Set kelompok satu kelas. Variabel: $ctx, $set (Kelompok::daftarSet), $milik (untuk mahasiswa:
 * id set => nama kelompoknya sendiri), $nama (isian yang ditolak), $galat.
 */
use App\Libraries\Kelompok;
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang('Kelas.kelompok.judul') ?> <span class="redup ltr"><?= esc($ctx['nama']) ?></span></h1>
<p class="redup"><?= lang($ctx['staf'] ? 'Kelas.kelompok.infoStaf' : 'Kelas.kelompok.infoMahasiswa') ?></p>

<?= view('_galat_form', ['galat' => $galat]) ?>

<?php if ($set === []): ?>
    <div class="kartu" data-set-kosong><p><?= lang('Kelas.kelompok.kosong') ?></p></div>
<?php else: ?>
    <div class="kartu">
        <ul class="grid list-none gap-2 ps-0" data-set-daftar>
            <?php foreach ($set as $s): ?>
                <li data-set="<?= (int) $s['id'] ?>">
                    <a href="<?= $ctx['dasar'] ?>/kelompok/<?= (int) $s['id'] ?>" dir="auto"><?= esc($s['nama']) ?></a>
                    <?= view('_kelompok_status', ['set' => $s]) ?>
                    <br><span class="redup">
                        <?php if ($ctx['staf']): ?>
                            <?= lang('Kelas.kelompok.jumlahKelompok', [(int) $s['jumlah_kelompok']]) ?>
                        <?php elseif (isset($milik[(int) $s['id']])): ?>
                            <?= lang('Kelas.kelompok.milikAnda') ?>: <span dir="auto" data-kelompok-saya><?= esc($milik[(int) $s['id']]) ?></span>
                        <?php else: ?>
                            <span data-belum-berkelompok><?= lang('Kelas.kelompok.belumAnda') ?></span>
                        <?php endif ?>
                    </span>
                </li>
            <?php endforeach ?>
        </ul>
    </div>
<?php endif ?>

<?php if ($ctx['staf'] && $ctx['kelasAktif']): ?>
    <h2><?= lang('Kelas.kelompok.setBaru') ?></h2>
    <form method="post" action="<?= $ctx['dasar'] ?>/kelompok" class="kartu" data-form-set>
        <?= csrf_field() ?>
        <label for="s-nama"><?= lang('Kelas.kelompok.namaSet') ?></label>
        <input type="text" id="s-nama" name="nama" required maxlength="<?= Kelompok::NAMA_SET_MAKS ?>" dir="auto" value="<?= esc($nama, 'attr') ?>">
        <p class="petunjuk"><?= lang('Kelas.kelompok.namaSetInfo') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.kelompok.buatSet') ?></button></div>
    </form>
<?php endif ?>
<?= $this->endSection() ?>
