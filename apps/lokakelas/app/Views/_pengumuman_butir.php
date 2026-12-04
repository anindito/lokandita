<?php
/**
 * Pengumuman satu pertemuan untuk MAHASISWA. Variabel: $daftar (baris
 * App\Libraries\Pengumuman::daftar yang sudah disaring TERLIHAT di kueri), $kelasId, $dibaca
 * (id pengumuman => true bila sudah dibacanya).
 */
?>
<ul class="grid list-none gap-1 ps-0" data-pengumuman-pertemuan>
    <?php foreach ($daftar as $n): ?>
        <li data-pengumuman-id="<?= (int) $n['id'] ?>">
            <a href="/kelas/<?= (int) $kelasId ?>/pengumuman/<?= (int) $n['id'] ?>" dir="auto"><?= esc($n['judul']) ?></a>
            <span class="redup">(<?= lang('Kelas.pengumuman.satu') ?>)</span>
            <?php if (! isset($dibaca[(int) $n['id']])): ?><span class="lencana keadaan-buka" data-belum-dibaca><?= lang('Kelas.pengumuman.baruTanda') ?></span><?php endif ?>
        </li>
    <?php endforeach ?>
</ul>
