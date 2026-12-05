<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Rekap presensi SATU mahasiswa per pertemuan: untuk dirinya sendiri, atau untuk staf kelasnya.
 * Variabel: $ctx, $siapa (untuk staf: baris user_directory mahasiswa itu, atau null bila akunnya
 * tidak ditemukan; untuk mahasiswa selalu null), $pertemuan (Presensi::daftar), $rekap (satu
 * unsur Presensi::rekap), $ambang.
 */
use App\Libraries\Presensi;
use App\Libraries\Struktur;

$locale = service('request')->getLocale();
$tgl    = static fn (string $t): string => (new DateTimeImmutable($t))->format('d-m-Y');
$bawah  = Presensi::diBawah($rekap['hadir'], $ambang);
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?><?= $ctx['staf'] ? '/presensi' : '' ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($ctx['staf'] ? 'Kelas.presensi.kembali' : 'Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang($ctx['staf'] ? 'Kelas.presensi.judul' : 'Kelas.presensi.saya') ?> <span class="redup ltr"><?= esc($ctx['nama']) ?></span></h1>
<?php if ($ctx['staf']): ?>
    <p data-mahasiswa><span class="ltr redup"><?= esc($siapa['nomor_induk'] ?? '—') ?></span> <?= esc($siapa['nama'] ?? lang('Kelas.akunHilang')) ?></p>
<?php endif ?>

<div class="kartu" data-rekap-saya>
    <p>
        <strong><?= lang('Kelas.presensi.rekap.persen') ?>: <span class="ltr" data-persen><?= Presensi::tampilPersen($rekap['persen'], $locale) ?>%</span></strong>
        <?php if ($bawah): ?> <span class="lencana keadaan-tutup" data-di-bawah><?= lang('Kelas.presensi.rekap.diBawahAmbang', [(int) $ambang]) ?></span><?php endif ?>
    </p>
    <ul class="flex list-none flex-wrap gap-x-4 gap-y-1 ps-0">
        <?php foreach (Presensi::STATUS as $s): ?>
            <li><?= lang('Kelas.presensi.status.' . $s) ?>: <span class="ltr" data-jumlah="<?= $s ?>"><?= (int) $rekap['jumlah'][$s] ?></span></li>
        <?php endforeach ?>
    </ul>
    <p class="petunjuk"><?= lang('Kelas.presensi.rekap.info', [Struktur::JUMLAH]) ?> <?= $ambang === null ? '' : lang('Kelas.presensi.ambang.nilai', [(int) $ambang]) ?></p>
</div>

<h2><?= lang('Kelas.presensi.rekap.perPertemuan') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang($ctx['staf'] ? 'Kelas.siapkan.belumKelas' : 'Kelas.siapkan.belumMahasiswa') ?></p></div>
<?php else: ?>
    <div class="kartu">
        <ul class="grid list-none gap-2 ps-0" data-per-pertemuan>
            <?php foreach ($pertemuan as $p): ?>
                <?php $b = $rekap['per'][(int) $p['nomor']] ?? null; ?>
                <li data-pertemuan="<?= (int) $p['nomor'] ?>">
                    <?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?>
                    <?php if ($p['judul'] !== ''): ?><span class="redup" dir="auto"><?= esc($p['judul']) ?></span><?php endif ?>
                    <br>
                    <?php if ($b !== null): ?>
                        <?= view('_presensi_status', ['status' => $b['status']]) ?>
                        <span class="redup ltr"><?= $tgl((string) $b['tanggal']) ?></span>
                        <?php if ($b['kelas_lain']): ?> <span class="redup" data-kelas-lain>(<?= lang('Kelas.presensi.rekap.kelasLain') ?>)</span><?php endif ?>
                        <?php if ($b['keterangan'] !== ''): ?><br><span class="redup" dir="auto" data-keterangan><?= esc($b['keterangan']) ?></span><?php endif ?>
                    <?php elseif ($p['lembar_id'] !== null): ?>
                        <?= view('_presensi_status', ['status' => null]) ?>
                    <?php else: ?>
                        <span class="redup" data-belum-dibuka><?= lang('Kelas.presensi.belumDibuka') ?></span>
                    <?php endif ?>
                </li>
            <?php endforeach ?>
        </ul>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
