<?php
/**
 * Lencana pendaftaran sebuah set kelompok. Variabel: $set (baris App\Libraries\Kelompok::set).
 */
use Lokandita\Auth\Waktu;
?>
<?php if ((int) $set['terbuka'] === 1): ?>
    <span class="lencana keadaan-buka" data-pendaftaran="terbuka"><?= lang('Kelas.kelompok.status.terbuka') ?> <span class="ltr"><?= esc(Waktu::lokal($set['daftar_tutup_pada'])) ?></span></span>
<?php else: ?>
    <span class="lencana" data-pendaftaran="terkunci"><?= lang('Kelas.kelompok.status.terkunci') ?></span>
<?php endif ?>
