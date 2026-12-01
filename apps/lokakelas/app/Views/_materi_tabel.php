<?php
/**
 * Daftar materi untuk staf. Variabel: $materi (App\Libraries\Materi::daftar), $dasar (alamat
 * halaman ini: /mata-kuliah/{m}/{t} atau /kelas/{k}), $kelasId (int|null: di halaman kelas),
 * $dibuka (id materi => jumlah pembuka; hanya di halaman kelas), $jumlahMahasiswa (int),
 * $bolehTambah (bool).
 */
$diKelas = $kelasId !== null;
?>
<?php if ($bolehTambah): ?>
    <div class="baris-tombol" data-tambah-materi>
        <?php foreach (\App\Libraries\Materi::JENIS as $j): ?>
            <a class="tombol tombol-sekunder tombol-kecil" href="<?= $dasar ?>/materi/baru?jenis=<?= $j ?>"><?= lang('Kelas.materi.tambah.' . $j) ?></a>
        <?php endforeach ?>
    </div>
<?php endif ?>
<?php if ($materi === []): ?>
    <div class="kartu" data-materi-kosong><p><?= lang('Kelas.materi.kosong') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-materi>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.pertemuan.judul') ?></th>
                <th scope="col"><?= lang('Kelas.materi.judulIsian') ?></th>
                <th scope="col"><?= lang('Kelas.materi.jenis') ?></th>
                <?php if ($diKelas): ?><th scope="col"><?= lang('Kelas.materi.tingkat') ?></th><?php endif ?>
                <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
                <?php if ($diKelas): ?><th scope="col"><?= lang('Kelas.materi.jejak.kolom') ?></th><?php endif ?>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($materi as $m): ?>
                <tr data-materi-id="<?= (int) $m['id'] ?>">
                    <td><?= $m['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : (int) $m['pertemuan_nomor'] ?></td>
                    <td><a href="<?= $dasar ?>/materi/<?= (int) $m['id'] ?>" dir="auto"><?= esc($m['judul']) ?></a></td>
                    <td><?= lang('Kelas.materi.jenisNama.' . $m['jenis']) ?><?php if ($m['tipe'] !== null): ?> <span class="redup ltr">(<?= esc(strtoupper((string) $m['tipe'])) ?>, <?= esc(\App\Libraries\Berkas\Unggah::ukuran((int) $m['byte'])) ?>)</span><?php endif ?></td>
                    <?php if ($diKelas): ?><td><?= lang('Kelas.materi.tingkatNama.' . ($m['class_id'] === null ? 'matkul' : 'kelas')) ?></td><?php endif ?>
                    <td><?= view('_materi_status', ['m' => $m]) ?></td>
                    <?php if ($diKelas): ?>
                        <td><a href="<?= $dasar ?>/materi/<?= (int) $m['id'] ?>/jejak" data-jejak-ringkas><?= lang('Kelas.materi.jejak.xDariY', [(int) ($dibuka[(int) $m['id']] ?? 0), (int) $jumlahMahasiswa]) ?></a></td>
                    <?php endif ?>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>
