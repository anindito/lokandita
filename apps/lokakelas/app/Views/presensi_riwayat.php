<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Riwayat satu lembar presensi untuk staf kelasnya: setiap perubahan, terbaru lebih dulu.
 * Variabel: $ctx, $l (Presensi::lembar), $riwayat (Presensi::riwayat), $orang.
 */
use App\Libraries\Wib;

$nama = static fn (string $u): string => esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang'));
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/presensi/<?= (int) $l['nomor'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.presensi.riwayat.kembali') ?></a></p>
<h1><?= lang('Kelas.presensi.riwayat.judul') ?> <span class="redup"><?= lang('Kelas.pertemuan.ke', [(int) $l['nomor']]) ?> · <span class="ltr"><?= esc($ctx['nama']) ?></span></span></h1>
<p class="redup"><?= lang('Kelas.presensi.riwayat.info') ?></p>

<?php if ($riwayat === []): ?>
    <div class="kartu" data-riwayat-kosong><p><?= lang('Kelas.presensi.riwayat.kosong') ?></p></div>
<?php else: ?>
    <div class="kartu">
        <ul class="grid list-none gap-3 ps-0" data-riwayat>
            <?php foreach ($riwayat as $r): ?>
                <li data-riwayat-baris="<?= esc($r['user_id'], 'attr') ?>">
                    <span class="ltr redup"><?= esc($orang[$r['user_id']]['nomor_induk'] ?? '—') ?></span> <?= $nama((string) $r['user_id']) ?>:
                    <?= view('_presensi_status', ['status' => $r['status_lama']]) ?>
                    <span aria-hidden="true">→</span><span class="sr-only"><?= lang('Kelas.presensi.riwayat.menjadi') ?></span>
                    <?= view('_presensi_status', ['status' => $r['status_baru']]) ?>
                    <?php if ((int) $r['setelah_batas'] === 1): ?> <span class="lencana keadaan-tutup" data-setelah-batas><?= lang('Kelas.presensi.riwayat.setelahBatas') ?></span><?php endif ?>
                    <?php if ($r['keterangan_lama'] !== $r['keterangan_baru']): ?>
                        <br><span class="redup"><?= lang('Kelas.presensi.lembar.keterangan') ?>:</span>
                        <span dir="auto">“<?= esc($r['keterangan_lama']) ?>”</span> <span aria-hidden="true">→</span> <span dir="auto">“<?= esc($r['keterangan_baru']) ?>”</span>
                    <?php endif ?>
                    <br><span class="redup"><?= lang('Kelas.presensi.riwayat.oleh', [$nama((string) $r['oleh'])]) ?> · <span class="ltr"><?= Wib::dariUtc($r['pada'], 'd-m-Y H:i') ?> WIB</span></span>
                </li>
            <?php endforeach ?>
        </ul>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
