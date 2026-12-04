<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu set kelompok untuk STAF kelasnya. Variabel: $ctx, $set, $grup (Kelompok::grup), $anggota
 * (id kelompok => id mahasiswa aktif), $belum (mahasiswa aktif yang belum berkelompok), $orang,
 * $bolehKelas, $galat, $pesan.
 */
use App\Libraries\Kelompok;
use App\Libraries\Wib;

$ini  = $ctx['dasar'] . '/kelompok/' . (int) $set['id'];
$nama = static fn (string $u): string => esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang'));
$pilihGrup = static function (?int $kecuali) use ($grup): string {
    $h = '';
    foreach ($grup as $g) {
        if ((int) $g['id'] !== $kecuali) {
            $h .= '<option value="' . (int) $g['id'] . '">' . esc($g['nama']) . '</option>';
        }
    }

    return $h;
};
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>/kelompok"><span class="panah-balik" aria-hidden="true"></span> <?= lang('Kelas.kelompok.kembali') ?></a></p>
<h1><span dir="auto"><?= esc($set['nama']) ?></span> <?= view('_kelompok_status', ['set' => $set]) ?></h1>
<?php if (! $bolehKelas): ?><div class="kartu"><p class="redup" data-hanya-baca><?= lang('Kelas.tolak.hanyaBaca') ?></p></div><?php endif ?>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2 id="kelompok"><?= lang('Kelas.kelompok.grup.judul') ?> (<span data-jumlah-kelompok><?= count($grup) ?></span>)</h2>
<?php if ($grup === []): ?>
    <div class="kartu" data-grup-kosong><p><?= lang('Kelas.kelompok.grup.kosong') ?></p></div>
<?php endif ?>
<?php foreach ($grup as $g): ?>
    <?php $id = (int) $g['id']; $isi = $anggota[$id] ?? []; ?>
    <div class="kartu" data-kelompok="<?= $id ?>">
        <p class="font-bold"><span dir="auto" data-nama-kelompok><?= esc($g['nama']) ?></span> <span class="redup font-normal">(<?= lang('Kelas.kelompok.grup.anggota', [count($isi)]) ?>)</span></p>
        <?php if ($isi === []): ?>
            <p class="redup"><?= lang('Kelas.kelompok.grup.tanpaAnggota') ?></p>
        <?php else: ?>
            <ul class="grid list-none gap-2 ps-0">
                <?php foreach ($isi as $u): ?>
                    <li data-anggota="<?= esc($u, 'attr') ?>">
                        <span class="ltr redup"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></span> <?= $nama($u) ?>
                        <?php if ($g['ketua_user_id'] === $u): ?> <span class="lencana keadaan-buka" data-ketua><?= lang('Kelas.kelompok.grup.ketua') ?></span><?php endif ?>
                        <?php if ($bolehKelas): ?>
                            <form method="post" action="<?= $ini ?>/anggota" class="inline-flex flex-wrap items-center gap-1" data-form-pindah>
                                <?= csrf_field() ?>
                                <input type="hidden" name="user" value="<?= esc($u, 'attr') ?>">
                                <label class="sr-only" for="p-<?= $id ?>-<?= esc($u, 'attr') ?>"><?= lang('Kelas.kelompok.grup.pindahKe') ?></label>
                                <select id="p-<?= $id ?>-<?= esc($u, 'attr') ?>" name="grup">
                                    <option value=""><?= lang('Kelas.kelompok.grup.keluarkan') ?></option>
                                    <?= $pilihGrup($id) ?>
                                </select>
                                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.grup.pindah') ?></button>
                            </form>
                            <form method="post" action="<?= $ini ?>/grup/<?= $id ?>/ketua" class="inline">
                                <?= csrf_field() ?>
                                <input type="hidden" name="user" value="<?= $g['ketua_user_id'] === $u ? '' : esc($u, 'attr') ?>">
                                <button type="submit" class="tombol tombol-sekunder" data-tombol-ketua><?= lang($g['ketua_user_id'] === $u ? 'Kelas.kelompok.grup.lepasKetua' : 'Kelas.kelompok.grup.jadikanKetua') ?></button>
                            </form>
                        <?php endif ?>
                    </li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <?php if ($bolehKelas): ?>
            <form method="post" action="<?= $ini ?>/grup/<?= $id ?>" class="flex flex-wrap items-end gap-2" data-form-nama>
                <?= csrf_field() ?>
                <div class="min-w-0">
                    <label for="g-<?= $id ?>-nama"><?= lang('Kelas.kelompok.grup.nama') ?></label>
                    <input type="text" id="g-<?= $id ?>-nama" name="nama" required maxlength="<?= Kelompok::NAMA_MAKS ?>" dir="auto" value="<?= esc($g['nama'], 'attr') ?>">
                </div>
                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.grup.ubahNama') ?></button>
            </form>
        <?php endif ?>
    </div>
<?php endforeach ?>

<h2 id="belum"><?= lang('Kelas.kelompok.belum.judul') ?> (<span data-jumlah-belum><?= count($belum) ?></span>)</h2>
<div class="kartu" data-belum>
    <?php if ($belum === []): ?>
        <p><?= lang('Kelas.kelompok.belum.kosong') ?></p>
    <?php else: ?>
        <ul class="grid list-none gap-2 ps-0">
            <?php foreach ($belum as $u): ?>
                <li data-belum-mahasiswa="<?= esc($u, 'attr') ?>">
                    <span class="ltr redup"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></span> <?= $nama($u) ?>
                    <?php if ($bolehKelas && $grup !== []): ?>
                        <form method="post" action="<?= $ini ?>/anggota" class="inline-flex flex-wrap items-center gap-1" data-form-tempatkan>
                            <?= csrf_field() ?>
                            <input type="hidden" name="user" value="<?= esc($u, 'attr') ?>">
                            <label class="sr-only" for="b-<?= esc($u, 'attr') ?>"><?= lang('Kelas.kelompok.grup.pindahKe') ?></label>
                            <select id="b-<?= esc($u, 'attr') ?>" name="grup" required><?= $pilihGrup(null) ?></select>
                            <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.belum.tempatkan') ?></button>
                        </form>
                    <?php endif ?>
                </li>
            <?php endforeach ?>
        </ul>
    <?php endif ?>
</div>

<?php if ($bolehKelas): ?>
    <h2><?= lang('Kelas.kelompok.tambah.judul') ?></h2>
    <form method="post" action="<?= $ini ?>/grup" class="kartu" data-form-tambah>
        <?= csrf_field() ?>
        <label for="t-jumlah"><?= lang('Kelas.kelompok.tambah.jumlah') ?></label>
        <input type="number" id="t-jumlah" name="jumlah" min="1" max="<?= Kelompok::JUMLAH_MAKS ?>" step="1" required class="ltr" value="1">
        <p class="petunjuk"><?= lang('Kelas.kelompok.tambah.info') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.tambah.tombol') ?></button></div>
    </form>

    <h2><?= lang('Kelas.kelompok.acak.judul') ?></h2>
    <form method="post" action="<?= $ini ?>/acak" class="kartu" data-form-acak>
        <?= csrf_field() ?>
        <p><?= lang('Kelas.kelompok.acak.info') ?></p>
        <fieldset>
            <legend><?= lang('Kelas.kelompok.acak.cara') ?></legend>
            <label class="flex items-center gap-1"><input type="radio" name="cara" value="baru" checked> <span><?= lang('Kelas.kelompok.acak.caraBaru') ?></span></label>
            <label class="flex items-center gap-1"><input type="radio" name="cara" value="ada"> <span><?= lang('Kelas.kelompok.acak.caraAda') ?></span></label>
        </fieldset>
        <label for="a-ukuran"><?= lang('Kelas.kelompok.acak.ukuran') ?></label>
        <input type="number" id="a-ukuran" name="ukuran" min="1" max="<?= Kelompok::UKURAN_MAKS ?>" step="1" class="ltr" value="<?= (int) ($set['ukuran_maks'] ?? 3) ?>">
        <p class="petunjuk"><?= lang('Kelas.kelompok.acak.ukuranInfo') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.kelompok.acak.tombol') ?></button></div>
    </form>

    <h2 id="pendaftaran"><?= lang('Kelas.kelompok.pendaftaran.judul') ?></h2>
    <form method="post" action="<?= $ini ?>/pendaftaran" class="kartu" data-form-pendaftaran>
        <?= csrf_field() ?>
        <input type="hidden" name="tindakan" value="buka">
        <p><?= lang('Kelas.kelompok.pendaftaran.info') ?></p>
        <fieldset>
            <legend><?= lang('Kelas.kelompok.pendaftaran.tutup') ?></legend>
            <label for="d-tanggal"><?= lang('Kelas.jadwal.tanggal') ?></label>
            <input type="date" id="d-tanggal" name="tanggal" required value="<?= esc(Wib::dariUtc($set['daftar_tutup_pada'], 'Y-m-d'), 'attr') ?>">
            <label for="d-jam"><?= lang('Kelas.materi.jadwal.jam') ?></label>
            <input type="time" id="d-jam" name="jam" required value="<?= esc(Wib::dariUtc($set['daftar_tutup_pada'], 'H:i'), 'attr') ?>">
        </fieldset>
        <?php foreach (['min' => 'ukuran_min', 'maks' => 'ukuran_maks', 'jumlah' => 'kelompok_maks'] as $x => $kolom): ?>
            <label for="d-<?= $x ?>"><?= lang('Kelas.kelompok.pendaftaran.' . $x) ?></label>
            <input type="number" id="d-<?= $x ?>" name="<?= $x ?>" min="1" max="<?= $x === 'jumlah' ? Kelompok::JUMLAH_MAKS : Kelompok::UKURAN_MAKS ?>" step="1" class="ltr" value="<?= esc((string) ($set[$kolom] ?? ''), 'attr') ?>">
        <?php endforeach ?>
        <p class="petunjuk"><?= lang('Kelas.kelompok.pendaftaran.batasInfo') ?></p>
        <div class="baris-tombol"><button type="submit" class="tombol" data-buka-pendaftaran><?= lang('Kelas.kelompok.pendaftaran.buka') ?></button></div>
    </form>
    <?php if ((int) $set['terbuka'] === 1): ?>
        <form method="post" action="<?= $ini ?>/pendaftaran" class="kartu" data-form-tutup>
            <?= csrf_field() ?>
            <input type="hidden" name="tindakan" value="tutup">
            <p><?= lang('Kelas.kelompok.pendaftaran.tutupInfo') ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol tombol-bahaya"><?= lang('Kelas.kelompok.pendaftaran.tutupSekarang') ?></button></div>
        </form>
    <?php endif ?>

    <h2><?= lang('Kelas.kelompok.namaSet') ?></h2>
    <form method="post" action="<?= $ini ?>" class="kartu" data-form-ubah-set>
        <?= csrf_field() ?>
        <label for="u-nama"><?= lang('Kelas.kelompok.namaSet') ?></label>
        <input type="text" id="u-nama" name="nama" required maxlength="<?= Kelompok::NAMA_SET_MAKS ?>" dir="auto" value="<?= esc($set['nama'], 'attr') ?>">
        <div class="baris-tombol"><button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.simpan') ?></button></div>
    </form>
<?php endif ?>
<?= $this->endSection() ?>
