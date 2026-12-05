<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Presensi satu kelas untuk STAF: ke-16 lembar dan rekap kelas.
 * Variabel: $ctx, $pertemuan (Presensi::daftar), $urut (id mahasiswa menurut nomor induk: yang
 * aktif dan yang pernah tercatat di kelas ini), $orang, $aktif (id => true), $rekap
 * (Presensi::rekap), $ambang (persen atau null), $penuh (pengampu atau superadmin).
 */
use App\Libraries\Presensi;
use App\Libraries\Struktur;

$ini    = $ctx['dasar'] . '/presensi';
$locale = service('request')->getLocale();
$tgl    = static fn (string $t): string => (new DateTimeImmutable($t))->format('d-m-Y');
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.materi.kembaliKelas') ?></a></p>
<h1><?= lang('Kelas.presensi.judul') ?> <span class="redup ltr"><?= esc($ctx['nama']) ?></span></h1>
<p class="redup"><?= lang('Kelas.presensi.infoStaf') ?></p>
<?php if (! $ctx['kelasAktif']): ?><div class="kartu"><p class="redup" data-hanya-baca><?= lang('Kelas.tolak.hanyaBaca') ?></p></div><?php endif ?>

<h2><?= lang('Kelas.presensi.lembar.daftar') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang('Kelas.siapkan.belumKelas') ?></p></div>
<?php else: ?>
    <div class="kartu">
        <ul class="grid list-none gap-2 ps-0" data-lembar-daftar>
            <?php foreach ($pertemuan as $p): ?>
                <li data-lembar="<?= (int) $p['nomor'] ?>">
                    <a href="<?= $ini ?>/<?= (int) $p['nomor'] ?>"><?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?></a>
                    <?php if ($p['jenis'] !== 'BIASA'): ?><span class="lencana"><?= lang('Kelas.jenis.' . $p['jenis']) ?></span><?php endif ?>
                    <?php if ($p['judul'] !== ''): ?><span dir="auto"><?= esc($p['judul']) ?></span><?php endif ?>
                    <br><span class="redup">
                        <?php if ($p['lembar_id'] === null): ?>
                            <span data-belum-dibuka><?= lang('Kelas.presensi.belumDibuka') ?></span>
                        <?php else: ?>
                            <span class="ltr" data-tanggal><?= $tgl((string) $p['tanggal']) ?></span> · <span data-terisi><?= lang('Kelas.presensi.lembar.terisi', [(int) $p['terisi'], (int) $p['baris']]) ?></span>
                        <?php endif ?>
                    </span>
                </li>
            <?php endforeach ?>
        </ul>
    </div>
<?php endif ?>

<h2 id="rekap"><?= lang('Kelas.presensi.rekap.judul') ?></h2>
<p class="redup" data-ambang><?= lang('Kelas.presensi.rekap.info', [Struktur::JUMLAH]) ?> <?= $ambang === null ? lang('Kelas.presensi.ambang.belum') : lang('Kelas.presensi.ambang.nilai', [(int) $ambang]) ?></p>
<?php if ($urut === []): ?>
    <div class="kartu"><p><?= lang('Kelas.kelas.tanpaMahasiswa') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-rekap>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th>
                <th scope="col"><?= lang('Kelas.mhs.nama') ?></th>
                <?php foreach (Presensi::STATUS as $s): ?><th scope="col"><?= lang('Kelas.presensi.status.' . $s) ?></th><?php endforeach ?>
                <th scope="col"><?= lang('Kelas.presensi.rekap.persen') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($urut as $u): ?>
                <?php $r = $rekap[$u]; $bawah = Presensi::diBawah($r['hadir'], $ambang); ?>
                <tr data-mhs="<?= esc($u, 'attr') ?>">
                    <td class="ltr"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></td>
                    <td>
                        <a href="<?= $ini ?>/mahasiswa/<?= esc($u, 'attr') ?>"><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></a>
                        <?php if (! isset($aktif[$u])): ?> <span class="lencana" data-tidak-aktif><?= lang('Kelas.presensi.tidakDiKelas') ?></span><?php endif ?>
                    </td>
                    <?php foreach (Presensi::STATUS as $s): ?><td class="ltr" data-jumlah="<?= $s ?>"><?= (int) $r['jumlah'][$s] ?></td><?php endforeach ?>
                    <td>
                        <span class="ltr" data-persen><?= Presensi::tampilPersen($r['persen'], $locale) ?>%</span>
                        <?php if ($bawah): ?> <span class="lencana keadaan-tutup" data-di-bawah><?= lang('Kelas.presensi.rekap.diBawah') ?></span><?php endif ?>
                    </td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
    <div class="baris-tombol">
        <form method="post" action="<?= $ini ?>/csv" class="inline" data-form-csv>
            <?= csrf_field() ?>
            <label class="sr-only" for="e-pemisah"><?= lang('Kelas.tugas.ekspor.pemisah') ?></label>
            <select id="e-pemisah" name="pemisah">
                <option value="titik_koma"><?= lang('Kelas.tugas.ekspor.titikKoma') ?></option>
                <option value="koma"><?= lang('Kelas.tugas.ekspor.koma') ?></option>
            </select>
            <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.presensi.csv.unduh') ?></button>
        </form>
    </div>
    <p class="petunjuk"><?= lang('Kelas.presensi.csv.info') ?></p>
<?php endif ?>
<?= $this->endSection() ?>
