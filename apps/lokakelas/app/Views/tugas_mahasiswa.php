<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu tugas untuk mahasiswa kelasnya. Variabel: $ctx, $g (sudah lolos syarat TERLIHAT), $html
 * (petunjuk), $keadaan (Tugas::keadaan untuk dirinya), $versi (kirimannya sendiri, terbaru dulu),
 * $nilai (Tugas::nilaiDirilis: null selama belum dirilis untuk kelasnya), $isian, $maksMb, $galat.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Tugas;
use Lokandita\Auth\Waktu;

$alamat = $ctx['dasar'] . '/tugas/' . (int) $g['id'];
$s      = $keadaan['keadaan'];
$boleh  = $s === 'tepat' || $s === 'terlambat';
$tipe   = Tugas::tipeBoleh($g);
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliKelas') ?></a></p>
<h1 dir="auto"><?= esc($g['judul']) ?></h1>
<p class="redup"><?= $g['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $g['pertemuan_nomor']]) ?></p>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.tugas.tenggat') ?></dt>
        <dd><span class="ltr font-bold" data-tenggat><?= esc(Waktu::lokal($keadaan['tenggat_berlaku'])) ?></span>
            <?php if ($keadaan['perpanjangan'] !== null): ?> <span class="lencana keadaan-terjadwal" data-perpanjangan><?= lang('Kelas.tugas.perpanjangan.milikAnda') ?></span><?php endif ?></dd>
        <?php if ($keadaan['batas_akhir'] !== null): ?>
            <dt class="redup"><?= lang('Kelas.tugas.waktu.akhir') ?></dt>
            <dd class="ltr" data-batas-akhir><?= esc(Waktu::lokal($keadaan['batas_akhir'])) ?></dd>
        <?php endif ?>
        <?= view('_tugas_rincian', ['g' => $g]) ?>
    </dl>
    <p data-keadaan="<?= $s ?>"<?= $s === 'terlambat' ? ' class="teks-peringatan"' : '' ?>><strong><?= lang('Kelas.tugas.keadaanKirim.' . $s) ?></strong></p>
    <p class="petunjuk"><?= lang('Kelas.tugas.jamServer') ?></p>
</div>

<?php if (trim((string) $g['petunjuk']) !== ''): ?>
    <h2><?= lang('Kelas.tugas.petunjuk') ?></h2>
    <article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-tugas-petunjuk><?= $html ?></article>
<?php endif ?>

<?php if ($nilai !== null): ?>
    <h2><?= lang('Kelas.tugas.nilai') ?></h2>
    <div class="kartu" data-nilai-saya>
        <p><span class="text-xl font-bold ltr" data-skor><?= esc(Tugas::tampilSkor($nilai['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span></p>
        <?php if (trim((string) $nilai['umpan_balik']) !== ''): ?>
            <p class="redup"><?= lang('Kelas.tugas.umpanBalik') ?></p>
            <p dir="auto" class="whitespace-pre-wrap wrap-anywhere" data-umpan-balik><?= esc($nilai['umpan_balik']) ?></p>
        <?php endif ?>
        <?php if ($nilai['kunci'] !== null): ?>
            <p><a href="<?= $alamat ?>/umpan-balik" dir="auto" class="break-all" data-berkas-umpan-balik><?= esc($nilai['nama_asli']) ?></a>
                <span class="redup ltr">(<?= esc(strtoupper((string) $nilai['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $nilai['byte'])) ?>)</span></p>
        <?php endif ?>
    </div>
<?php endif ?>

<?= view('_galat_form', ['galat' => $galat]) ?>
<?php if ($galat !== [] && $versi !== []): ?>
    <div class="kartu" data-kiriman-lama-berlaku><p><?= lang('Kelas.tugas.kirimanLamaBerlaku', [(int) $versi[0]['versi']]) ?></p></div>
<?php endif ?>

<?php if ($boleh): ?>
    <h2 id="kirim"><?= lang($versi === [] ? 'Kelas.tugas.kirim.judul' : 'Kelas.tugas.kirim.judulUlang') ?></h2>
    <form method="post" action="<?= $alamat ?>/kiriman" class="kartu" enctype="multipart/form-data" data-form-kirim>
        <?= csrf_field() ?>
        <?php if ($versi !== []): ?><p><?= lang('Kelas.tugas.kirim.ulangInfo') ?></p><?php endif ?>
        <?php if ($g['bentuk'] !== 'TEKS'): ?>
            <label for="k-berkas"><?= lang('Kelas.tugas.kirim.berkas', [(int) $g['maks_berkas']]) ?></label>
            <input type="file" id="k-berkas" name="berkas[]"<?= (int) $g['maks_berkas'] > 1 ? ' multiple' : '' ?>
                   data-maks-byte="<?= (int) $maksMb * 1024 * 1024 ?>" data-maks-jumlah="<?= (int) $g['maks_berkas'] ?>"
                   data-pesan="<?= esc(lang('Kelas.tugas.galat.terlaluBesar', [$maksMb]), 'attr') ?>"
                   data-pesan-jumlah="<?= esc(lang('Kelas.tugas.galat.terlaluBanyak', [(int) $g['maks_berkas']]), 'attr') ?>">
            <p class="teks-bahaya" role="alert" data-unggah-galat hidden></p>
            <p class="petunjuk"><?= lang('Kelas.tugas.kirim.berkasInfo', [strtoupper(implode(', ', $tipe)), $maksMb]) ?></p>
        <?php endif ?>
        <label for="k-tautan"><?= lang('Kelas.tugas.kirim.tautan') ?></label>
        <input type="text" id="k-tautan" name="tautan" inputmode="url" maxlength="<?= \App\Libraries\Materi::TAUTAN_MAKS ?>" class="ltr" placeholder="https://" value="<?= esc($isian['tautan'], 'attr') ?>">
        <p class="petunjuk"><?= lang('Kelas.tugas.kirim.tautanInfo') ?></p>
        <?php if ($g['bentuk'] !== 'BERKAS'): ?>
            <label for="k-teks"><?= lang('Kelas.tugas.kirim.teks') ?></label>
            <textarea id="k-teks" name="teks" rows="10" maxlength="<?= \App\Libraries\Markdown::MAKS ?>" dir="auto"<?= $g['bentuk'] === 'TEKS' ? ' required' : '' ?>><?= esc($isian['teks']) ?></textarea>
            <p class="petunjuk"><?= lang('Kelas.materi.teksPetunjuk') ?></p>
        <?php endif ?>
        <?php if ($s === 'terlambat'): ?><p class="teks-peringatan"><?= lang('Kelas.tugas.kirim.akanTerlambat') ?></p><?php endif ?>
        <div class="baris-tombol"><button type="submit" class="tombol" data-kirim><?= lang('Kelas.tugas.kirim.tombol') ?></button></div>
    </form>
<?php endif ?>

<h2 id="kiriman"><?= lang('Kelas.tugas.kirimanSaya') ?></h2>
<?php if ($versi === []): ?>
    <div class="kartu" data-belum-mengirim><p><?= lang('Kelas.tugas.belumMengirimSaya') ?></p></div>
<?php else: ?>
    <p class="redup"><?= lang('Kelas.tugas.versiInfo') ?></p>
    <?= view('_kiriman_versi', ['versi' => $versi, 'alamatBerkas' => $alamat . '/kiriman', 'staf' => false]) ?>
<?php endif ?>
<?= $this->endSection() ?>
