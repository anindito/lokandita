<?php
/**
 * Isian bersama form tugas baru dan form sunting. Variabel: $isian (judul, petunjuk, pertemuan,
 * mode, bentuk, tipe_boleh, maks_berkas, skor_maks, terima_terlambat), $pertemuan (Struktur::pertemuan),
 * $awalan (awalan id elemen), $terkunci (bool: sudah ada kiriman — bentuk dan skala tidak bisa diubah).
 */
use App\Libraries\Berkas\Jenis;
use App\Libraries\Tugas;

$mati = $terkunci ? ' disabled' : '';
?>
<label for="<?= $awalan ?>-judul"><?= lang('Kelas.materi.judulIsian') ?></label>
<input type="text" id="<?= $awalan ?>-judul" name="judul" maxlength="<?= Tugas::JUDUL_MAKS ?>" required dir="auto" value="<?= esc($isian['judul'], 'attr') ?>">

<label for="<?= $awalan ?>-pertemuan"><?= lang('Kelas.materi.tempat') ?></label>
<select id="<?= $awalan ?>-pertemuan" name="pertemuan">
    <option value=""><?= lang('Kelas.materi.umum') ?></option>
    <?php foreach ($pertemuan as $p): ?>
        <option value="<?= (int) $p['nomor'] ?>"<?= (string) $isian['pertemuan'] === (string) $p['nomor'] ? ' selected' : '' ?>><?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?><?= $p['judul'] !== '' ? ' — ' . esc($p['judul']) : '' ?></option>
    <?php endforeach ?>
</select>

<label for="<?= $awalan ?>-petunjuk"><?= lang('Kelas.tugas.petunjuk') ?></label>
<textarea id="<?= $awalan ?>-petunjuk" name="petunjuk" rows="10" maxlength="<?= \App\Libraries\Markdown::MAKS ?>" dir="auto"><?= esc((string) $isian['petunjuk']) ?></textarea>
<p class="petunjuk"><?= lang('Kelas.tugas.petunjukInfo') ?></p>

<?php if ($terkunci): ?>
    <p class="petunjuk" data-terkunci><?= lang('Kelas.tugas.terkunci') ?></p>
    <?php // Isian yang dimatikan tidak ikut terkirim: nilainya dikirim lewat isian tersembunyi. ?>
    <input type="hidden" name="mode" value="<?= esc($isian['mode'], 'attr') ?>">
    <input type="hidden" name="bentuk" value="<?= esc($isian['bentuk'], 'attr') ?>">
    <?php foreach ($isian['tipe_boleh'] as $t): ?><input type="hidden" name="tipe_boleh[]" value="<?= esc($t, 'attr') ?>"><?php endforeach ?>
    <input type="hidden" name="maks_berkas" value="<?= esc($isian['maks_berkas'], 'attr') ?>">
    <input type="hidden" name="skor_maks" value="<?= esc($isian['skor_maks'], 'attr') ?>">
<?php endif ?>

<label for="<?= $awalan ?>-mode"><?= lang('Kelas.tugas.mode') ?></label>
<select id="<?= $awalan ?>-mode"<?= $terkunci ? '' : ' name="mode"' ?><?= $mati ?>>
    <?php foreach (Tugas::MODE as $m): ?>
        <option value="<?= $m ?>"<?= $isian['mode'] === $m ? ' selected' : '' ?>><?= lang('Kelas.tugas.modeNama.' . $m) ?></option>
    <?php endforeach ?>
</select>
<p class="petunjuk"><?= lang('Kelas.tugas.modeInfo') ?></p>

<label for="<?= $awalan ?>-bentuk"><?= lang('Kelas.tugas.bentuk') ?></label>
<select id="<?= $awalan ?>-bentuk"<?= $terkunci ? '' : ' name="bentuk"' ?><?= $mati ?>>
    <?php foreach (Tugas::BENTUK as $b): ?>
        <option value="<?= $b ?>"<?= $isian['bentuk'] === $b ? ' selected' : '' ?>><?= lang('Kelas.tugas.bentukNama.' . $b) ?></option>
    <?php endforeach ?>
</select>

<fieldset>
    <legend><?= lang('Kelas.tugas.tipeBoleh') ?></legend>
    <?php foreach (array_keys(Jenis::TIPE) as $t): ?>
        <label class="inline-flex items-center gap-1 me-3">
            <input type="checkbox"<?= $terkunci ? '' : ' name="tipe_boleh[]"' ?> value="<?= $t ?>"<?= in_array($t, $isian['tipe_boleh'], true) ? ' checked' : '' ?><?= $mati ?>>
            <span class="ltr"><?= strtoupper($t) ?></span>
        </label>
    <?php endforeach ?>
    <p class="petunjuk"><?= lang('Kelas.tugas.tipeBolehInfo') ?></p>
</fieldset>

<label for="<?= $awalan ?>-maks-berkas"><?= lang('Kelas.tugas.maksBerkas') ?></label>
<select id="<?= $awalan ?>-maks-berkas"<?= $terkunci ? '' : ' name="maks_berkas"' ?><?= $mati ?>>
    <?php for ($i = 1; $i <= Tugas::BERKAS_MAKS; $i++): ?>
        <option value="<?= $i ?>"<?= (string) $isian['maks_berkas'] === (string) $i ? ' selected' : '' ?>><?= $i ?></option>
    <?php endfor ?>
</select>

<label for="<?= $awalan ?>-skor-maks"><?= lang('Kelas.tugas.skorMaks') ?></label>
<input type="number" id="<?= $awalan ?>-skor-maks"<?= $terkunci ? '' : ' name="skor_maks"' ?> min="1" max="<?= Tugas::SKOR_MAKS ?>" step="1" required class="ltr" value="<?= esc($isian['skor_maks'], 'attr') ?>"<?= $mati ?>>

<label class="inline-flex items-center gap-1">
    <input type="checkbox" name="terima_terlambat" value="1"<?= $isian['terima_terlambat'] ? ' checked' : '' ?>>
    <span><?= lang('Kelas.tugas.terimaTerlambat') ?></span>
</label>
<p class="petunjuk"><?= lang('Kelas.tugas.terimaTerlambatInfo') ?></p>
