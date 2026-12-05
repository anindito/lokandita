<?php
/**
 * Lencana satu status presensi. Variabel: $status ('HADIR' … 'ALPA', atau null = belum diisi).
 */
$warna = ['HADIR' => 'keadaan-buka', 'TERLAMBAT' => 'keadaan-terjadwal', 'IZIN' => 'keadaan-terjadwal', 'SAKIT' => 'keadaan-terjadwal', 'ALPA' => 'keadaan-tutup'];
?>
<?php if ($status === null): ?>
    <span class="redup" data-status=""><?= lang('Kelas.presensi.belumDiisi') ?></span>
<?php else: ?>
    <span class="lencana <?= $warna[$status] ?>" data-status="<?= esc($status, 'attr') ?>"><?= lang('Kelas.presensi.status.' . $status) ?></span>
<?php endif ?>
