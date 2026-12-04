<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Pengumuman satu kelas untuk mahasiswanya: yang disematkan lebih dulu, lalu yang terbaru. Hanya
 * judul yang tampil di sini; isinya ada di halaman pengumuman itu, dan membukanya itulah yang
 * dicatat sebagai "dibaca". Daftar, bukan tabel: dipakai di ponsel.
 * Variabel: $ctx, $daftar (Pengumuman::daftar dengan syarat TERLIHAT), $orang, $dibaca
 * (id pengumuman => true bila sudah dibacanya).
 */
use Lokandita\Auth\Waktu;
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang('Kelas.pengumuman.judul') ?></h1>
<p class="redup"><span class="ltr"><?= esc($ctx['nama']) ?></span></p>

<?php if ($daftar === []): ?>
    <div class="kartu" data-pengumuman-kosong><p><?= lang('Kelas.pengumuman.kosongMahasiswa') ?></p></div>
<?php else: ?>
    <ul class="grid list-none gap-3 ps-0" data-pengumuman-saya>
        <?php foreach ($daftar as $n): ?>
            <li class="kartu" data-pengumuman-id="<?= (int) $n['id'] ?>">
                <p class="font-bold">
                    <a href="<?= $ctx['dasar'] ?>/pengumuman/<?= (int) $n['id'] ?>" dir="auto"><?= esc($n['judul']) ?></a>
                    <?php if ((int) $n['disematkan'] === 1): ?><span class="lencana" data-disematkan><?= lang('Kelas.pengumuman.disematkan') ?></span><?php endif ?>
                    <?php if (! isset($dibaca[(int) $n['id']])): ?><span class="lencana keadaan-buka" data-belum-dibaca><?= lang('Kelas.pengumuman.baruTanda') ?></span><?php endif ?>
                </p>
                <p class="redup">
                    <?= esc($orang[$n['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($n['terbit_pada'])) ?></span>
                    <?php if ($n['pertemuan_nomor'] !== null): ?> · <?= lang('Kelas.pertemuan.ke', [(int) $n['pertemuan_nomor']]) ?><?php endif ?>
                    <?php if ((int) $n['jumlah_lampiran'] > 0): ?> · <?= lang('Kelas.pengumuman.lampiranJumlah', [(int) $n['jumlah_lampiran']]) ?><?php endif ?>
                </p>
            </li>
        <?php endforeach ?>
    </ul>
<?php endif ?>
<?= $this->endSection() ?>
