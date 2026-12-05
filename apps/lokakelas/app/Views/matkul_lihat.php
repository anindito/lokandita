<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu mata kuliah pada satu tahun akademik: pertemuan 1–16 dan kelas-kelasnya.
 * Variabel: $mt (Roster::matkulTahun), $disiapkan (bool), $pertemuan, $bolehUbah, $bolehSalin,
 * $adaSumber, $kelas, $pengajar, $orang, $galat, $ambang (ambang kehadiran dalam persen, atau null).
 */
$ini = '/mata-kuliah/' . (int) $mt['id'] . '/' . (int) $mt['tahun_id'];
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="/beranda"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.nav.kembaliBeranda') ?></a></p>
<h1><span class="ltr"><?= esc($mt['code']) ?></span> — <?= esc($mt['name']) ?></h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.tahun.satu') ?></dt>
        <dd data-tahun><?= esc($mt['tahun_label']) ?><?= $mt['tahun_status'] === 'archived' ? ' (' . lang('Kelas.tahun.tidakAktif') . ')' : '' ?></dd>
        <dt class="redup"><?= lang('Kelas.matkul.pengampu') ?></dt>
        <dd><?= esc($orang[$mt['owner_id']]['nama'] ?? lang('Kelas.akunHilang')) ?></dd>
    </dl>
    <?php if ($mt['tahun_status'] === 'archived'): ?><p class="redup" data-hanya-baca><?= lang('Kelas.tolak.hanyaBaca') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.pertemuan.judul') ?></h2>
<?php if (! $disiapkan): ?>
    <div class="kartu" data-belum-disiapkan>
        <p><strong><?= lang('Kelas.siapkan.belum') ?></strong></p>
        <?php if ($bolehUbah): ?>
            <p><?= lang('Kelas.siapkan.pilihan') ?></p>
            <div class="baris-tombol">
                <form method="post" action="<?= $ini ?>/siapkan" class="inline">
                    <?= csrf_field() ?>
                    <button type="submit" class="tombol" data-mulai-kosong><?= lang('Kelas.siapkan.kosong') ?></button>
                </form>
                <?php if ($adaSumber): ?>
                    <a class="tombol tombol-sekunder" href="<?= $ini ?>/salin" data-ke-salin><?= lang('Kelas.siapkan.salin') ?></a>
                <?php endif ?>
            </div>
            <?php if (! $adaSumber): ?><p class="redup" data-tanpa-sumber><?= lang('Kelas.siapkan.tanpaSumber') ?></p><?php endif ?>
        <?php else: ?>
            <p><?= lang('Kelas.siapkan.menungguPengampu') ?></p>
        <?php endif ?>
    </div>
<?php else: ?>
    <?php if ($bolehUbah): ?><p class="redup"><?= lang('Kelas.pertemuan.petunjuk') ?></p><?php endif ?>
    <div class="tabel-wadah kartu relative">
        <table data-pertemuan>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.pertemuan.nomor') ?></th>
                <th scope="col"><?= lang('Kelas.pertemuan.jenis') ?></th>
                <th scope="col"><?= lang('Kelas.pertemuan.judulIsian') ?></th>
                <?php if ($bolehUbah): ?><th scope="col"><span class="sr-only"><?= lang('Kelas.simpan') ?></span></th><?php endif ?>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($pertemuan as $p): ?>
                <?php $n = (int) $p['nomor']; ?>
                <tr id="p-<?= $n ?>" data-nomor="<?= $n ?>">
                    <th scope="row"><?= $n ?></th>
                    <?php if ($bolehUbah): ?>
                        <td>
                            <label class="sr-only" for="jenis-<?= $n ?>"><?= lang('Kelas.pertemuan.jenis') ?> <?= $n ?></label>
                            <select id="jenis-<?= $n ?>" name="jenis" form="f-<?= $n ?>">
                                <?php foreach (\App\Libraries\Struktur::JENIS as $j): ?>
                                    <option value="<?= $j ?>"<?= $p['jenis'] === $j ? ' selected' : '' ?>><?= lang('Kelas.jenis.' . $j) ?></option>
                                <?php endforeach ?>
                            </select>
                        </td>
                        <td>
                            <label class="sr-only" for="judul-<?= $n ?>"><?= lang('Kelas.pertemuan.judulIsian') ?> <?= $n ?></label>
                            <input type="text" id="judul-<?= $n ?>" name="judul" form="f-<?= $n ?>" maxlength="190" dir="auto" value="<?= esc($p['judul'], 'attr') ?>">
                        </td>
                        <td>
                            <form method="post" action="<?= $ini ?>/pertemuan/<?= $n ?>" id="f-<?= $n ?>">
                                <?= csrf_field() ?>
                                <button type="submit" class="tombol tombol-sekunder tombol-kecil"><?= lang('Kelas.simpan') ?></button>
                            </form>
                        </td>
                    <?php else: ?>
                        <td><?= lang('Kelas.jenis.' . $p['jenis']) ?></td>
                        <td dir="auto"><?= $p['judul'] === '' ? '<span class="redup">—</span>' : esc($p['judul']) ?></td>
                    <?php endif ?>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
    <?php if ($adaSumber): ?>
        <div class="baris-tombol"><a class="tombol tombol-sekunder" href="<?= $ini ?>/salin" data-ke-salin><?= lang('Kelas.siapkan.salinLagi') ?></a></div>
    <?php endif ?>
<?php endif ?>

<?php if ($disiapkan): ?>
    <h2 id="materi"><?= lang('Kelas.materi.judulMatkul') ?></h2>
    <p class="redup"><?= lang('Kelas.materi.petunjukMatkul') ?></p>
    <?= view('_materi_tabel', ['materi' => $materi, 'dasar' => $ini, 'kelasId' => null, 'dibuka' => [], 'jumlahMahasiswa' => 0, 'bolehTambah' => $bolehUbah]) ?>

    <h2 id="tugas"><?= lang('Kelas.tugas.judulMatkul') ?></h2>
    <p class="redup"><?= lang('Kelas.tugas.petunjukMatkul') ?></p>
    <?= view('_tugas_tabel', ['tugas' => $tugas, 'dasar' => $ini, 'kelasId' => null, 'dikirim' => [], 'jumlahMahasiswa' => 0, 'bolehTambah' => $bolehUbah]) ?>

    <h2 id="pengumuman"><?= lang('Kelas.pengumuman.judul') ?></h2>
    <div class="kartu" data-pengumuman-ringkas>
        <p><?= lang('Kelas.pengumuman.petunjuk.matkul') ?></p>
        <div class="baris-tombol"><a class="tombol tombol-sekunder tombol-kecil" href="<?= $ini ?>/pengumuman"><?= lang('Kelas.pengumuman.kelola') ?></a></div>
    </div>

    <h2 id="presensi"><?= lang('Kelas.presensi.judul') ?></h2>
    <div class="kartu" data-ambang-presensi>
        <p><?= lang('Kelas.presensi.ambang.info') ?></p>
        <?php if ($bolehUbah): ?>
            <form method="post" action="<?= $ini ?>/ambang" class="flex flex-wrap items-end gap-2" data-form-ambang>
                <?= csrf_field() ?>
                <div class="min-w-0">
                    <label for="a-ambang"><?= lang('Kelas.presensi.ambang.isian') ?></label>
                    <input type="number" id="a-ambang" name="ambang" min="1" max="100" step="1" inputmode="numeric" class="ltr" value="<?= $ambang === null ? '' : (int) $ambang ?>">
                </div>
                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.simpan') ?></button>
            </form>
            <p class="petunjuk"><?= lang('Kelas.presensi.ambang.kosongkan') ?></p>
        <?php else: ?>
            <p data-ambang-nilai><?= $ambang === null ? lang('Kelas.presensi.ambang.belum') : lang('Kelas.presensi.ambang.nilai', [(int) $ambang]) ?></p>
        <?php endif ?>
    </div>
<?php endif ?>

<h2><?= lang('Kelas.kelas.judul') ?></h2>
<?php if ($kelas === []): ?>
    <div class="kartu"><p><?= lang('Kelas.kelas.kosongMatkul') ?></p></div>
<?php else: ?>
    <?= view('_kelas_tabel', ['kelas' => $kelas, 'pengajar' => $pengajar, 'orang' => $orang, 'denganMatkul' => false]) ?>
<?php endif ?>
<?= $this->endSection() ?>
