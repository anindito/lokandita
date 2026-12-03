<?php
/**
 * Tugas satu pertemuan (atau yang umum) untuk MAHASISWA. Variabel: $daftar (baris
 * App\Libraries\Tugas::daftar yang sudah disaring TERLIHAT di kueri), $kelasId, $kiriman (id tugas
 * => kiriman terakhirnya sendiri), $keadaan (id tugas => Tugas::keadaan untuk dirinya).
 */
use Lokandita\Auth\Waktu;
?>
<ul class="grid list-none gap-1 ps-0" data-tugas-saya>
    <?php foreach ($daftar as $g): ?>
        <?php
        $id = (int) $g['id'];
        $k  = $kiriman[$id] ?? null;
        $s  = $keadaan[$id];
        ?>
        <li data-tugas-id="<?= $id ?>">
            <a href="/kelas/<?= (int) $kelasId ?>/tugas/<?= $id ?>" dir="auto"><?= esc($g['judul']) ?></a>
            <span class="redup">(<?= lang('Kelas.tugas.satu') ?>)</span>
            <?php if ($k !== null): ?>
                <span class="lencana keadaan-buka" data-keadaan="dikirim"><?= lang('Kelas.tugas.keadaan.' . ((int) $k['terlambat'] === 1 ? 'terlambat' : 'dikirim')) ?></span>
            <?php else: ?>
                <span class="lencana" data-keadaan="belum"><?= lang('Kelas.tugas.keadaan.belum') ?></span>
            <?php endif ?>
            <br><span class="redup"><?= lang('Kelas.tugas.tenggat') ?>: <span class="ltr" data-tenggat><?= esc(Waktu::lokal($s['tenggat_berlaku'])) ?></span></span>
        </li>
    <?php endforeach ?>
</ul>
