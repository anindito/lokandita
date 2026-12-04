<?php
/**
 * Isian bersama form pengumuman baru dan form sunting. Variabel: $isian (judul, isi, pertemuan),
 * $pertemuan (Struktur::pertemuan), $diKelas (bool: pengumuman kelas boleh menunjuk satu
 * pertemuan), $awalan (awalan id elemen).
 */
?>
<label for="<?= $awalan ?>-judul"><?= lang('Kelas.pengumuman.judulIsian') ?></label>
<input type="text" id="<?= $awalan ?>-judul" name="judul" maxlength="<?= \App\Libraries\Pengumuman::JUDUL_MAKS ?>" required dir="auto" value="<?= esc($isian['judul'], 'attr') ?>">

<?php if ($diKelas): ?>
    <label for="<?= $awalan ?>-pertemuan"><?= lang('Kelas.pengumuman.sasaran') ?></label>
    <select id="<?= $awalan ?>-pertemuan" name="pertemuan">
        <option value=""><?= lang('Kelas.pengumuman.sasaranNama.kelas') ?></option>
        <?php foreach ($pertemuan as $p): ?>
            <option value="<?= (int) $p['nomor'] ?>"<?= (string) $isian['pertemuan'] === (string) $p['nomor'] ? ' selected' : '' ?>><?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?><?= $p['judul'] !== '' ? ' — ' . esc($p['judul']) : '' ?></option>
        <?php endforeach ?>
    </select>
    <p class="petunjuk"><?= lang('Kelas.pengumuman.sasaranPetunjuk') ?></p>
<?php endif ?>

<label for="<?= $awalan ?>-isi"><?= lang('Kelas.pengumuman.isi') ?></label>
<textarea id="<?= $awalan ?>-isi" name="isi" rows="10" maxlength="<?= \App\Libraries\Markdown::MAKS ?>" required dir="auto"><?= esc($isian['isi']) ?></textarea>
<p class="petunjuk"><?= lang('Kelas.materi.teksPetunjuk') ?></p>
