<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu kelas untuk mahasiswanya: pertemuan 1–16 dengan tanggal kelasnya. Tidak memuat daftar
 * mahasiswa lain. Dipakai di ponsel: daftar, bukan tabel, sehingga tidak ada gulir ke samping.
 * Variabel: $kelas (Roster::kelasMahasiswa), $pengajar, $orang, $pertemuan (Struktur::jadwalKelas),
 * $materi (Materi::daftar dengan syarat TERLIHAT: hanya yang sudah terbit dan sudah waktunya),
 * $tugas (Tugas::daftar dengan syarat TERLIHAT: terbit dan sudah dibuka untuk kelas ini),
 * $kiriman (id tugas => kiriman terakhirnya sendiri), $keadaan (id tugas => Tugas::keadaan),
 * $pengumuman (Pengumuman::daftar dengan syarat TERLIHAT), $dibaca (id pengumuman => true).
 */
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="/beranda"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.nav.kembaliBeranda') ?></a></p>
<h1><span class="ltr"><?= esc($kelas['matkul_kode']) ?></span> — <?= esc($kelas['matkul_nama']) ?></h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.kelas.satu') ?></dt>
        <dd><?= esc($kelas['name']) ?></dd>
        <dt class="redup"><?= lang('Kelas.tahun.satu') ?></dt>
        <dd><?= esc($kelas['tahun_label']) ?></dd>
        <dt class="redup"><?= lang('Kelas.kelas.pengajar') ?></dt>
        <dd><?= view('_pengajar', ['daftar' => $pengajar, 'orang' => $orang]) ?></dd>
    </dl>
</div>

<?php
$belumDibaca    = count(array_filter($pengumuman, static fn (array $n): bool => ! isset($dibaca[(int) $n['id']])));
$pengumumanPer  = [];
foreach ($pengumuman as $n) {
    if ($n['pertemuan_nomor'] !== null) {
        $pengumumanPer[(int) $n['pertemuan_nomor']][] = $n;
    }
}
?>
<h2><?= lang('Kelas.pengumuman.judul') ?></h2>
<div class="kartu" data-pengumuman-ringkas>
    <p>
        <a href="/kelas/<?= (int) $kelas['id'] ?>/pengumuman"><?= lang('Kelas.pengumuman.lihatSemua', [count($pengumuman)]) ?></a>
        <?php if ($belumDibaca > 0): ?><span class="lencana keadaan-buka" data-belum-dibaca-kelas="<?= $belumDibaca ?>"><?= lang('Kelas.pengumuman.baruJumlah', [$belumDibaca]) ?></span><?php endif ?>
    </p>
</div>

<h2><?= lang('Kelas.kelompok.judul') ?></h2>
<div class="kartu" data-kelompok-ringkas>
    <p><a href="/kelas/<?= (int) $kelas['id'] ?>/kelompok"><?= lang('Kelas.kelompok.lihatSaya') ?></a></p>
</div>

<h2><?= lang('Kelas.presensi.judul') ?></h2>
<div class="kartu" data-presensi-ringkas>
    <p><a href="/kelas/<?= (int) $kelas['id'] ?>/presensi"><?= lang('Kelas.presensi.lihatSaya') ?></a></p>
</div>

<?php
// Materi yang terlihat, per nomor pertemuan; 0 = umum (tidak menempel ke pertemuan).
$perPertemuan = [];
foreach ($materi as $m) {
    $perPertemuan[(int) ($m['pertemuan_nomor'] ?? 0)][] = $m;
}
$tugasPer = [];
foreach ($tugas as $g) {
    $tugasPer[(int) ($g['pertemuan_nomor'] ?? 0)][] = $g;
}
?>
<h2><?= lang('Kelas.pertemuan.judul') ?></h2>
<?php if ($pertemuan === []): ?>
    <div class="kartu" data-belum-disiapkan><p><?= lang('Kelas.siapkan.belumMahasiswa') ?></p></div>
<?php else: ?>
    <ol class="grid list-none gap-3 ps-0" data-pertemuan-saya>
        <?php foreach ($pertemuan as $p): ?>
            <li class="kartu" data-nomor="<?= (int) $p['nomor'] ?>">
                <p class="font-bold">
                    <?= lang('Kelas.pertemuan.ke', [(int) $p['nomor']]) ?>
                    <?php if ($p['jenis'] !== 'BIASA'): ?><span class="lencana"><?= lang('Kelas.jenis.' . $p['jenis']) ?></span><?php endif ?>
                </p>
                <?php if ($p['judul'] !== ''): ?><p dir="auto"><?= esc($p['judul']) ?></p><?php endif ?>
                <p><?= view('_waktu', ['p' => $p]) ?></p>
                <?php if (isset($pengumumanPer[(int) $p['nomor']])): ?>
                    <?= view('_pengumuman_butir', ['daftar' => $pengumumanPer[(int) $p['nomor']], 'kelasId' => (int) $kelas['id'], 'dibaca' => $dibaca]) ?>
                <?php endif ?>
                <?php if (isset($perPertemuan[(int) $p['nomor']])): ?>
                    <?= view('_materi_butir', ['daftar' => $perPertemuan[(int) $p['nomor']], 'kelasId' => (int) $kelas['id']]) ?>
                <?php endif ?>
                <?php if (isset($tugasPer[(int) $p['nomor']])): ?>
                    <?= view('_tugas_butir', ['daftar' => $tugasPer[(int) $p['nomor']], 'kelasId' => (int) $kelas['id'], 'kiriman' => $kiriman, 'keadaan' => $keadaan]) ?>
                <?php endif ?>
            </li>
        <?php endforeach ?>
    </ol>
<?php endif ?>

<?php if (isset($perPertemuan[0])): ?>
    <h2><?= lang('Kelas.materi.umumJudul') ?></h2>
    <div class="kartu" data-materi-umum>
        <?= view('_materi_butir', ['daftar' => $perPertemuan[0], 'kelasId' => (int) $kelas['id']]) ?>
    </div>
<?php endif ?>
<?php if (isset($tugasPer[0])): ?>
    <h2><?= lang('Kelas.tugas.umumJudul') ?></h2>
    <div class="kartu" data-tugas-umum>
        <?= view('_tugas_butir', ['daftar' => $tugasPer[0], 'kelasId' => (int) $kelas['id'], 'kiriman' => $kiriman, 'keadaan' => $keadaan]) ?>
    </div>
<?php endif ?>
<?= $this->endSection() ?>
