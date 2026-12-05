<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('kepala') ?><script src="/js/presensi.js?v=<?= esc(substr((string) getenv('LOKANDITA_COMMIT'), 0, 12)) ?>" defer></script><?= $this->endSection() ?>
<?= $this->section('isi') ?>
<?php
/**
 * Lembar presensi satu pertemuan satu kelas, untuk staf — dibuat untuk ponsel: satu baris per
 * mahasiswa, sasaran sentuh besar, tanpa gulir mendatar pada 360 px, tersimpan per perubahan
 * (public/js/presensi.js; tanpa skrip tiap baris tetap punya tombol Simpan).
 *
 * Variabel: $ctx, $l (Presensi::lembar; lembar_id null = belum dibuka), $urut (id mahasiswa menurut
 * nomor induk: yang aktif sekarang dan yang punya baris di lembar ini), $orang, $aktif (id =>
 * true), $baris (id => baris presensi), $penuh (pengampu atau superadmin), $bolehIsi, $dalamBatas,
 * $tanggal (isian tanggal), $galat, $pesan.
 */
use App\Libraries\Presensi;
use App\Libraries\Wib;

$ini  = $ctx['dasar'] . '/presensi/' . (int) $l['nomor'];
$tgl  = static fn (string $t): string => (new DateTimeImmutable($t))->format('d-m-Y');
$buka = $l['lembar_id'] !== null;
// Sasaran sentuh: lima pilihan dalam satu baris, tinggi 2,75rem. Di bawah 640 px tampil singkatannya.
$pilih = 'flex min-h-11 cursor-pointer items-center justify-center rounded-lg border border-garis px-1 text-center text-sm '
    . 'has-[:checked]:border-2 has-[:checked]:font-bold has-[:focus-visible]:outline-2 has-[:disabled]:cursor-default has-[:disabled]:opacity-70 ';
$warna = [
    'HADIR'     => 'has-[:checked]:border-hijau has-[:checked]:bg-hijau/15',
    'TERLAMBAT' => 'has-[:checked]:border-emas has-[:checked]:bg-emas/15',
    'IZIN'      => 'has-[:checked]:border-emas has-[:checked]:bg-emas/15',
    'SAKIT'     => 'has-[:checked]:border-emas has-[:checked]:bg-emas/15',
    'ALPA'      => 'has-[:checked]:border-bahaya has-[:checked]:bg-bahaya/15',
];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/presensi"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.presensi.kembali') ?></a></p>
<h1><?= lang('Kelas.presensi.lembar.judul', [(int) $l['nomor']]) ?> <span class="redup ltr"><?= esc($ctx['nama']) ?></span></h1>
<?php if ($l['judul'] !== ''): ?><p class="redup" dir="auto"><?= esc($l['judul']) ?></p><?php endif ?>
<?php if (! $ctx['kelasAktif']): ?><div class="kartu"><p class="redup" data-hanya-baca><?= lang('Kelas.tolak.hanyaBaca') ?></p></div><?php endif ?>

<?= view('_galat_form', ['galat' => $galat]) ?>

<?php if (! $buka): ?>
    <div class="kartu" data-lembar-belum>
        <p><strong><?= lang('Kelas.presensi.belumDibuka') ?></strong></p>
        <?php if ($ctx['kelasAktif']): ?>
            <p><?= lang('Kelas.presensi.lembar.bukaInfo', [count($aktif)]) ?></p>
            <form method="post" action="<?= $ini ?>" data-form-buka>
                <?= csrf_field() ?>
                <label for="l-tanggal"><?= lang('Kelas.presensi.lembar.tanggal') ?></label>
                <input type="date" id="l-tanggal" name="tanggal" required class="ltr" max="<?= Presensi::hariIni() ?>" value="<?= esc($tanggal, 'attr') ?>">
                <p class="petunjuk"><?= lang($penuh ? 'Kelas.presensi.lembar.tanggalInfoPenuh' : 'Kelas.presensi.lembar.tanggalInfo', [Presensi::JENDELA_HARI]) ?></p>
                <div class="baris-tombol"><button type="submit" class="tombol" data-buka-lembar><?= lang('Kelas.presensi.lembar.buka') ?></button></div>
            </form>
        <?php endif ?>
    </div>
<?php else: ?>
    <div class="kartu" data-lembar-info>
        <p>
            <?= lang('Kelas.presensi.lembar.tanggal') ?>: <strong class="ltr" data-tanggal><?= $tgl((string) $l['tanggal']) ?></strong>
            · <span class="redup"><?= lang('Kelas.presensi.lembar.dibukaOleh', [esc($orang[$l['dibuka_oleh']]['nama'] ?? lang('Kelas.akunHilang'))]) ?>, <span class="ltr"><?= Wib::dariUtc($l['dibuka_pada'], 'd-m-Y H:i') ?> WIB</span></span>
        </p>
        <p class="redup" data-batas="<?= $dalamBatas ? 'dalam' : 'lewat' ?>">
            <?php if ($dalamBatas): ?>
                <?= lang('Kelas.presensi.lembar.batasDalam', [$tgl(Presensi::batasPengajar((string) $l['tanggal']))]) ?>
            <?php else: ?>
                <?= lang($penuh ? 'Kelas.presensi.lembar.batasLewatPenuh' : 'Kelas.presensi.lembar.batasLewat', [$tgl(Presensi::batasPengajar((string) $l['tanggal']))]) ?>
            <?php endif ?>
        </p>
        <div class="baris-tombol">
            <?php if ($bolehIsi): ?>
                <form method="post" action="<?= $ini ?>/semua-hadir" class="inline" data-form-semua>
                    <?= csrf_field() ?>
                    <button type="submit" class="tombol" data-semua-hadir><?= lang('Kelas.presensi.lembar.semuaHadir') ?></button>
                </form>
            <?php endif ?>
            <a class="tombol tombol-sekunder" href="<?= $ini ?>/riwayat" data-ke-riwayat><?= lang('Kelas.presensi.riwayat.judul') ?></a>
        </div>
        <?php if ($bolehIsi): ?><p class="petunjuk"><?= lang('Kelas.presensi.lembar.semuaHadirInfo') ?></p><?php endif ?>
    </div>

    <p class="redup sm:hidden" data-singkatan>
        <?php foreach (Presensi::STATUS as $s): ?><span class="whitespace-nowrap"><strong><?= lang('Kelas.presensi.singkat.' . $s) ?></strong> = <?= lang('Kelas.presensi.status.' . $s) ?></span> <?php endforeach ?>
    </p>

    <?php if ($urut === []): ?>
        <div class="kartu"><p><?= lang('Kelas.kelas.tanpaMahasiswa') ?></p></div>
    <?php endif ?>
    <ul class="grid list-none gap-2 ps-0" data-lembar
        data-teks-menyimpan="<?= esc(lang('Kelas.presensi.keadaan.menyimpan'), 'attr') ?>"
        data-teks-tersimpan="<?= esc(lang('Kelas.presensi.keadaan.tersimpan'), 'attr') ?>"
        data-teks-gagal="<?= esc(lang('Kelas.presensi.keadaan.gagal'), 'attr') ?>">
        <?php foreach ($urut as $u): ?>
            <?php $b = $baris[$u] ?? null; $status = $b['status'] ?? null; ?>
            <li class="kartu" id="m-<?= esc($u, 'attr') ?>" data-baris="<?= esc($u, 'attr') ?>" data-status-sekarang="<?= esc((string) $status, 'attr') ?>">
                <form method="post" action="<?= $ini ?>/mahasiswa/<?= esc($u, 'attr') ?>" data-form-presensi>
                    <?= csrf_field() ?>
                    <p class="m-0">
                        <span class="ltr redup"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></span>
                        <strong data-nama><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></strong>
                        <?php if (! isset($aktif[$u])): ?> <span class="lencana" data-tidak-aktif><?= lang('Kelas.presensi.tidakDiKelas') ?></span><?php endif ?>
                        <?php if ($b === null): ?> <span class="lencana" data-masuk-kemudian><?= lang('Kelas.presensi.lembar.masukKemudian') ?></span><?php endif ?>
                        <span class="redup text-sm" role="status" data-keadaan><?= $status === null ? lang('Kelas.presensi.belumDiisi') : '' ?></span>
                    </p>
                    <fieldset class="m-0 mt-2 grid grid-cols-5 gap-1 border-0 p-0"<?= $bolehIsi ? '' : ' disabled' ?>>
                        <legend class="sr-only"><?= lang('Kelas.presensi.lembar.statusUntuk', [esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang'))]) ?></legend>
                        <?php foreach (Presensi::STATUS as $s): ?>
                            <label class="<?= $pilih . $warna[$s] ?>" data-pilih="<?= $s ?>" title="<?= esc(lang('Kelas.presensi.status.' . $s), 'attr') ?>">
                                <input type="radio" class="sr-only" name="status" value="<?= $s ?>" required<?= $status === $s ? ' checked' : '' ?>>
                                <span class="sm:hidden" aria-hidden="true"><?= lang('Kelas.presensi.singkat.' . $s) ?></span>
                                <span class="sr-only sm:not-sr-only"><?= lang('Kelas.presensi.status.' . $s) ?></span>
                            </label>
                        <?php endforeach ?>
                    </fieldset>
                    <?php if ($bolehIsi): ?>
                        <div class="mt-2 flex flex-wrap items-end gap-2">
                            <div class="min-w-0 flex-1">
                                <label class="sr-only" for="k-<?= esc($u, 'attr') ?>"><?= lang('Kelas.presensi.lembar.keteranganUntuk', [esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang'))]) ?></label>
                                <input type="text" id="k-<?= esc($u, 'attr') ?>" name="keterangan" maxlength="<?= Presensi::KETERANGAN_MAKS ?>" dir="auto" class="w-full" placeholder="<?= esc(lang('Kelas.presensi.lembar.keterangan'), 'attr') ?>" value="<?= esc((string) ($b['keterangan'] ?? ''), 'attr') ?>">
                            </div>
                            <button type="submit" class="tombol tombol-sekunder" data-simpan><?= lang('Kelas.simpan') ?></button>
                        </div>
                    <?php elseif (($b['keterangan'] ?? '') !== ''): ?>
                        <p class="redup m-0 mt-2" dir="auto" data-keterangan><?= esc($b['keterangan']) ?></p>
                    <?php endif ?>
                </form>
            </li>
        <?php endforeach ?>
    </ul>
    <?php if ($bolehIsi): ?><p class="petunjuk"><?= lang('Kelas.presensi.lembar.sakitInfo') ?></p><?php endif ?>

    <?php if ($penuh && $ctx['kelasAktif']): ?>
        <h2><?= lang('Kelas.presensi.lembar.ubahTanggal') ?></h2>
        <form method="post" action="<?= $ini ?>/tanggal" class="kartu" data-form-tanggal>
            <?= csrf_field() ?>
            <label for="l-tanggal"><?= lang('Kelas.presensi.lembar.tanggal') ?></label>
            <input type="date" id="l-tanggal" name="tanggal" required class="ltr" max="<?= Presensi::hariIni() ?>" value="<?= esc($tanggal, 'attr') ?>">
            <p class="petunjuk"><?= lang('Kelas.presensi.lembar.ubahTanggalInfo', [Presensi::JENDELA_HARI]) ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.presensi.lembar.simpanTanggal') ?></button></div>
        </form>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
