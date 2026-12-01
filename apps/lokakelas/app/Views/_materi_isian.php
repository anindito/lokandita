<?php
/**
 * Isian bersama form materi baru dan form sunting. Variabel: $jenis, $isian (judul, pertemuan,
 * tautan, teks), $pertemuan (Struktur::pertemuan), $awalan (awalan id elemen).
 */
?>
<label for="<?= $awalan ?>-judul"><?= lang('Kelas.materi.judulIsian') ?></label>
<input type="text" id="<?= $awalan ?>-judul" name="judul" maxlength="<?= \App\Libraries\Materi::JUDUL_MAKS ?>" required dir="auto" value="<?= esc($isian['judul'], 'attr') ?>">

<label for="<?= $awalan ?>-pertemuan"><?= lang('Kelas.materi.tempat') ?></label>
<select id="<?= $awalan ?>-pertemuan" name="pertemuan">
    <option value=""><?= lang('Kelas.materi.umum') ?></option>
    <?php foreach ($pertemuan as $p): ?>
        <option value="<?= (int) $p['nomor'] ?>"<?= (string) $isian['pertemuan'] === (string) $p['nomor'] ? ' selected' : '' ?>><?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?><?= $p['judul'] !== '' ? ' — ' . esc($p['judul']) : '' ?></option>
    <?php endforeach ?>
</select>

<?php if ($jenis === 'TAUTAN'): ?>
    <label for="<?= $awalan ?>-tautan"><?= lang('Kelas.materi.tautan') ?></label>
    <input type="text" id="<?= $awalan ?>-tautan" name="tautan" inputmode="url" maxlength="<?= \App\Libraries\Materi::TAUTAN_MAKS ?>" required class="ltr" placeholder="https://" value="<?= esc((string) $isian['tautan'], 'attr') ?>">
    <p class="petunjuk"><?= lang('Kelas.materi.tautanPetunjuk') ?></p>
<?php elseif ($jenis === 'TEKS'): ?>
    <label for="<?= $awalan ?>-teks"><?= lang('Kelas.materi.teks') ?></label>
    <textarea id="<?= $awalan ?>-teks" name="teks" rows="12" maxlength="<?= \App\Libraries\Markdown::MAKS ?>" required dir="auto"><?= esc((string) $isian['teks']) ?></textarea>
    <p class="petunjuk"><?= lang('Kelas.materi.teksPetunjuk') ?></p>
<?php endif ?>
