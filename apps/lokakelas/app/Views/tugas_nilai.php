<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu mahasiswa pada satu tugas, untuk staf kelasnya: semua versi kiriman, nilai dan umpan balik,
 * perpanjangan. Variabel: $ctx, $g, $siapa (id, aktif), $orang, $versi, $nilai, $panjang
 * (perpanjangan terbaru), $keadaan (Tugas::keadaan untuk mahasiswa itu), $isian, $bolehKelas,
 * $maksMb, $galat.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Tugas;
use App\Libraries\Wib;
use Lokandita\Auth\Waktu;

$alamat = $ctx['dasar'] . '/tugas/' . (int) $g['id'];
$ini    = $alamat . '/mahasiswa/' . $siapa['id'];
$o      = $orang[$siapa['id']] ?? null;
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $alamat ?>#kiriman"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.tugas.kembaliTugas') ?></a></p>
<h1><?= esc($o['nama'] ?? lang('Kelas.akunHilang')) ?></h1>
<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.mhs.nomorInduk') ?></dt>
        <dd class="ltr"><?= esc($o['nomor_induk'] ?? '—') ?></dd>
        <dt class="redup"><?= lang('Kelas.tugas.satu') ?></dt>
        <dd dir="auto"><?= esc($g['judul']) ?></dd>
        <dt class="redup"><?= lang('Kelas.tugas.tenggatBerlaku') ?></dt>
        <dd class="ltr" data-tenggat-berlaku><?= esc(Waktu::lokal($keadaan['tenggat_berlaku'])) ?></dd>
    </dl>
    <?php if (! $siapa['aktif']): ?><p class="redup" data-mantan><?= lang('Kelas.tugas.mantanInfo') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.tugas.kirimanJudul') ?></h2>
<?php if ($versi === []): ?>
    <div class="kartu" data-belum-mengirim><p><?= lang('Kelas.tugas.belumMengirim') ?></p></div>
<?php else: ?>
    <?= view('_kiriman_versi', ['versi' => $versi, 'alamatBerkas' => $ini . '/kiriman', 'staf' => true]) ?>
<?php endif ?>

<h2 id="nilai"><?= lang('Kelas.tugas.nilai') ?></h2>
<?php if ($nilai !== null): ?>
    <div class="kartu" data-nilai-sekarang>
        <p><span class="text-xl font-bold ltr" data-skor><?= esc(Tugas::tampilSkor($nilai['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span></p>
        <p class="redup"><?= esc($orang[$nilai['dinilai_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($nilai['dinilai_pada'])) ?></span>
            <?php if ($nilai['versi_dinilai'] !== null): ?> · <?= lang('Kelas.tugas.dinilaiVersi', [(int) $nilai['versi_dinilai']]) ?><?php endif ?></p>
        <?php if ($versi !== [] && (int) $nilai['versi_dinilai'] !== (int) $versi[0]['versi']): ?><p class="teks-peringatan" data-versi-lama><?= lang('Kelas.tugas.versiLamaInfo') ?></p><?php endif ?>
        <?php if ($nilai['kunci'] !== null): ?>
            <p><?= lang('Kelas.tugas.berkasUmpanBalik') ?>: <a href="<?= $ini ?>/umpan-balik" dir="auto" class="break-all" data-berkas-umpan-balik><?= esc($nilai['nama_asli']) ?></a>
                <span class="redup ltr">(<?= esc(strtoupper((string) $nilai['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $nilai['byte'])) ?>)</span></p>
        <?php endif ?>
    </div>
<?php endif ?>
<?php if ($bolehKelas): ?>
    <form method="post" action="<?= $ini ?>/nilai" class="kartu" enctype="multipart/form-data" data-form-nilai>
        <?= csrf_field() ?>
        <label for="n-skor"><?= lang('Kelas.tugas.skor', [(int) $g['skor_maks']]) ?></label>
        <input type="text" id="n-skor" name="skor" inputmode="decimal" required class="ltr" maxlength="8" value="<?= esc($isian['skor'], 'attr') ?>">
        <label for="n-umpan"><?= lang('Kelas.tugas.umpanBalik') ?></label>
        <textarea id="n-umpan" name="umpan_balik" rows="6" maxlength="<?= Tugas::UMPAN_MAKS ?>" dir="auto"><?= esc($isian['umpan_balik']) ?></textarea>
        <label for="n-berkas"><?= lang('Kelas.tugas.berkasUmpanBalik') ?></label>
        <input type="file" id="n-berkas" name="berkas" data-maks-byte="<?= (int) $maksMb * 1024 * 1024 ?>" data-pesan="<?= esc(lang('Kelas.tugas.galat.terlaluBesar', [$maksMb]), 'attr') ?>">
        <p class="teks-bahaya" role="alert" data-unggah-galat hidden></p>
        <p class="petunjuk"><?= lang('Kelas.tugas.berkasUmpanBalikInfo', [$maksMb]) ?></p>
        <p class="petunjuk"><?= lang($g['dirilis_pada'] === null ? 'Kelas.tugas.nilaiBelumDirilis' : 'Kelas.tugas.nilaiSudahDirilis') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.tugas.simpanNilai') ?></button></div>
    </form>
<?php endif ?>

<h2 id="perpanjangan"><?= lang('Kelas.tugas.perpanjangan.judul') ?></h2>
<div class="kartu" data-perpanjangan>
    <?php if ($panjang === null): ?>
        <p><?= lang('Kelas.tugas.perpanjangan.belum') ?></p>
    <?php else: ?>
        <p><?= lang('Kelas.tugas.perpanjangan.sampai') ?> <strong class="ltr" data-perpanjangan-tenggat><?= esc(Waktu::lokal($panjang['tenggat'])) ?></strong></p>
        <p dir="auto"><?= lang('Kelas.tugas.perpanjangan.alasan') ?>: <?= esc($panjang['alasan']) ?></p>
        <p class="redup"><?= esc($orang[$panjang['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($panjang['dibuat_pada'])) ?></span></p>
    <?php endif ?>
</div>
<?php if ($bolehKelas && $siapa['aktif']): ?>
    <form method="post" action="<?= $ini ?>/perpanjangan" class="kartu" data-form-perpanjangan>
        <?= csrf_field() ?>
        <fieldset>
            <legend><?= lang('Kelas.tugas.perpanjangan.baru') ?></legend>
            <label for="x-tanggal"><?= lang('Kelas.jadwal.tanggal') ?></label>
            <input type="date" id="x-tanggal" name="tanggal" required value="<?= esc(Wib::dariUtc($panjang['tenggat'] ?? null, 'Y-m-d'), 'attr') ?>">
            <label for="x-jam"><?= lang('Kelas.materi.jadwal.jam') ?></label>
            <input type="time" id="x-jam" name="jam" required value="<?= esc(Wib::dariUtc($panjang['tenggat'] ?? null, 'H:i'), 'attr') ?>">
            <label for="x-alasan"><?= lang('Kelas.tugas.perpanjangan.alasan') ?></label>
            <input type="text" id="x-alasan" name="alasan" required maxlength="<?= Tugas::ALASAN_MAKS ?>" dir="auto">
            <p class="petunjuk"><?= lang('Kelas.tugas.perpanjangan.info') ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.tugas.perpanjangan.simpan') ?></button></div>
        </fieldset>
    </form>
<?php endif ?>
<?= $this->endSection() ?>
