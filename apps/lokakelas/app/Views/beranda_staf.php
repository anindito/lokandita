<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Beranda staf: mata kuliah dan kelas yang boleh dilihatnya pada tahun akademik aktif.
 * Variabel: $tahun, $matkul, $disiapkan (id mata kuliah => true), $kelas, $pengajar, $orang.
 */
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<h1><?= lang('Lokandita.halo', [esc($akses->identitas()->nama)]) ?></h1>

<?php if ($tahun === null): ?>
    <div class="kartu"><p><?= lang('Kelas.tahun.belumAda') ?></p></div>
<?php else: ?>
    <div class="kartu">
        <p class="redup"><?= lang('Kelas.tahun.aktif') ?></p>
        <p class="text-xl font-bold"><?= esc($tahun['label']) ?></p>
        <dl class="flex flex-wrap gap-8">
            <div><dt class="redup"><?= lang('Kelas.kelas.judul') ?></dt><dd class="text-xl font-bold" data-ringkas="kelas"><?= count($kelas) ?></dd></div>
            <div><dt class="redup"><?= lang('Kelas.kelas.mahasiswa') ?></dt><dd class="text-xl font-bold" data-ringkas="mahasiswa"><?= array_sum(array_map(static fn ($k) => (int) $k['jumlah_aktif'], $kelas)) ?></dd></div>
        </dl>
    </div>

    <h2><?= lang('Kelas.matkul.judul') ?></h2>
    <?php if ($matkul === []): ?>
        <div class="kartu"><p><?= $akses->superadmin() ? lang('Kelas.matkul.kosongAdmin') : lang('Kelas.matkul.kosong') ?></p></div>
    <?php else: ?>
        <div class="tabel-wadah kartu">
            <table data-matkul-tabel>
                <thead>
                <tr>
                    <th scope="col"><?= lang('Kelas.matkul.satu') ?></th>
                    <th scope="col"><?= lang('Kelas.matkul.peran') ?></th>
                    <th scope="col"><?= lang('Kelas.matkul.keadaan') ?></th>
                </tr>
                </thead>
                <tbody>
                <?php foreach ($matkul as $m): ?>
                    <tr>
                        <td><a href="/mata-kuliah/<?= (int) $m['id'] ?>/<?= (int) $tahun['id'] ?>"><span class="ltr"><?= esc($m['code']) ?></span> — <?= esc($m['name']) ?></a></td>
                        <td><?= $akses->superadmin() ? lang('Kelas.matkul.superadmin') : lang((int) $m['diampu'] === 1 ? 'Kelas.matkul.andaPengampu' : 'Kelas.matkul.andaPengajar') ?></td>
                        <td><?= isset($disiapkan[(int) $m['id']]) ? lang('Kelas.matkul.sudahDisiapkan') : '<span class="lencana">' . lang('Kelas.matkul.belumDisiapkan') . '</span>' ?></td>
                    </tr>
                <?php endforeach ?>
                </tbody>
            </table>
        </div>
    <?php endif ?>

    <h2><?= lang('Kelas.kelas.judul') ?></h2>
    <?php if ($kelas === []): ?>
        <div class="kartu"><p><?= $akses->superadmin() ? lang('Kelas.kelas.kosong') : lang('Kelas.kelas.kosongDosen') ?></p></div>
    <?php else: ?>
        <?= view('_kelas_tabel', ['kelas' => $kelas, 'pengajar' => $pengajar, 'orang' => $orang, 'denganMatkul' => true]) ?>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
