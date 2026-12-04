<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu KELOMPOK pada satu tugas kelompok, untuk staf kelasnya: anggota untuk tugas ini, semua
 * versi kiriman, nilai kelompok, penyesuaian nilai per anggota, perpanjangan. Variabel: $ctx, $g,
 * $kel (Tugas::kelompokTugas: id, nama, anggota, beku), $orang, $versi, $nilai (nilai kelompok),
 * $anggota (id => baris nilai anggota), $panjang, $keadaan, $isian, $bolehKelas, $maksMb, $galat.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Tugas;
use App\Libraries\Wib;
use Lokandita\Auth\Waktu;

$alamat = $ctx['dasar'] . '/tugas/' . (int) $g['id'];
$ini    = $alamat . '/kelompok/' . (int) $kel['id'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $alamat ?>#kiriman"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.tugas.kembaliTugas') ?></a></p>
<h1 dir="auto"><?= esc($kel['nama']) ?></h1>
<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.tugas.satu') ?></dt>
        <dd dir="auto"><?= esc($g['judul']) ?></dd>
        <dt class="redup"><?= lang('Kelas.tugas.tenggatBerlaku') ?></dt>
        <dd class="ltr" data-tenggat-berlaku><?= esc(Waktu::lokal($keadaan['tenggat_berlaku'])) ?></dd>
    </dl>
    <p class="redup" data-beku="<?= $kel['beku'] ? '1' : '0' ?>"><?= lang($kel['beku'] ? 'Kelas.tugas.anggotaBeku' : 'Kelas.tugas.anggotaSekarang') ?></p>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2 id="anggota"><?= lang('Kelas.kelompok.anggotaJudul') ?></h2>
<?php if ($kel['anggota'] === []): ?>
    <div class="kartu" data-kelompok-kosong><p><?= lang('Kelas.kelompok.grup.tanpaAnggota') ?></p></div>
<?php endif ?>
<?php foreach ($kel['anggota'] as $u): ?>
    <?php $a = $anggota[$u] ?? null; ?>
    <div class="kartu" data-anggota="<?= esc($u, 'attr') ?>">
        <p><span class="ltr redup"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></span> <strong><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></strong>
            <?php if ($a !== null): ?> · <span class="ltr" data-skor-anggota><?= esc(Tugas::tampilSkor($a['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span><?php endif ?>
            <?php if ($a !== null && (int) $a['disesuaikan'] === 1): ?> <span class="lencana keadaan-terjadwal" data-disesuaikan><?= lang('Kelas.tugas.penyesuaian.lencana') ?></span><?php endif ?></p>
        <?php if ($a !== null && (int) $a['disesuaikan'] === 1): ?><p dir="auto" data-alasan-penyesuaian><?= lang('Kelas.tugas.perpanjangan.alasan') ?>: <?= esc((string) $a['alasan_penyesuaian']) ?></p><?php endif ?>
        <?php if ($bolehKelas && $nilai !== null): ?>
            <form method="post" action="<?= $ini ?>/penyesuaian" class="flex flex-wrap items-end gap-2" data-form-penyesuaian>
                <?= csrf_field() ?>
                <input type="hidden" name="user" value="<?= esc($u, 'attr') ?>">
                <div class="min-w-0">
                    <label for="y-skor-<?= esc($u, 'attr') ?>"><?= lang('Kelas.tugas.penyesuaian.skor', [(int) $g['skor_maks']]) ?></label>
                    <input type="text" id="y-skor-<?= esc($u, 'attr') ?>" name="skor" inputmode="decimal" class="ltr" maxlength="8" value="<?= $a !== null && (int) $a['disesuaikan'] === 1 ? esc(Tugas::tampilSkor($a['skor']), 'attr') : '' ?>">
                </div>
                <div class="min-w-0">
                    <label for="y-alasan-<?= esc($u, 'attr') ?>"><?= lang('Kelas.tugas.perpanjangan.alasan') ?></label>
                    <input type="text" id="y-alasan-<?= esc($u, 'attr') ?>" name="alasan" maxlength="<?= Tugas::ALASAN_MAKS ?>" dir="auto" value="<?= esc((string) ($a['alasan_penyesuaian'] ?? ''), 'attr') ?>">
                </div>
                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.tugas.penyesuaian.simpan') ?></button>
            </form>
        <?php endif ?>
    </div>
<?php endforeach ?>
<?php if ($bolehKelas && $kel['anggota'] !== []): ?><p class="petunjuk"><?= lang($nilai === null ? 'Kelas.tugas.penyesuaian.belum' : 'Kelas.tugas.penyesuaian.info') ?></p><?php endif ?>

<h2><?= lang('Kelas.tugas.kirimanJudul') ?></h2>
<?php if ($versi === []): ?>
    <div class="kartu" data-belum-mengirim><p><?= lang('Kelas.tugas.belumMengirimKelompokStaf') ?></p></div>
<?php else: ?>
    <?= view('_kiriman_versi', ['versi' => $versi, 'alamatBerkas' => $ini . '/kiriman', 'staf' => true, 'orang' => $orang]) ?>
<?php endif ?>

<h2 id="nilai"><?= lang('Kelas.tugas.nilaiKelompok') ?></h2>
<?php if ($nilai !== null): ?>
    <div class="kartu" data-nilai-sekarang>
        <p><span class="text-xl font-bold ltr" data-skor><?= esc(Tugas::tampilSkor($nilai['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span></p>
        <p class="redup"><?= esc($orang[$nilai['dinilai_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($nilai['dinilai_pada'])) ?></span>
            <?php if ($nilai['versi_dinilai'] !== null): ?> · <?= lang('Kelas.tugas.dinilaiVersi', [(int) $nilai['versi_dinilai']]) ?><?php endif ?></p>
        <?php if ($versi !== [] && (int) $nilai['versi_dinilai'] !== (int) $versi[0]['versi']): ?><p class="teks-peringatan" data-versi-lama><?= lang('Kelas.tugas.versiLamaInfoKelompok') ?></p><?php endif ?>
        <?php if ($nilai['kunci'] !== null): ?>
            <p><?= lang('Kelas.tugas.berkasUmpanBalik') ?>: <a href="<?= $ini ?>/umpan-balik" dir="auto" class="break-all" data-berkas-umpan-balik><?= esc($nilai['nama_asli']) ?></a>
                <span class="redup ltr">(<?= esc(strtoupper((string) $nilai['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $nilai['byte'])) ?>)</span></p>
        <?php endif ?>
    </div>
<?php endif ?>
<?php if ($bolehKelas && $kel['anggota'] !== []): ?>
    <form method="post" action="<?= $ini ?>/nilai" class="kartu" enctype="multipart/form-data" data-form-nilai>
        <?= csrf_field() ?>
        <p><?= lang('Kelas.tugas.nilaiKelompokInfo') ?></p>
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
        <p><?= lang('Kelas.tugas.perpanjangan.belumKelompok') ?></p>
    <?php else: ?>
        <p><?= lang('Kelas.tugas.perpanjangan.sampai') ?> <strong class="ltr" data-perpanjangan-tenggat><?= esc(Waktu::lokal($panjang['tenggat'])) ?></strong></p>
        <p dir="auto"><?= lang('Kelas.tugas.perpanjangan.alasan') ?>: <?= esc($panjang['alasan']) ?></p>
        <p class="redup"><?= esc($orang[$panjang['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($panjang['dibuat_pada'])) ?></span></p>
    <?php endif ?>
</div>
<?php if ($bolehKelas): ?>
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
            <p class="petunjuk"><?= lang('Kelas.tugas.perpanjangan.infoKelompok') ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.tugas.perpanjangan.simpan') ?></button></div>
        </fieldset>
    </form>
<?php endif ?>
<?= $this->endSection() ?>
