<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu kelas untuk staf: pertemuan dengan jadwal kelas ini, dan mahasiswa aktifnya.
 * Variabel: $kelas (Roster::kelas), $pengajar, $mahasiswa, $orang, $pertemuan
 * (Struktur::jadwalKelas), $bolehUbah, $isian (nomor => isian yang ditolak), $galat, $materi
 * (Materi::daftar: tingkat mata kuliah dan milik kelas ini), $dibuka (id materi => jumlah pembuka),
 * $tugas (Tugas::daftar, dengan waktu kelas ini), $dikirim (id tugas => jumlah yang sudah mengirim).
 */
$wib   = new DateTimeZone('Asia/Jakarta');
$lokal = static fn (?string $utc, string $format): string => $utc === null ? '' : (new DateTimeImmutable($utc, new DateTimeZone('UTC')))->setTimezone($wib)->format($format);
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="/mata-kuliah/<?= (int) $kelas['course_id'] ?>/<?= (int) $kelas['academic_year_id'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.kelas.kembali') ?></a></p>
<h1>
    <span class="ltr"><?= esc($kelas['matkul_kode']) ?></span> <?= esc($kelas['name']) ?>
    <?php if ($kelas['archived_at'] !== null): ?><span class="lencana"><?= lang('Kelas.kelas.diarsipkan') ?></span><?php endif ?>
</h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.matkul.satu') ?></dt>
        <dd><?= esc($kelas['matkul_nama']) ?></dd>
        <dt class="redup"><?= lang('Kelas.tahun.satu') ?></dt>
        <dd><?= esc($kelas['tahun_label']) ?><?= $kelas['tahun_status'] === 'archived' ? ' (' . lang('Kelas.tahun.tidakAktif') . ')' : '' ?></dd>
        <dt class="redup"><?= lang('Kelas.matkul.pengampu') ?></dt>
        <dd><?= esc($orang[$kelas['owner_id']]['nama'] ?? lang('Kelas.akunHilang')) ?></dd>
        <dt class="redup"><?= lang('Kelas.kelas.pengajar') ?></dt>
        <dd><?= view('_pengajar', ['daftar' => $pengajar, 'orang' => $orang]) ?></dd>
    </dl>
    <?php if (! $bolehUbah): ?><p class="redup" data-hanya-baca><?= lang('Kelas.tolak.hanyaBaca') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.jadwal.judul') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang('Kelas.siapkan.belumKelas') ?></p></div>
<?php else: ?>
    <?php if ($bolehUbah): ?><p class="redup"><?= lang('Kelas.jadwal.petunjuk') ?></p><?php endif ?>
    <div class="tabel-wadah kartu relative">
        <table data-jadwal>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.pertemuan.nomor') ?></th>
                <th scope="col"><?= lang('Kelas.pertemuan.judulIsian') ?></th>
                <?php if ($bolehUbah): ?>
                    <th scope="col"><?= lang('Kelas.jadwal.tanggal') ?></th>
                    <th scope="col"><?= lang('Kelas.jadwal.mulai') ?></th>
                    <th scope="col"><?= lang('Kelas.jadwal.selesai') ?></th>
                    <th scope="col"><?= lang('Kelas.jadwal.ruang') ?></th>
                    <th scope="col"><span class="sr-only"><?= lang('Kelas.simpan') ?></span></th>
                <?php else: ?>
                    <th scope="col"><?= lang('Kelas.jadwal.waktu') ?></th>
                <?php endif ?>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($pertemuan as $p): ?>
                <?php
                $n = (int) $p['nomor'];
                $i = $isian[$n] ?? ['tanggal' => $lokal($p['mulai'], 'Y-m-d'), 'mulai' => $lokal($p['mulai'], 'H:i'), 'selesai' => $lokal($p['selesai'], 'H:i'), 'ruang' => (string) $p['ruang']];
                ?>
                <tr id="p-<?= $n ?>" data-nomor="<?= $n ?>">
                    <th scope="row"><?= $n ?></th>
                    <td>
                        <?php if ($p['jenis'] !== 'BIASA'): ?><span class="lencana"><?= lang('Kelas.jenis.' . $p['jenis']) ?></span><?php endif ?>
                        <span dir="auto"><?= esc($p['judul']) ?></span>
                    </td>
                    <?php if ($bolehUbah): ?>
                        <td>
                            <label class="sr-only" for="tgl-<?= $n ?>"><?= lang('Kelas.jadwal.tanggal') ?> <?= $n ?></label>
                            <input type="date" id="tgl-<?= $n ?>" name="tanggal" form="f-<?= $n ?>" value="<?= esc($i['tanggal'], 'attr') ?>">
                        </td>
                        <td>
                            <label class="sr-only" for="mulai-<?= $n ?>"><?= lang('Kelas.jadwal.mulai') ?> <?= $n ?></label>
                            <input type="time" id="mulai-<?= $n ?>" name="mulai" form="f-<?= $n ?>" value="<?= esc($i['mulai'], 'attr') ?>">
                        </td>
                        <td>
                            <label class="sr-only" for="selesai-<?= $n ?>"><?= lang('Kelas.jadwal.selesai') ?> <?= $n ?></label>
                            <input type="time" id="selesai-<?= $n ?>" name="selesai" form="f-<?= $n ?>" value="<?= esc($i['selesai'], 'attr') ?>">
                        </td>
                        <td>
                            <label class="sr-only" for="ruang-<?= $n ?>"><?= lang('Kelas.jadwal.ruang') ?> <?= $n ?></label>
                            <input type="text" id="ruang-<?= $n ?>" name="ruang" form="f-<?= $n ?>" maxlength="60" dir="auto" value="<?= esc($i['ruang'], 'attr') ?>">
                        </td>
                        <td>
                            <form method="post" action="/kelas/<?= (int) $kelas['id'] ?>/jadwal/<?= $n ?>" id="f-<?= $n ?>">
                                <?= csrf_field() ?>
                                <button type="submit" class="tombol tombol-sekunder tombol-kecil"><?= lang('Kelas.simpan') ?></button>
                            </form>
                        </td>
                    <?php else: ?>
                        <td><?= view('_waktu', ['p' => $p]) ?></td>
                    <?php endif ?>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>

<h2 id="materi"><?= lang('Kelas.materi.judul') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu"><p><?= lang('Kelas.materi.galat.belumDisiapkan') ?></p></div>
<?php else: ?>
    <p class="redup"><?= lang('Kelas.materi.petunjukKelas') ?></p>
    <?= view('_materi_tabel', ['materi' => $materi, 'dasar' => '/kelas/' . (int) $kelas['id'], 'kelasId' => (int) $kelas['id'], 'dibuka' => $dibuka, 'jumlahMahasiswa' => count($mahasiswa), 'bolehTambah' => $bolehUbah]) ?>
<?php endif ?>

<h2 id="tugas"><?= lang('Kelas.tugas.judul') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu"><p><?= lang('Kelas.tugas.galat.belumDisiapkan') ?></p></div>
<?php else: ?>
    <p class="redup"><?= lang('Kelas.tugas.petunjukKelas') ?></p>
    <?= view('_tugas_tabel', ['tugas' => $tugas, 'dasar' => '/kelas/' . (int) $kelas['id'], 'kelasId' => (int) $kelas['id'], 'dikirim' => $dikirim, 'jumlahMahasiswa' => count($mahasiswa), 'bolehTambah' => $bolehUbah]) ?>
<?php endif ?>

<h2 id="kelompok"><?= lang('Kelas.kelompok.judul') ?></h2>
<div class="kartu" data-kelompok-ringkas>
    <p><?= lang('Kelas.kelompok.infoStaf') ?></p>
    <div class="baris-tombol"><a class="tombol tombol-sekunder tombol-kecil" href="/kelas/<?= (int) $kelas['id'] ?>/kelompok"><?= lang('Kelas.kelompok.kelola') ?></a></div>
</div>

<h2 id="pengumuman"><?= lang('Kelas.pengumuman.judul') ?></h2>
<div class="kartu" data-pengumuman-ringkas>
    <p><?= lang('Kelas.pengumuman.petunjuk.kelas') ?></p>
    <div class="baris-tombol"><a class="tombol tombol-sekunder tombol-kecil" href="/kelas/<?= (int) $kelas['id'] ?>/pengumuman"><?= lang('Kelas.pengumuman.kelola') ?></a></div>
</div>

<h2 id="presensi"><?= lang('Kelas.presensi.judul') ?></h2>
<div class="kartu" data-presensi-ringkas>
    <p><?= lang('Kelas.presensi.infoStaf') ?></p>
    <div class="baris-tombol"><a class="tombol tombol-sekunder tombol-kecil" href="/kelas/<?= (int) $kelas['id'] ?>/presensi"><?= lang('Kelas.presensi.kelola') ?></a></div>
</div>

<h2><?= lang('Kelas.kelas.mahasiswa') ?> (<span data-jumlah-mahasiswa><?= count($mahasiswa) ?></span>)</h2>
<?php if ($mahasiswa === []): ?>
    <div class="kartu"><p><?= lang('Kelas.kelas.tanpaMahasiswa') ?></p></div>
<?php else: ?>
    <div class="tabel-wadah kartu">
        <table data-mahasiswa>
            <thead>
            <tr>
                <th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th>
                <th scope="col"><?= lang('Kelas.mhs.nama') ?></th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($mahasiswa as $id): ?>
                <tr>
                    <td class="ltr"><?= esc($orang[$id]['nomor_induk'] ?? '—') ?></td>
                    <td><?= esc($orang[$id]['nama'] ?? lang('Kelas.akunHilang')) ?></td>
                </tr>
            <?php endforeach ?>
            </tbody>
        </table>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
