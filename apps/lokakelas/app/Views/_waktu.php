<?php
/**
 * Waktu satu pertemuan untuk dibaca: "30-11-2026, 08:00–09:40 WIB", lalu ruangnya.
 * Variabel: $p (baris Struktur::jadwalKelas). Disimpan UTC, ditampilkan Asia/Jakarta.
 */
$wib = new DateTimeZone('Asia/Jakarta');
?>
<?php if ($p['mulai'] === null): ?>
    <span class="redup" data-belum-dijadwalkan><?= lang('Kelas.jadwal.belum') ?></span>
<?php else: ?>
    <?php
    $m = (new DateTimeImmutable($p['mulai'], new DateTimeZone('UTC')))->setTimezone($wib);
    $s = (new DateTimeImmutable($p['selesai'], new DateTimeZone('UTC')))->setTimezone($wib);
    ?>
    <span class="ltr" data-waktu><?= $m->format('d-m-Y') ?>, <?= $m->format('H:i') ?>–<?= $s->format('H:i') ?> WIB</span>
<?php endif ?>
<?php if (($p['ruang'] ?? '') !== ''): ?> · <span dir="auto" data-ruang><?= lang('Kelas.jadwal.diRuang', [esc($p['ruang'])]) ?></span><?php endif ?>
