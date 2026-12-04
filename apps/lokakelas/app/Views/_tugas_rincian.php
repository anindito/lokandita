<?php
/**
 * Ketentuan sebuah tugas untuk dibaca (staf dan mahasiswa). Variabel: $g (baris App\Libraries\Tugas).
 */
use App\Libraries\Tugas;
?>
<dt class="redup"><?= lang('Kelas.tugas.mode') ?></dt>
<dd data-mode="<?= esc($g['mode'], 'attr') ?>"><?= lang('Kelas.tugas.modeNama.' . $g['mode']) ?></dd>
<dt class="redup"><?= lang('Kelas.tugas.bentuk') ?></dt>
<dd data-bentuk><?= lang('Kelas.tugas.bentukNama.' . $g['bentuk']) ?></dd>
<?php if ($g['bentuk'] !== 'TEKS'): ?>
    <dt class="redup"><?= lang('Kelas.tugas.berkasJudul') ?></dt>
    <dd data-ketentuan-berkas><?= lang('Kelas.tugas.berkasKetentuan', [(int) $g['maks_berkas'], strtoupper(implode(', ', Tugas::tipeBoleh($g))), intdiv(\App\Libraries\Berkas\Unggah::MAKS_KIRIMAN, 1024 * 1024)]) ?></dd>
<?php endif ?>
<dt class="redup"><?= lang('Kelas.tugas.skorMaks') ?></dt>
<dd class="ltr" data-skor-maks><?= (int) $g['skor_maks'] ?></dd>
<dt class="redup"><?= lang('Kelas.tugas.terlambatJudul') ?></dt>
<dd><?= lang('Kelas.tugas.terlambatNama.' . ((int) $g['terima_terlambat'] === 1 ? 'ya' : 'tidak')) ?></dd>
