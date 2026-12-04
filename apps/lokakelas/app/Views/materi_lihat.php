<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu materi untuk staf: isi, versi berkas, jejak akses, dan — bila boleh — status, jadwal,
 * sunting dan ganti berkas. Variabel: $ctx, $m, $versi, $jejak (per kelas: id, nama, dibuka,
 * dari), $bolehUbah, $isian, $pertemuan, $html, $maksMb, $orang, $galat.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Wib;
use Lokandita\Auth\Waktu;

$alamat    = $ctx['dasar'] . '/materi/' . (int) $m['id'];
$terjadwal = $m['status'] === 'TERBIT' && (int) $m['terjadwal'] === 1;
$tombol    = static fn (string $tindakan, string $kelas = 'tombol-sekunder'): string => '<form method="post" action="' . $alamat . '/status" class="inline">' . csrf_field()
    . '<input type="hidden" name="tindakan" value="' . $tindakan . '"><button type="submit" class="tombol ' . $kelas . '" data-tindakan="' . $tindakan . '">' . lang('Kelas.materi.tindakan.' . $tindakan) . '</button></form>';
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($ctx['kelas'] === null ? 'Kelas.kelas.kembali' : 'Kelas.materi.kembaliKelas') ?></a></p>
<h1><span dir="auto"><?= esc($m['judul']) ?></span> <?= view('_materi_status', ['m' => $m]) ?></h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.materi.jenis') ?></dt>
        <dd><?= lang('Kelas.materi.jenisNama.' . $m['jenis']) ?></dd>
        <dt class="redup"><?= lang('Kelas.materi.tingkat') ?></dt>
        <dd data-tingkat><?= lang('Kelas.materi.tingkatNama.' . ($m['class_id'] === null ? 'matkul' : 'kelas')) ?></dd>
        <dt class="redup"><?= lang('Kelas.materi.tempat') ?></dt>
        <dd><?= $m['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $m['pertemuan_nomor']]) ?></dd>
        <dt class="redup"><?= lang('Kelas.materi.dibuat') ?></dt>
        <dd><?= esc($orang[$m['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($m['dibuat_pada'])) ?></span></dd>
        <?php if ($m['status'] === 'TERBIT'): ?>
            <dt class="redup"><?= lang('Kelas.materi.terbitPada') ?></dt>
            <dd class="ltr" data-terbit-pada><?= esc(Waktu::lokal($m['terbit_pada'])) ?></dd>
        <?php endif ?>
    </dl>
    <?php if (! $bolehUbah): ?><p class="redup" data-hanya-baca><?= lang('Kelas.materi.hanyaBaca') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.materi.isi') ?></h2>
<?php if ($m['jenis'] === 'TEKS'): ?>
    <article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-materi-teks><?= $html ?></article>
<?php elseif ($m['jenis'] === 'TAUTAN'): ?>
    <div class="kartu"><p><a href="<?= esc((string) $m['tautan'], 'attr') ?>" target="_blank" rel="noopener noreferrer" class="ltr break-all" data-tautan><?= esc((string) $m['tautan']) ?></a></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-versi>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.materi.versi.nomor') ?></th>
                <th scope="col"><?= lang('Kelas.materi.berkas') ?></th>
                <th scope="col"><?= lang('Kelas.materi.versi.ukuran') ?></th>
                <th scope="col"><?= lang('Kelas.materi.versi.oleh') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($versi as $i => $v): ?>
                <tr data-versi-nomor="<?= (int) $v['versi'] ?>">
                    <th scope="row"><?= (int) $v['versi'] ?><?php if ($i === 0): ?> <span class="lencana keadaan-buka"><?= lang('Kelas.materi.versi.terbaru') ?></span><?php endif ?></th>
                    <td><a href="<?= $alamat ?>/versi/<?= (int) $v['versi'] ?>/berkas" target="_blank" rel="noopener noreferrer" dir="auto" class="break-all"><?= esc($v['nama_asli']) ?></a></td>
                    <td class="ltr"><?= esc(strtoupper((string) $v['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $v['byte'])) ?></td>
                    <td><?= esc($orang[$v['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($v['dibuat_pada'])) ?></span></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
    <p class="petunjuk"><?= lang('Kelas.materi.versi.info') ?></p>
<?php endif ?>

<h2><?= lang('Kelas.materi.jejak.judul') ?></h2>
<div class="kartu" data-jejak>
    <?php if ($jejak === []): ?>
        <p><?= lang('Kelas.kelas.kosongMatkul') ?></p>
    <?php else: ?>
        <ul class="grid list-none gap-1 ps-0">
            <?php foreach ($jejak as $j): ?>
                <li data-jejak-kelas="<?= (int) $j['id'] ?>">
                    <a href="/kelas/<?= (int) $j['id'] ?>/materi/<?= (int) $m['id'] ?>/jejak"><span class="ltr"><?= esc($j['nama']) ?></span>: <?= lang('Kelas.materi.jejak.xDariY', [(int) $j['dibuka'], (int) $j['dari']]) ?></a>
                </li>
            <?php endforeach ?>
        </ul>
    <?php endif ?>
    <p class="petunjuk"><?= lang('Kelas.materi.jejak.info') ?></p>
</div>

<?php if ($bolehUbah): ?>
    <h2><?= lang('Kelas.materi.statusJudul') ?></h2>
    <div class="kartu" data-kelola-status>
        <p><?= lang('Kelas.materi.statusInfo.' . ($terjadwal ? 'TERJADWAL' : $m['status'])) ?></p>
        <div class="baris-tombol">
            <?php if ($m['status'] === 'DRAF' || $terjadwal): ?><?= $tombol('terbitkan', '') ?><?php endif ?>
            <?php if ($m['status'] === 'TERBIT'): ?><?= $tombol('tarik') ?><?php endif ?>
            <?php if ($m['status'] !== 'ARSIP'): ?><?= $tombol('arsipkan', 'tombol-bahaya') ?><?php endif ?>
            <?php if ($m['status'] === 'ARSIP'): ?><?= $tombol('pulihkan') ?><?php endif ?>
        </div>
        <?php if ($m['status'] === 'DRAF' || $terjadwal): ?>
            <form method="post" action="<?= $alamat ?>/status" data-form-jadwal>
                <?= csrf_field() ?>
                <input type="hidden" name="tindakan" value="jadwalkan">
                <fieldset>
                    <legend><?= lang('Kelas.materi.jadwal.' . ($terjadwal ? 'ubah' : 'baru')) ?></legend>
                    <label for="j-tanggal"><?= lang('Kelas.jadwal.tanggal') ?></label>
                    <input type="date" id="j-tanggal" name="tanggal" required value="<?= esc($terjadwal ? Wib::dariUtc($m['terbit_pada'], 'Y-m-d') : '', 'attr') ?>">
                    <label for="j-jam"><?= lang('Kelas.materi.jadwal.jam') ?></label>
                    <input type="time" id="j-jam" name="jam" required value="<?= esc($terjadwal ? Wib::dariUtc($m['terbit_pada'], 'H:i') : '', 'attr') ?>">
                    <p class="petunjuk"><?= lang('Kelas.materi.jadwal.info') ?></p>
                    <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder" data-tindakan="jadwalkan"><?= lang('Kelas.materi.tindakan.jadwalkan') ?></button></div>
                </fieldset>
            </form>
        <?php endif ?>
    </div>

    <?php if ($m['status'] !== 'ARSIP'): ?>
        <h2><?= lang('Kelas.materi.sunting') ?></h2>
        <form method="post" action="<?= $alamat ?>" class="kartu" data-form-sunting>
            <?= csrf_field() ?>
            <?= view('_materi_isian', ['jenis' => $m['jenis'], 'isian' => $isian, 'pertemuan' => $pertemuan, 'awalan' => 's']) ?>
            <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button></div>
        </form>

        <?php if ($m['jenis'] === 'BERKAS'): ?>
            <h2><?= lang('Kelas.materi.versi.ganti') ?></h2>
            <form method="post" action="<?= $alamat ?>/versi" class="kartu" enctype="multipart/form-data" data-form-versi>
                <?= csrf_field() ?>
                <p><?= lang('Kelas.materi.versi.gantiInfo') ?></p>
                <?= view('_materi_berkas', ['awalan' => 'v', 'maksMb' => $maksMb]) ?>
                <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.materi.versi.unggah') ?></button></div>
            </form>
        <?php endif ?>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
