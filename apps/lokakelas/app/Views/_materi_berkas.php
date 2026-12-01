<?php
/**
 * Isian berkas (materi baru dan versi baru). Variabel: $awalan, $maksMb.
 * /js/unggah.js memeriksa ukurannya SEBELUM dikirim (data-maks-byte); server tetap memeriksa
 * lagi di setiap lapisan (KONTRAK.md §10 "Upload limits").
 */
?>
<label for="<?= $awalan ?>-berkas"><?= lang('Kelas.materi.berkas') ?></label>
<input type="file" id="<?= $awalan ?>-berkas" name="berkas" required
       data-maks-byte="<?= (int) $maksMb * 1024 * 1024 ?>" data-pesan="<?= esc(lang('Kelas.unggah.terlalu_besar', [$maksMb]), 'attr') ?>">
<p class="teks-bahaya" role="alert" data-unggah-galat hidden></p>
<p class="petunjuk"><?= lang('Kelas.materi.berkasPetunjuk', [$maksMb]) ?></p>
<p class="petunjuk"><?= lang('Kelas.materi.tanpaPindai') ?></p>
