<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/unggah.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu pengumuman untuk staf: isi, lampiran, siapa yang sudah membaca, dan — bila boleh — status,
 * jadwal, sematan, sunting dan lampiran. Variabel: $ctx, $n, $lampiran (termasuk yang dilepas),
 * $baca (per kelas: id, nama, dibaca, dari), $bolehUbah, $isian, $pertemuan, $html, $maksMb,
 * $orang, $galat.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Pengumuman;
use App\Libraries\Wib;
use Lokandita\Auth\Waktu;

$alamat    = $ctx['dasar'] . '/pengumuman/' . (int) $n['id'];
$terjadwal = $n['status'] === 'TERBIT' && (int) $n['terjadwal'] === 1;
$semat     = (int) $n['disematkan'] === 1;
$terpasang = (int) $n['jumlah_lampiran'];
$tombol    = static fn (string $tindakan, string $kelas = 'tombol-sekunder'): string => '<form method="post" action="' . $alamat . '/status" class="inline">' . csrf_field()
    . '<input type="hidden" name="tindakan" value="' . $tindakan . '"><button type="submit" class="tombol ' . $kelas . '" data-tindakan="' . $tindakan . '">' . lang('Kelas.pengumuman.tindakan.' . $tindakan) . '</button></form>';
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/pengumuman"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.pengumuman.kembaliDaftar') ?></a></p>
<h1>
    <span dir="auto"><?= esc($n['judul']) ?></span> <?= view('_pengumuman_status', ['n' => $n]) ?>
    <?php if ($semat): ?><span class="lencana" data-disematkan><?= lang('Kelas.pengumuman.disematkan') ?></span><?php endif ?>
</h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.pengumuman.sasaran') ?></dt>
        <dd data-sasaran><?= view('_pengumuman_sasaran', ['n' => $n]) ?></dd>
        <dt class="redup"><?= lang('Kelas.materi.dibuat') ?></dt>
        <dd><?= esc($orang[$n['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($n['dibuat_pada'])) ?></span></dd>
        <?php if ($n['status'] === 'TERBIT'): ?>
            <dt class="redup"><?= lang('Kelas.materi.terbitPada') ?></dt>
            <dd class="ltr" data-terbit-pada><?= esc(Waktu::lokal($n['terbit_pada'])) ?></dd>
        <?php endif ?>
        <?php if ($n['disunting_pada'] !== null): ?>
            <dt class="redup"><?= lang('Kelas.pengumuman.diubahPada') ?></dt>
            <dd class="ltr" data-diubah><?= esc(Waktu::lokal($n['disunting_pada'])) ?></dd>
        <?php endif ?>
    </dl>
    <?php if (! $bolehUbah): ?><p class="redup" data-hanya-baca><?= lang('Kelas.pengumuman.hanyaBaca') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.pengumuman.isi') ?></h2>
<article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-pengumuman-isi><?= $html ?></article>

<h2><?= lang('Kelas.pengumuman.lampiran') ?></h2>
<?php if ($lampiran === []): ?>
    <div class="kartu" data-lampiran-kosong><p><?= lang('Kelas.pengumuman.lampiranKosong') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-lampiran>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.materi.berkas') ?></th>
                <th scope="col"><?= lang('Kelas.materi.versi.ukuran') ?></th>
                <th scope="col"><?= lang('Kelas.materi.versi.oleh') ?></th>
                <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($lampiran as $l): ?>
                <tr data-lampiran-nomor="<?= (int) $l['nomor'] ?>">
                    <td><a href="<?= $alamat ?>/lampiran/<?= (int) $l['nomor'] ?>" target="_blank" rel="noopener noreferrer" dir="auto" class="break-all"><?= esc($l['nama_asli']) ?></a></td>
                    <td class="ltr"><?= esc(strtoupper((string) $l['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $l['byte'])) ?></td>
                    <td><?= esc($orang[$l['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($l['dibuat_pada'])) ?></span></td>
                    <td>
                        <?php if ($l['dilepas_pada'] !== null): ?>
                            <span class="lencana" data-dilepas><?= lang('Kelas.pengumuman.lampiranDilepas') ?></span>
                        <?php elseif ($bolehUbah): ?>
                            <form method="post" action="<?= $alamat ?>/lampiran/<?= (int) $l['nomor'] ?>/lepas" class="inline">
                                <?= csrf_field() ?>
                                <button type="submit" class="tombol tombol-sekunder tombol-kecil" data-lepas-lampiran><?= lang('Kelas.pengumuman.lampiranLepas') ?></button>
                            </form>
                        <?php endif ?>
                    </td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
    <p class="petunjuk"><?= lang('Kelas.pengumuman.lampiranLepasInfo') ?></p>
<?php endif ?>

<h2><?= lang('Kelas.pengumuman.pembaca.judul') ?></h2>
<div class="kartu" data-pembaca>
    <?php if ($baca === []): ?>
        <p><?= lang('Kelas.kelas.kosongMatkul') ?></p>
    <?php else: ?>
        <ul class="grid list-none gap-1 ps-0">
            <?php foreach ($baca as $b): ?>
                <li data-pembaca-kelas="<?= (int) $b['id'] ?>">
                    <a href="/kelas/<?= (int) $b['id'] ?>/pengumuman/<?= (int) $n['id'] ?>/pembaca"><span class="ltr"><?= esc($b['nama']) ?></span>: <?= lang('Kelas.materi.jejak.xDariY', [(int) $b['dibaca'], (int) $b['dari']]) ?></a>
                </li>
            <?php endforeach ?>
        </ul>
    <?php endif ?>
    <p class="petunjuk"><?= lang('Kelas.pengumuman.pembaca.info') ?></p>
</div>

<?php if ($bolehUbah): ?>
    <h2><?= lang('Kelas.materi.statusJudul') ?></h2>
    <div class="kartu" data-kelola-status>
        <p><?= lang('Kelas.pengumuman.statusInfo.' . ($terjadwal ? 'TERJADWAL' : $n['status'])) ?></p>
        <div class="baris-tombol">
            <?php if ($n['status'] === 'DRAF' || $terjadwal): ?><?= $tombol('terbitkan', '') ?><?php endif ?>
            <?php if ($n['status'] === 'TERBIT'): ?><?= $tombol('tarik') ?><?php endif ?>
            <?php if ($n['status'] !== 'ARSIP'): ?><?= $tombol($semat ? 'lepas_semat' : 'sematkan') ?><?php endif ?>
            <?php if ($n['status'] !== 'ARSIP'): ?><?= $tombol('arsipkan', 'tombol-bahaya') ?><?php endif ?>
            <?php if ($n['status'] === 'ARSIP'): ?><?= $tombol('pulihkan') ?><?php endif ?>
        </div>
        <?php if ($n['status'] !== 'ARSIP'): ?><p class="petunjuk"><?= lang('Kelas.pengumuman.sematInfo', [Pengumuman::SEMAT_MAKS]) ?></p><?php endif ?>
        <?php if ($n['status'] === 'DRAF' || $terjadwal): ?>
            <form method="post" action="<?= $alamat ?>/status" data-form-jadwal>
                <?= csrf_field() ?>
                <input type="hidden" name="tindakan" value="jadwalkan">
                <fieldset>
                    <legend><?= lang('Kelas.materi.jadwal.' . ($terjadwal ? 'ubah' : 'baru')) ?></legend>
                    <label for="j-tanggal"><?= lang('Kelas.jadwal.tanggal') ?></label>
                    <input type="date" id="j-tanggal" name="tanggal" required value="<?= esc($terjadwal ? Wib::dariUtc($n['terbit_pada'], 'Y-m-d') : '', 'attr') ?>">
                    <label for="j-jam"><?= lang('Kelas.materi.jadwal.jam') ?></label>
                    <input type="time" id="j-jam" name="jam" required value="<?= esc($terjadwal ? Wib::dariUtc($n['terbit_pada'], 'H:i') : '', 'attr') ?>">
                    <p class="petunjuk"><?= lang('Kelas.pengumuman.jadwalInfo') ?></p>
                    <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder" data-tindakan="jadwalkan"><?= lang('Kelas.materi.tindakan.jadwalkan') ?></button></div>
                </fieldset>
            </form>
        <?php endif ?>
    </div>

    <h2><?= lang('Kelas.materi.sunting') ?></h2>
    <form method="post" action="<?= $alamat ?>" class="kartu" data-form-sunting>
        <?= csrf_field() ?>
        <?= view('_pengumuman_isian', ['isian' => $isian, 'pertemuan' => $pertemuan, 'diKelas' => $n['class_id'] !== null, 'awalan' => 's']) ?>
        <p class="petunjuk"><?= lang('Kelas.pengumuman.suntingInfo') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button></div>
    </form>

    <?php if ($n['status'] !== 'ARSIP' && $terpasang < Pengumuman::LAMPIRAN_MAKS): ?>
        <h2><?= lang('Kelas.pengumuman.lampiranTambah') ?></h2>
        <form method="post" action="<?= $alamat ?>/lampiran" class="kartu" enctype="multipart/form-data" data-form-lampiran>
            <?= csrf_field() ?>
            <?= view('_pengumuman_berkas', ['awalan' => 'l', 'maksMb' => $maksMb, 'wajib' => true]) ?>
            <p class="petunjuk"><?= lang('Kelas.pengumuman.lampiranSisa', [$terpasang, Pengumuman::LAMPIRAN_MAKS]) ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.pengumuman.lampiranUnggah') ?></button></div>
        </form>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
