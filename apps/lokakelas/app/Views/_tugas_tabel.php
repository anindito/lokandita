<?php
/**
 * Daftar tugas untuk staf. Variabel: $tugas (App\Libraries\Tugas::daftar), $dasar (alamat halaman
 * ini: /mata-kuliah/{m}/{t} atau /kelas/{k}), $kelasId (int|null: di halaman kelas), $dikirim
 * (id tugas => jumlah mahasiswa aktif yang sudah mengirim; hanya di halaman kelas),
 * $jumlahMahasiswa (int), $bolehTambah (bool).
 */
$diKelas = $kelasId !== null;
?>
<?php if ($bolehTambah || ($diKelas && $tugas !== [])): ?>
    <div class="baris-tombol" data-tambah-tugas>
        <?php if ($bolehTambah): ?><a class="tombol tombol-sekunder tombol-kecil" href="<?= $dasar ?>/tugas/baru"><?= lang('Kelas.tugas.tambah') ?></a><?php endif ?>
        <?php if ($diKelas && $tugas !== []): ?>
            <form method="post" action="<?= $dasar ?>/tugas/csv" class="inline" data-csv-kelas>
                <?= csrf_field() ?>
                <button type="submit" class="tombol tombol-sekunder tombol-kecil"><?= lang('Kelas.tugas.ekspor.csvKelas') ?></button>
            </form>
        <?php endif ?>
    </div>
<?php endif ?>
<?php if ($tugas === []): ?>
    <div class="kartu" data-tugas-kosong><p><?= lang('Kelas.tugas.kosong') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-tugas>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.pertemuan.judul') ?></th>
                <th scope="col"><?= lang('Kelas.materi.judulIsian') ?></th>
                <?php if ($diKelas): ?><th scope="col"><?= lang('Kelas.materi.tingkat') ?></th><?php endif ?>
                <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
                <?php if ($diKelas): ?>
                    <th scope="col"><?= lang('Kelas.tugas.tenggat') ?></th>
                    <th scope="col"><?= lang('Kelas.tugas.kolomDikirim') ?></th>
                <?php endif ?>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($tugas as $g): ?>
                <tr data-tugas-id="<?= (int) $g['id'] ?>">
                    <td><?= $g['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : (int) $g['pertemuan_nomor'] ?></td>
                    <td><a href="<?= $dasar ?>/tugas/<?= (int) $g['id'] ?>" dir="auto"><?= esc($g['judul']) ?></a></td>
                    <?php if ($diKelas): ?><td><?= lang('Kelas.materi.tingkatNama.' . ($g['class_id'] === null ? 'matkul' : 'kelas')) ?></td><?php endif ?>
                    <td><?= view('_tugas_status', ['g' => $g, 'diKelas' => $diKelas]) ?></td>
                    <?php if ($diKelas): ?>
                        <td class="ltr"><?= $g['tenggat'] === null ? '—' : esc(\Lokandita\Auth\Waktu::lokal($g['tenggat'])) ?></td>
                        <td data-dikirim><?= lang('Kelas.materi.jejak.xDariY', [(int) ($dikirim[(int) $g['id']] ?? 0), (int) $jumlahMahasiswa]) ?></td>
                    <?php endif ?>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>
