<?php
/**
 * Lencana status satu materi untuk staf. Variabel: $m (baris App\Libraries\Materi).
 * Terjadwal = TERBIT dengan waktu terbit yang belum tiba.
 */
?>
<?php if ($m['status'] === 'TERBIT' && (int) $m['terjadwal'] === 1): ?>
    <span class="lencana keadaan-terjadwal" data-status="TERJADWAL"><?= lang('Kelas.materi.status.TERJADWAL') ?> <span class="ltr"><?= esc(\Lokandita\Auth\Waktu::lokal($m['terbit_pada'])) ?></span></span>
<?php elseif ($m['status'] === 'TERBIT'): ?>
    <span class="lencana keadaan-buka" data-status="TERBIT"><?= lang('Kelas.materi.status.TERBIT') ?></span>
<?php else: ?>
    <span class="lencana" data-status="<?= esc($m['status'], 'attr') ?>"><?= lang('Kelas.materi.status.' . $m['status']) ?></span>
<?php endif ?>
