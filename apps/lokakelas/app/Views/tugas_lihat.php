<?= $this->extend('Lokandita\Auth\Views\tata_letak') ?>
<?= $this->section('isi') ?>
<?php
/**
 * Satu tugas untuk staf. Variabel bersama: $ctx, $g, $bolehUbah (boleh mengubah tugas itu
 * sendiri), $isian, $pertemuan, $html, $orang, $galat.
 * Di sisi mata kuliah: $kelas (per kelas yang dilihat: id, nama, g, dikirim, dari).
 * Di sisi kelas: $urut (id mahasiswa), $mantan, $ringkasan (Tugas::ringkasan), $bolehKelas
 * (kelas ini bisa ditulis), $isianWaktu (isian waktu yang ditolak, atau null). Tugas kelompok:
 * $setKelompok (set kelas ini), $kelompok (Tugas::kelompokTugas), $ringkasKelompok
 * (Tugas::ringkasanSemuaKelompok), $tanpaKelompok (mahasiswa aktif tanpa kelompok untuk tugas ini).
 */
use App\Libraries\EksporTugas;
use App\Libraries\Tugas;
use App\Libraries\Wib;
use Lokandita\Auth\Waktu;

$alamat  = $ctx['dasar'] . '/tugas/' . (int) $g['id'];
$diKelas = $ctx['kelas'] !== null;
$tombol  = static fn (string $tindakan, string $kelas = 'tombol-sekunder'): string => '<form method="post" action="' . $alamat . '/status" class="inline">' . csrf_field()
    . '<input type="hidden" name="tindakan" value="' . $tindakan . '"><button type="submit" class="tombol ' . $kelas . '" data-tindakan="' . $tindakan . '">' . lang('Kelas.tugas.tindakan.' . $tindakan) . '</button></form>';
?>
<?= view('_nav', ['akses' => $akses, 'lencana' => $lencana]) ?>
<p><a href="<?= $ctx['dasar'] ?>"><span class="panah-balik" aria-hidden="true"></span> <?= lang($diKelas ? 'Kelas.materi.kembaliKelas' : 'Kelas.kelas.kembali') ?></a></p>
<h1><span dir="auto"><?= esc($g['judul']) ?></span> <?= view('_tugas_status', ['g' => $g, 'diKelas' => $diKelas]) ?></h1>

<div class="kartu">
    <dl>
        <dt class="redup"><?= lang('Kelas.materi.tingkat') ?></dt>
        <dd data-tingkat><?= lang('Kelas.materi.tingkatNama.' . ($g['class_id'] === null ? 'matkul' : 'kelas')) ?></dd>
        <dt class="redup"><?= lang('Kelas.materi.tempat') ?></dt>
        <dd><?= $g['pertemuan_nomor'] === null ? lang('Kelas.materi.umum') : lang('Kelas.pertemuan.ke', [(int) $g['pertemuan_nomor']]) ?></dd>
        <?= view('_tugas_rincian', ['g' => $g]) ?>
        <dt class="redup"><?= lang('Kelas.materi.dibuat') ?></dt>
        <dd><?= esc($orang[$g['dibuat_oleh']]['nama'] ?? lang('Kelas.akunHilang')) ?> · <span class="ltr"><?= esc(Waktu::lokal($g['dibuat_pada'])) ?></span></dd>
    </dl>
    <?php if (! $bolehUbah): ?><p class="redup" data-hanya-baca><?= lang('Kelas.tugas.hanyaBaca') ?></p><?php endif ?>
</div>

<?= view('_galat_form', ['galat' => $galat]) ?>

<h2><?= lang('Kelas.tugas.petunjuk') ?></h2>
<?php if (trim((string) $g['petunjuk']) === ''): ?>
    <div class="kartu"><p class="redup"><?= lang('Kelas.tugas.tanpaPetunjuk') ?></p></div>
<?php else: ?>
    <article class="kartu prosa wrap-anywhere overflow-x-auto" dir="auto" data-tugas-petunjuk><?= $html ?></article>
<?php endif ?>

<?php if (! $diKelas): ?>
    <h2><?= lang('Kelas.tugas.perKelas') ?></h2>
    <div class="kartu" data-per-kelas>
        <?php if ($kelas === []): ?>
            <p><?= lang('Kelas.kelas.kosongMatkul') ?></p>
        <?php else: ?>
            <ul class="grid list-none gap-1 ps-0">
                <?php foreach ($kelas as $k): ?>
                    <li data-kelas="<?= (int) $k['id'] ?>">
                        <a href="/kelas/<?= (int) $k['id'] ?>/tugas/<?= (int) $g['id'] ?>"><span class="ltr"><?= esc($k['nama']) ?></span></a>:
                        <?php if ($k['g'] === null || $k['g']['tenggat'] === null): ?>
                            <span class="redup"><?= lang('Kelas.tugas.status.TANPA_WAKTU') ?></span>
                        <?php else: ?>
                            <?= lang('Kelas.tugas.tenggat') ?> <span class="ltr"><?= esc(Waktu::lokal($k['g']['tenggat'])) ?></span> ·
                            <?= lang('Kelas.tugas.xDariYMengirim', [(int) $k['dikirim'], (int) $k['dari']]) ?>
                        <?php endif ?>
                    </li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <p class="petunjuk"><?= lang('Kelas.tugas.perKelasInfo') ?></p>
    </div>
<?php else: ?>
    <?php
    $w = $isianWaktu ?? [
        'buka_tanggal' => Wib::dariUtc($g['buka_pada'], 'Y-m-d'), 'buka_jam' => Wib::dariUtc($g['buka_pada'], 'H:i'),
        'tenggat_tanggal' => Wib::dariUtc($g['tenggat'], 'Y-m-d'), 'tenggat_jam' => Wib::dariUtc($g['tenggat'], 'H:i'),
        'akhir_tanggal' => Wib::dariUtc($g['batas_akhir'], 'Y-m-d'), 'akhir_jam' => Wib::dariUtc($g['batas_akhir'], 'H:i'),
    ];
    ?>
    <h2 id="waktu"><?= lang('Kelas.tugas.waktuJudul') ?></h2>
    <?php if ($bolehKelas): ?>
        <form method="post" action="<?= $alamat ?>/waktu" class="kartu" data-form-waktu>
            <?= csrf_field() ?>
            <p><?= lang('Kelas.tugas.waktuInfo') ?></p>
            <?php foreach (['buka', 'tenggat', 'akhir'] as $x): ?>
                <?php if ($x === 'akhir' && (int) $g['terima_terlambat'] !== 1) { continue; } ?>
                <fieldset>
                    <legend><?= lang('Kelas.tugas.waktu.' . $x) ?></legend>
                    <label for="w-<?= $x ?>-tanggal"><?= lang('Kelas.jadwal.tanggal') ?></label>
                    <input type="date" id="w-<?= $x ?>-tanggal" name="<?= $x ?>_tanggal" value="<?= esc($w[$x . '_tanggal'], 'attr') ?>">
                    <label for="w-<?= $x ?>-jam"><?= lang('Kelas.materi.jadwal.jam') ?></label>
                    <input type="time" id="w-<?= $x ?>-jam" name="<?= $x ?>_jam" value="<?= esc($w[$x . '_jam'], 'attr') ?>">
                </fieldset>
            <?php endforeach ?>
            <?php if ($g['mode'] === 'KELOMPOK'): ?>
                <label for="w-set"><?= lang('Kelas.tugas.set') ?></label>
                <select id="w-set" name="set">
                    <option value=""><?= lang('Kelas.tugas.setPilih') ?></option>
                    <?php foreach ($setKelompok as $sk): ?>
                        <option value="<?= (int) $sk['id'] ?>"<?= (string) ($isianWaktu['set'] ?? $g['set_kelompok_id']) === (string) $sk['id'] ? ' selected' : '' ?>><?= esc($sk['nama']) ?></option>
                    <?php endforeach ?>
                </select>
                <p class="petunjuk"><?= lang('Kelas.tugas.setInfo') ?> <a href="<?= $ctx['dasar'] ?>/kelompok"><?= lang('Kelas.kelompok.kelola') ?></a></p>
            <?php endif ?>
            <p class="petunjuk"><?= lang('Kelas.tugas.waktuPetunjuk') ?></p>
            <p class="petunjuk"><?= lang('Kelas.tugas.waktuBentrok') ?></p>
            <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.tugas.simpanWaktu') ?></button></div>
        </form>
    <?php else: ?>
        <div class="kartu">
            <dl>
                <?php foreach (['buka' => 'buka_pada', 'tenggat' => 'tenggat', 'akhir' => 'batas_akhir'] as $x => $kolom): ?>
                    <dt class="redup"><?= lang('Kelas.tugas.waktu.' . $x) ?></dt>
                    <dd class="ltr"><?= esc(Waktu::lokal($g[$kolom])) ?></dd>
                <?php endforeach ?>
            </dl>
        </div>
    <?php endif ?>

    <h2 id="kiriman"><?= lang('Kelas.tugas.kirimanJudul') ?></h2>
    <div class="kartu" data-rilis>
        <p data-rilis-keadaan="<?= $g['dirilis_pada'] === null ? 'belum' : 'dirilis' ?>">
            <?= $g['dirilis_pada'] === null ? lang('Kelas.tugas.rilis.belum') : lang('Kelas.tugas.rilis.sudah', [esc(Waktu::lokal($g['dirilis_pada']))]) ?>
        </p>
        <div class="baris-tombol">
            <?php if ($bolehKelas): ?>
                <form method="post" action="<?= $alamat ?>/rilis" class="inline">
                    <?= csrf_field() ?>
                    <input type="hidden" name="tindakan" value="<?= $g['dirilis_pada'] === null ? 'rilis' : 'tarik' ?>">
                    <button type="submit" class="tombol<?= $g['dirilis_pada'] === null ? '' : ' tombol-sekunder' ?>" data-tindakan-rilis><?= lang('Kelas.tugas.rilis.' . ($g['dirilis_pada'] === null ? 'tombol' : 'tarik')) ?></button>
                </form>
            <?php endif ?>
            <form method="post" action="<?= $alamat ?>/csv" class="inline" data-form-csv>
                <?= csrf_field() ?>
                <label class="sr-only" for="e-pemisah"><?= lang('Kelas.tugas.ekspor.pemisah') ?></label>
                <select id="e-pemisah" name="pemisah">
                    <option value="titik_koma"><?= lang('Kelas.tugas.ekspor.titikKoma') ?></option>
                    <option value="koma"><?= lang('Kelas.tugas.ekspor.koma') ?></option>
                </select>
                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.tugas.ekspor.csv') ?></button>
            </form>
            <form method="post" action="<?= $alamat ?>/zip" class="inline" data-form-zip>
                <?= csrf_field() ?>
                <button type="submit" class="tombol tombol-sekunder"><?= lang('Kelas.tugas.ekspor.zip') ?></button>
            </form>
        </div>
        <p class="petunjuk"><?= lang($g['mode'] === 'KELOMPOK' ? 'Kelas.tugas.ekspor.infoKelompok' : 'Kelas.tugas.ekspor.info') ?></p>
    </div>

    <?php if ($g['mode'] === 'KELOMPOK'): ?>
        <?php if ($g['set_kelompok_id'] === null): ?>
            <div class="kartu" data-tanpa-set><p><?= lang('Kelas.tugas.tanpaSet') ?></p></div>
        <?php elseif ($kelompok === []): ?>
            <div class="kartu" data-tanpa-kelompok><p><?= lang('Kelas.kelompok.grup.kosong') ?></p></div>
        <?php else: ?>
            <div class="tabel-wadah kartu">
                <table data-kiriman-kelompok>
                    <thead>
                    <tr>
                        <th scope="col"><?= lang('Kelas.kelompok.satu') ?></th>
                        <th scope="col"><?= lang('Kelas.kelompok.anggotaJudul') ?></th>
                        <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
                        <th scope="col"><?= lang('Kelas.tugas.kirimanTerakhir') ?></th>
                        <th scope="col"><?= lang('Kelas.tugas.nilai') ?></th>
                    </tr>
                    </thead>
                    <tbody>
                    <?php foreach ($kelompok as $kel): ?>
                        <?php
                        $r = $ringkasKelompok[$kel['id']];
                        $k = $r['kiriman'];
                        $n = $r['nilai'];
                        $s = EksporTugas::keadaan($k, $n);
                        ?>
                        <tr data-kelompok="<?= (int) $kel['id'] ?>" data-keadaan="<?= $s ?>">
                            <td>
                                <a href="<?= $alamat ?>/kelompok/<?= (int) $kel['id'] ?>" dir="auto"><?= esc($kel['nama']) ?></a>
                                <?php if ($r['perpanjangan'] !== null): ?> <span class="lencana keadaan-terjadwal" data-perpanjangan><?= lang('Kelas.tugas.perpanjangan.lencana') ?> <span class="ltr"><?= esc(Waktu::lokal($r['perpanjangan']['tenggat'])) ?></span></span><?php endif ?>
                            </td>
                            <td>
                                <?php if ($kel['anggota'] === []): ?><span class="redup"><?= lang('Kelas.kelompok.grup.tanpaAnggota') ?></span><?php endif ?>
                                <?php foreach ($kel['anggota'] as $i => $u): ?><?= $i > 0 ? ', ' : '' ?><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?><?php endforeach ?>
                            </td>
                            <td>
                                <span class="lencana<?= $s === 'belum' ? '' : ' keadaan-buka' ?>"><?= lang('Kelas.tugas.keadaan.' . $s) ?></span>
                                <?php if ($k !== null && (int) $k['terlambat'] === 1 && $s !== 'terlambat'): ?> <span class="lencana" data-terlambat><?= lang('Kelas.tugas.keadaan.terlambat') ?></span><?php endif ?>
                            </td>
                            <td><?php if ($k !== null): ?><span class="ltr"><?= esc(Waktu::lokal($k['dikirim_pada'])) ?></span> · <?= lang('Kelas.tugas.versiKe', [(int) $k['versi']]) ?><?php else: ?>—<?php endif ?></td>
                            <td>
                                <?php if ($n !== null): ?>
                                    <span class="ltr" data-skor><?= esc(Tugas::tampilSkor($n['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span>
                                    <?php if ($k !== null && (int) $n['versi_dinilai'] !== (int) $k['versi']): ?> <span class="lencana keadaan-terjadwal" data-versi-lama><?= lang('Kelas.tugas.versiLama') ?></span><?php endif ?>
                                <?php else: ?>—<?php endif ?>
                            </td>
                        </tr>
                    <?php endforeach ?>
                    </tbody>
                </table>
            </div>
        <?php endif ?>
        <?php if ($tanpaKelompok !== []): ?>
            <div class="kartu" data-tanpa-kelompok-tugas>
                <p><strong><?= lang('Kelas.tugas.tanpaKelompokJudul') ?> (<?= count($tanpaKelompok) ?>)</strong></p>
                <ul>
                    <?php foreach ($tanpaKelompok as $u): ?>
                        <li data-mahasiswa="<?= esc($u, 'attr') ?>"><span class="ltr redup"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></span> <?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></li>
                    <?php endforeach ?>
                </ul>
                <p class="petunjuk"><?= lang('Kelas.tugas.tanpaKelompokInfo') ?></p>
            </div>
        <?php endif ?>
    <?php elseif ($urut === []): ?>
        <div class="kartu"><p><?= lang('Kelas.kelas.tanpaMahasiswa') ?></p></div>
    <?php else: ?>
        <div class="tabel-wadah kartu">
            <table data-kiriman-kelas>
                <thead>
                <tr>
                    <th scope="col"><?= lang('Kelas.mhs.nomorInduk') ?></th>
                    <th scope="col"><?= lang('Kelas.mhs.nama') ?></th>
                    <th scope="col"><?= lang('Kelas.materi.statusJudul') ?></th>
                    <th scope="col"><?= lang('Kelas.tugas.kirimanTerakhir') ?></th>
                    <th scope="col"><?= lang('Kelas.tugas.nilai') ?></th>
                </tr>
                </thead>
                <tbody>
                <?php foreach ($urut as $u): ?>
                    <?php
                    $r = $ringkasan[$u];
                    $k = $r['kiriman'];
                    $n = $r['nilai'];
                    $s = EksporTugas::keadaan($k, $n);
                    ?>
                    <tr data-mahasiswa="<?= esc($u, 'attr') ?>" data-keadaan="<?= $s ?>">
                        <td class="ltr"><?= esc($orang[$u]['nomor_induk'] ?? '—') ?></td>
                        <td>
                            <a href="<?= $alamat ?>/mahasiswa/<?= esc($u, 'attr') ?>"><?= esc($orang[$u]['nama'] ?? lang('Kelas.akunHilang')) ?></a>
                            <?php if (in_array($u, $mantan, true)): ?> <span class="lencana" data-mantan><?= lang('Kelas.tugas.mantan') ?></span><?php endif ?>
                            <?php if ($r['perpanjangan'] !== null): ?> <span class="lencana keadaan-terjadwal" data-perpanjangan><?= lang('Kelas.tugas.perpanjangan.lencana') ?> <span class="ltr"><?= esc(Waktu::lokal($r['perpanjangan']['tenggat'])) ?></span></span><?php endif ?>
                        </td>
                        <td>
                            <span class="lencana<?= $s === 'belum' ? '' : ' keadaan-buka' ?>"><?= lang('Kelas.tugas.keadaan.' . $s) ?></span>
                            <?php if ($k !== null && (int) $k['terlambat'] === 1 && $s !== 'terlambat'): ?> <span class="lencana" data-terlambat><?= lang('Kelas.tugas.keadaan.terlambat') ?></span><?php endif ?>
                        </td>
                        <td><?php if ($k !== null): ?><span class="ltr"><?= esc(Waktu::lokal($k['dikirim_pada'])) ?></span> · <?= lang('Kelas.tugas.versiKe', [(int) $k['versi']]) ?><?php else: ?>—<?php endif ?></td>
                        <td>
                            <?php if ($n !== null): ?>
                                <span class="ltr" data-skor><?= esc(Tugas::tampilSkor($n['skor'])) ?> / <?= (int) $g['skor_maks'] ?></span>
                                <?php if ($k !== null && (int) $n['versi_dinilai'] !== (int) $k['versi']): ?> <span class="lencana keadaan-terjadwal" data-versi-lama><?= lang('Kelas.tugas.versiLama') ?></span><?php endif ?>
                            <?php else: ?>—<?php endif ?>
                        </td>
                    </tr>
                <?php endforeach ?>
                </tbody>
            </table>
        </div>
    <?php endif ?>
<?php endif ?>

<?php if ($bolehUbah): ?>
    <h2><?= lang('Kelas.materi.statusJudul') ?></h2>
    <div class="kartu" data-kelola-status>
        <p><?= lang('Kelas.tugas.statusInfo.' . $g['status']) ?></p>
        <div class="baris-tombol">
            <?php if ($g['status'] === 'DRAF'): ?><?= $tombol('terbitkan', '') ?><?php endif ?>
            <?php if ($g['status'] === 'TERBIT'): ?><?= $tombol('tarik') ?><?php endif ?>
            <?php if ($g['status'] !== 'ARSIP'): ?><?= $tombol('arsipkan', 'tombol-bahaya') ?><?php endif ?>
            <?php if ($g['status'] === 'ARSIP'): ?><?= $tombol('pulihkan') ?><?php endif ?>
        </div>
    </div>

    <?php if ($g['status'] !== 'ARSIP'): ?>
        <h2><?= lang('Kelas.materi.sunting') ?></h2>
        <form method="post" action="<?= $alamat ?>" class="kartu" data-form-sunting>
            <?= csrf_field() ?>
            <?= view('_tugas_isian', ['isian' => $isian, 'pertemuan' => $pertemuan, 'awalan' => 's', 'terkunci' => (int) $g['ada_kiriman'] === 1]) ?>
            <div class="baris-tombol"><button type="submit" class="tombol"><?= lang('Kelas.simpan') ?></button></div>
        </form>
    <?php endif ?>
<?php endif ?>
<?= $this->endSection() ?>
