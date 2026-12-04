<?php
/**
 * Lencana status satu tugas untuk staf. Variabel: $g (baris App\Libraries\Tugas), $diKelas (bool:
 * baris itu membawa waktu satu kelas). Tugas yang terbit baru terbuka bagi sebuah kelas bila
 * kelas itu sudah diberi waktu buka dan waktu itu sudah tiba.
 */
?>
<?php if ($g['status'] !== 'TERBIT'): ?>
    <span class="lencana" data-status="<?= esc($g['status'], 'attr') ?>"><?= lang('Kelas.materi.status.' . $g['status']) ?></span>
<?php elseif (! $diKelas): ?>
    <span class="lencana keadaan-buka" data-status="TERBIT"><?= lang('Kelas.materi.status.TERBIT') ?></span>
<?php elseif ($g['buka_pada'] === null): ?>
    <span class="lencana keadaan-terjadwal" data-status="TANPA_WAKTU"><?= lang('Kelas.tugas.status.TANPA_WAKTU') ?></span>
<?php elseif ($g['mode'] === 'KELOMPOK' && $g['set_kelompok_id'] === null): ?>
    <span class="lencana keadaan-terjadwal" data-status="TANPA_SET"><?= lang('Kelas.tugas.status.TANPA_SET') ?></span>
<?php elseif ((int) $g['belum_buka'] === 1): ?>
    <span class="lencana keadaan-terjadwal" data-status="BELUM_BUKA"><?= lang('Kelas.tugas.status.BELUM_BUKA') ?> <span class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($g['buka_pada'])) ?></span></span>
<?php else: ?>
    <span class="lencana keadaan-buka" data-status="TERBUKA"><?= lang('Kelas.tugas.status.TERBUKA') ?></span>
<?php endif ?>
