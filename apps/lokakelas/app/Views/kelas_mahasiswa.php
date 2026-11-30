<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu kelas untuk mahasiswanya: pertemuan 1–16 dengan tanggal kelasnya. Tidak memuat daftar
 * mahasiswa lain. Dipakai di ponsel: daftar, bukan tabel, sehingga tidak ada gulir ke samping.
 * Variabel: $kelas (Roster::kelasMahasiswa), $pengajar, $orang, $pertemuan (Struktur::jadwalKelas).
 */
?>
<?= view('_nav', ['akses' => $akses]) ?>
<p><a href="/beranda"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.nav.kembaliBeranda') ?></a></p>
<h1><span class="ltr"><?= esc($kelas['matkul_kode']) ?></span> — <?= esc($kelas['matkul_nama']) ?></h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.kelas.satu') ?></dt>
        <dd><?= esc($kelas['name']) ?></dd>
        <dt class="redup"><?= lang('Kelas.tahun.satu') ?></dt>
        <dd><?= esc($kelas['tahun_label']) ?></dd>
        <dt class="redup"><?= lang('Kelas.kelas.pengajar') ?></dt>
        <dd><?= view('_pengajar', ['daftar' => $pengajar, 'orang' => $orang]) ?></dd>
    </dl>
</div>

<h2><?= lang('Kelas.pertemuan.judul') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang('Kelas.siapkan.belumMahasiswa') ?></p></div>
<?php else: ?>
    <ol class="grid list-none gap-3 ps-0" data-pertemuan-saya>
        <?php foreach ($pertemuan as $p): ?>
            <li class="kartu" data-nomor="<?= (int) $p['nomor'] ?>">
                <p class="font-bold">
                    <?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?>
                    <?php if ($p['jenis'] !== 'BIASA'): ?><span class="lencana"><?= lang('Kelas.jenis.' . $p['jenis']) ?></span><?php endif ?>
                </p>
                <?php if ($p['judul'] !== ''): ?><p dir="auto"><?= esc($p['judul']) ?></p><?php endif ?>
                <p><?= view('_waktu', ['p' => $p]) ?></p>
            </li>
        <?php endforeach ?>
    </ol>
<?php endif ?>
<?= $this->endSection() ?>
