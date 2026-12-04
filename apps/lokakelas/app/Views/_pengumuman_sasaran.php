<?php
/**
 * Sasaran satu pengumuman, sebagai teks. Variabel: $n (baris App\Libraries\Pengumuman).
 */
?>
<?php if ($n['class_id'] === null): ?><?= lang('Kelas.pengumuman.sasaranNama.matkul') ?><?php elseif ($n['pertemuan_nomor'] === null): ?><?= lang('Kelas.pengumuman.sasaranNama.kelas') ?><?php else: ?><?= lang('Kelas.pengumuman.sasaranNama.pertemuan', [(int) $n['pertemuan_nomor']]) ?><?php endif ?>
