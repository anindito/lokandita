<?php
/**
 * Materi satu pertemuan (atau yang umum) untuk MAHASISWA. Variabel: $daftar (baris
 * App\Libraries\Materi::daftar yang sudah disaring TERLIHAT di kueri), $kelasId.
 * Berkas dan tautan dibuka di tab baru; tautan selalu lewat /buka, yang mengalihkan ke alamat
 * https yang disimpan — alamat itu sendiri tidak pernah menjadi href di halaman mahasiswa.
 */
?>
<ul class="grid list-none gap-1 ps-0" data-materi-saya>
    <?php foreach ($daftar as $m): ?>
        <?php $alamat = '/kelas/' . (int) $kelasId . '/materi/' . (int) $m['id']; ?>
        <li data-materi-id="<?= (int) $m['id'] ?>" data-jenis="<?= esc($m['jenis'], 'attr') ?>">
            <?php if ($m['jenis'] === 'BERKAS'): ?>
                <a href="<?= $alamat ?>/berkas" target="_blank" rel="noopener noreferrer" dir="auto"><?= esc($m['judul']) ?></a>
                <span class="redup ltr">(<?= esc(strtoupper((string) $m['tipe'])) ?>, <?= esc(\App\Libraries\Berkas\Unggah::ukuran((int) $m['byte'])) ?>)</span>
            <?php elseif ($m['jenis'] === 'TAUTAN'): ?>
                <a href="<?= $alamat ?>/buka" target="_blank" rel="noopener noreferrer" dir="auto"><?= esc($m['judul']) ?></a>
                <span class="redup">(<?= lang('Kelas.materi.jenisNama.TAUTAN') ?>)</span>
            <?php else: ?>
                <a href="<?= $alamat ?>" dir="auto"><?= esc($m['judul']) ?></a>
            <?php endif ?>
        </li>
    <?php endforeach ?>
</ul>
