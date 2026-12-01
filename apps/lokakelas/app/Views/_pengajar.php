<?php
/**
 * Nama-nama pengajar sebuah kelas. Variabel: $daftar (list id), $orang (direktori, dikunci id).
 */
$nama = [];
foreach ($daftar as $id) {
    $nama[] = esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang'));
}
?>
<?php if ($nama === []): ?>
    <span class="lencana lencana-suspended"><?= lang('Kelas.kelas.tanpaPengajar') ?></span>
<?php else: ?>
    <?= implode(', ', $nama) ?>
<?php endif ?>
