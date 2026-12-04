<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Menyalin isi mata kuliah dari tahun akademik sebelumnya (SPEC-LOKAKELAS.md §5.3): pilih tahun
 * asal, lihat apa yang akan disalin, lalu jalankan. Halaman GET ini tidak mengubah apa pun.
 * Variabel: $mt, $sumber (tahun yang bisa disalin), $dipilih (tahun asal), $pertemuan (milik
 * tahun asal), $disiapkan (tujuan sudah punya pertemuan), $berisi (tujuan sudah punya materi
 * atau tugas), $galat.
 */
$ini = '/mata-kuliah/' . (int) $mt['id'] . '/' . (int) $mt['tahun_id'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ini ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.salin.kembali') ?></a></p>
<h1><?= lang('Kelas.salin.judul') ?></h1>
<p><span class="ltr"><?= esc($mt['code']) ?></span> — <?= esc($mt['name']) ?> · <?= lang('Kelas.salin.ke', [esc($mt['tahun_label'])]) ?></p>

<?= view('_galat_form', ['galat' => $galat]) ?>

<?php if ($berisi): ?>
    <div class="kartu" data-salin-berisi><p><?= lang('Kelas.galat.berisi') ?></p></div>
<?php elseif ($sumber === []): ?>
    <div class="kartu" data-tanpa-sumber><p><?= lang('Kelas.siapkan.tanpaSumber') ?></p></div>
<?php else: ?>
    <form method="get" action="<?= $ini ?>/salin" class="kartu" data-pilih-sumber>
        <label for="s-dari"><?= lang('Kelas.salin.dari') ?></label>
        <select id="s-dari" name="dari">
            <?php foreach ($sumber as $t): ?>
                <option value="<?= (int) $t['id'] ?>"<?= (int) $t['id'] === (int) $dipilih['id'] ? ' selected' : '' ?>><?= esc($t['label']) ?></option>
            <?php endforeach ?>
        </select>
        <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.salin.lihat') ?></button></div>
    </form>

    <h2><?= lang('Kelas.salin.akanDisalin', [esc($dipilih['label'])]) ?></h2>
    <div class="tabel-wadah kartu">
        <table data-salin-pratinjau>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.pertemuan.nomor') ?></th>
                <th scope="col"><?= lang('Kelas.pertemuan.jenis') ?></th>
                <th scope="col"><?= lang('Kelas.pertemuan.judulIsian') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($pertemuan as $p): ?>
                <tr>
                    <th scope="row"><?= (int) $p['nomor'] ?></th>
                    <td><?= lang('Kelas.jenis.' . $p['jenis']) ?></td>
                    <td dir="auto"><?= $p['judul'] === '' ? '<span class="redup">—</span>' : esc($p['judul']) ?></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>

    <div class="kartu">
        <p data-salin-jumlah><?= lang('Kelas.salin.jumlah', [count($pertemuan)]) ?></p>
        <p data-salin-materi><?= lang('Kelas.salin.jumlahMateri', [count($materi)]) ?></p>
        <?php if ($materi !== []): ?>
            <ul>
                <?php foreach ($materi as $m): ?>
                    <li><span dir="auto"><?= esc($m['judul']) ?></span> <span class="redup">(<?= lang('Kelas.materi.jenisNama.' . $m['jenis']) ?>, <?= $m['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $m['pertemuan_nomor']]) ?>)</span></li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <p data-salin-tugas><?= lang('Kelas.salin.jumlahTugas', [count($tugas)]) ?></p>
        <?php if ($tugas !== []): ?>
            <ul>
                <?php foreach ($tugas as $g): ?>
                    <li><span dir="auto"><?= esc($g['judul']) ?></span> <span class="redup">(<?= lang('Kelas.tugas.bentukNama.' . $g['bentuk']) ?>, <?= $g['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $g['pertemuan_nomor']]) ?>)</span></li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <p><?= lang('Kelas.salin.tidakDisalin') ?></p>
        <?php if ($disiapkan): ?><p class="teks-peringatan" data-salin-timpa><strong><?= lang('Kelas.salin.timpa') ?></strong></p><?php endif ?>
        <form method="post" action="<?= $ini ?>/salin">
            <?= csrf_field() ?>
            <input type="hidden" name="dari" value="<?= (int) $dipilih['id'] ?>">
            <div class="baris-tombol">
                <button type="submit" class="tombol" data-salin-jalankan><?= lang('Kelas.salin.jalankan', [esc($dipilih['label'])]) ?></button>
                <a class="tombol tombol-sekunder" href="<?= $ini ?>"><?= lang('Kelas.batal') ?></a>
            </div>
        </form>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
