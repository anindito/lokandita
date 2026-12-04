<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Beranda mahasiswa: kelas tempat ia terdaftar AKTIF pada tahun akademik aktif.
 * Variabel: $kelas (Roster::kelasSaya), $pengumuman (id kelas => pengumuman yang belum dibaca),
 * $tugas (id kelas => tugas yang terbuka dan belum dikirim).
 */
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<h1><?= lang('Lokandita.halo', [esc($akses->identitas()->nama)]) ?></h1>

<h2><?= lang('Kelas.saya.judul') ?></h2>
<?php if ($kelas === []): ?>
    <div class="kartu" data-kelas-kosong><p><?= lang('Kelas.saya.kosong') ?></p></div>
<?php else: ?>
    <ul class="grid list-none gap-3 ps-0 sm:grid-cols-2" data-kelas-saya>
        <?php foreach ($kelas as $k): ?>
            <li class="kartu" data-kelas-id="<?= (int) $k['id'] ?>">
                <a class="font-bold" href="/kelas/<?= (int) $k['id'] ?>"><span class="ltr"><?= esc($k['matkul_kode']) ?></span> — <?= esc($k['matkul_nama']) ?></a>
                <p class="redup"><?= lang('Kelas.kelas.satu') ?> <?= esc($k['name']) ?></p>
                <?php $np = (int) ($pengumuman[(int) $k['id']] ?? 0); $nt = (int) ($tugas[(int) $k['id']] ?? 0); ?>
                <?php if ($np > 0 || $nt > 0): ?>
                    <p>
                        <?php if ($np > 0): ?><a class="lencana keadaan-buka" href="/kelas/<?= (int) $k['id'] ?>/pengumuman" data-lencana-kelas-pengumuman="<?= $np ?>"><?= lang('Kelas.pengumuman.baruJumlah', [$np]) ?></a><?php endif ?>
                        <?php if ($nt > 0): ?><a class="lencana" href="/kelas/<?= (int) $k['id'] ?>" data-lencana-kelas-tugas="<?= $nt ?>"><?= lang('Kelas.saya.tugasBelum', [$nt]) ?></a><?php endif ?>
                    </p>
                <?php endif ?>
            </li>
        <?php endforeach ?>
    </ul>
<?php endif ?>
<?= $this->endSection() ?>
