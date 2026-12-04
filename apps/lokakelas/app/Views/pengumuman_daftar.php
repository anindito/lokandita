<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Daftar pengumuman untuk staf. Di halaman kelas: pengumuman mata kuliah dan milik kelas ini,
 * dengan "X dari Y sudah membaca" untuk kelas ini; di halaman mata kuliah: pengumuman untuk semua
 * kelas saja. Variabel: $ctx, $daftar (Pengumuman::daftar), $orang, $dibaca (id pengumuman =>
 * jumlah pembaca; hanya di halaman kelas), $jumlahMahasiswa, $bolehTambah, $disiapkan.
 */
$diKelas = $ctx['kelas'] !== null;
$dasar   = $ctx['dasar'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $dasar ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($diKelas ? 'Kelas.materi.kembaliKelas' : 'Kelas.kelas.kembali') ?></a></p>
<h1><?= lang('Kelas.pengumuman.judul') ?></h1>
<p class="redup"><span class="ltr"><?= esc($ctx['nama']) ?></span> · <?= lang('Kelas.pengumuman.petunjuk.' . ($diKelas ? 'kelas' : 'matkul')) ?></p>

<?php if (! $disiapkan): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang('Kelas.pengumuman.galat.belumDisiapkan') ?></p></div>
<?php else: ?>
    <?php if ($bolehTambah): ?>
        <div class="baris-tombol" data-tambah-pengumuman>
            <a class="tombol tombol-sekunder tombol-kecil" href="<?= $dasar ?>/pengumuman/baru"><?= lang('Kelas.pengumuman.tambah') ?></a>
        </div>
    <?php endif ?>
    <?php if ($daftar === []): ?>
        <div class="kartu" data-pengumuman-kosong><p><?= lang('Kelas.pengumuman.kosong') ?></p></div>
    <?php else: ?>
        <div class="tabel-wadah kartu">
            <table data-pengumuman>
                <thead>
                <tr>
                    <th scope="col"><?= lang('Kelas.pengumuman.judulIsian') ?></th>
                    <th scope="col"><?= lang('Kelas.pengumuman.sasaran') ?></th>
                    <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
                    <th scope="col"><?= lang('Kelas.pengumuman.oleh') ?></th>
                    <?php if ($diKelas): ?><th scope="col"><?= lang('Kelas.pengumuman.pembaca.kolom') ?></th><?php endif ?>
                </tr>
                </thead>
                <tbody>
                <?php foreach ($daftar as $n): ?>
                    <tr data-pengumuman-id="<?= (int) $n['id'] ?>">
                        <td>
                            <a href="<?= $dasar ?>/pengumuman/<?= (int) $n['id'] ?>" dir="auto"><?= esc($n['judul']) ?></a>
                            <?php if ((int) $n['jumlah_lampiran'] > 0): ?><span class="redup">(<?= lang('Kelas.pengumuman.lampiranJumlah', [(int) $n['jumlah_lampiran']]) ?>)</span><?php endif ?>
                        </td>
                        <td data-sasaran><?= view('_pengumuman_sasaran', ['n' => $n]) ?></td>
                        <td>
                            <?= view('_pengumuman_status', ['n' => $n]) ?>
                            <?php if ((int) $n['disematkan'] === 1): ?><span class="lencana" data-disematkan><?= lang('Kelas.pengumuman.disematkan') ?></span><?php endif ?>
                        </td>
                        <td><?= esc($orang[$n['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?></td>
                        <?php if ($diKelas): ?>
                            <td><a href="<?= $dasar ?>/pengumuman/<?= (int) $n['id'] ?>/pembaca" data-pembaca-ringkas><?= lang('Kelas.materi.jejak.xDariY', [(int) ($dibaca[(int) $n['id']] ?? 0), (int) $jumlahMahasiswa]) ?></a></td>
                        <?php endif ?>
                    </tr>
                <?php endforeach ?>
                </tbody>
            </table>
        </div>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
