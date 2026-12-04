<?php
/**
 * Lencana status satu pengumuman untuk staf. Variabel: $n (baris App\Libraries\Pengumuman).
 * Terjadwal = TERBIT dengan waktu terbit yang belum tiba.
 */
?>
<?php if ($n['status'] === 'TERBIT' && (int) $n['terjadwal'] === 1): ?>
    <span class="lencana keadaan-terjadwal" data-status="TERJADWAL"><?= lang('Kelas.pengumuman.status.TERJADWAL') ?> <span class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($n['terbit_pada'])) ?></span></span>
<?php elseif ($n['status'] === 'TERBIT'): ?>
    <span class="lencana keadaan-buka" data-status="TERBIT"><?= lang('Kelas.pengumuman.status.TERBIT') ?></span>
<?php else: ?>
    <span class="lencana" data-status="<?= esc($n['status'], 'attr') ?>"><?= lang('Kelas.pengumuman.status.' . $n['status']) ?></span>
<?php endif ?>
