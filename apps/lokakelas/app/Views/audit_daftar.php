<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Log audit LokaKelas (SPEC-LOKAKELAS.md §13), superadmin saja. Hanya untuk dibaca.
 * Variabel: $baris, $jumlah, $hal, $akhir, $dipilih (aksi yang disaring), $aksi (daftar aksi
 * yang pernah dicatat), $orang (direktori LokaAuth untuk pelaku).
 */
$jam   = static fn (string $utc): string => (new DateTimeImmutable($utc, new DateTimeZone('UTC')))->setTimezone(new DateTimeZone('Asia/Jakarta'))->format('d-m-Y H:i:s');
$query = static fn (int $h): string => '/audit?' . http_build_query(($dipilih === '' ? [] : ['aksi' => $dipilih]) + ['hal' => $h]);
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<h1><?= lang('Kelas.audit.judul') ?></h1>
<p class="redup"><?= lang('Kelas.audit.info') ?></p>
<form method="get" action="/audit" class="kartu" data-audit-saring>
    <label for="a-aksi"><?= lang('Kelas.audit.aksi') ?></label>
    <select id="a-aksi" name="aksi">
        <option value=""><?= lang('Kelas.audit.semua') ?></option>
        <?php foreach ($aksi as $a): ?><option value="<?= esc($a, 'attr') ?>"<?= $dipilih === $a ? ' selected' : '' ?>><?= esc($a) ?></option><?php endforeach ?>
    </select>
    <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.audit.saring') ?></button></div>
</form>
<p data-audit-jumlah><?= lang('Kelas.audit.jumlah', [(int) $jumlah, (int) $hal, (int) $akhir]) ?></p>
<?php if ($baris !== []): ?>
    <div class="tabel-wadah kartu">
        <table data-audit>
            <thead><tr>
                <th scope="col"><?= lang('Kelas.audit.waktu') ?></th>
                <th scope="col"><?= lang('Kelas.audit.pelaku') ?></th>
                <th scope="col"><?= lang('Kelas.audit.aksi') ?></th>
                <th scope="col"><?= lang('Kelas.audit.sasaran') ?></th>
                <th scope="col"><?= lang('Kelas.audit.sebelum') ?></th>
                <th scope="col"><?= lang('Kelas.audit.sesudah') ?></th>
            </tr></thead>
            <tbody>
            <?php foreach ($baris as $b): ?>
                <?php $o = $orang[(string) $b['pelaku_id']] ?? null; ?>
                <tr data-aksi="<?= esc($b['aksi'], 'attr') ?>">
                    <td class="ltr"><?= esc($jam((string) $b['dibuat_pada'])) ?></td>
                    <td><span class="ltr"><?= esc($o['nomor_induk'] ?? '—') ?></span> <?= esc($o['nama'] ?? lang('Kelas.akunHilang')) ?></td>
                    <td class="ltr"><?= esc($b['aksi']) ?></td>
                    <td class="ltr"><?= esc(trim(($b['target_tipe'] ?? '') . ' ' . ($b['target_id'] ?? ''))) ?><?= $b['course_id'] === null ? '' : ' · ' . lang('Kelas.audit.matkul', [(int) $b['course_id']]) ?><?= $b['academic_year_id'] === null ? '' : ' · ' . lang('Kelas.audit.tahun', [(int) $b['academic_year_id']]) ?><?= $b['class_id'] === null ? '' : ' · ' . lang('Kelas.audit.kelas', [(int) $b['class_id']]) ?></td>
                    <td class="ltr" dir="ltr"><code><?= esc((string) ($b['sebelum'] ?? '—')) ?></code></td>
                    <td class="ltr" dir="ltr"><code><?= esc((string) ($b['sesudah'] ?? '—')) ?></code></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
    <div class="baris-tombol">
        <?php if ($hal > 1): ?><a class="tombol tombol-sekunder" href="<?= esc($query($hal - 1), 'attr') ?>" data-audit-sebelum><?= lang('Kelas.audit.sebelumnya') ?></a><?php endif ?>
        <?php if ($hal < $akhir): ?><a class="tombol tombol-sekunder" href="<?= esc($query($hal + 1), 'attr') ?>" data-audit-berikut><?= lang('Kelas.audit.berikutnya') ?></a><?php endif ?>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
