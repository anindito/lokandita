<?php
/**
 * Isian satu berkas lampiran. Variabel: $awalan, $maksMb, $wajib (bool).
 * /js/unggah.js memeriksa ukurannya SEBELUM dikirim (data-maks-byte); server tetap memeriksa
 * lagi di setiap lapisan (KONTRAK.md §10 "Upload limits").
 */
?>
<label for="<?= $awalan ?>-berkas"><?= lang('Kelas.pengumuman.lampiranIsian') ?></label>
<input type="file" id="<?= $awalan ?>-berkas" name="berkas"<?= $wajib ? ' required' : '' ?>
       data-maks-byte="<?= (int) $maksMb * 1024 * 1024 ?>" data-pesan="<?= esc(lang('Kelas.pengumuman.galat.terlaluBesar', [$maksMb]), 'attr') ?>">
<p class="teks-bahaya" role="alert" data-unggah-galat hidden></p>
<p class="petunjuk"><?= lang('Kelas.pengumuman.lampiranPetunjuk', [$maksMb]) ?></p>
