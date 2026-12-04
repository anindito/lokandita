<?php
/**
 * Versi-versi kiriman satu mahasiswa. Variabel: $versi (Tugas::kirimanMilik, terbaru dulu),
 * $alamatBerkas (awalan alamat berkas: …/kiriman — lalu /{versi}/berkas/{urutan}), $staf (bool:
 * staf melihat alamat tautan; mahasiswa melihat tautannya sendiri juga). Untuk kiriman KELOMPOK:
 * $orang (id => nama) — pengirim tiap versi ditampilkan.
 */
use App\Libraries\Berkas\Unggah;
use App\Libraries\Markdown;
use App\Libraries\Materi;
use Lokandita\Auth\Waktu;
?>
<?php foreach ($versi as $i => $v): ?>
    <div class="kartu" data-versi="<?= (int) $v['versi'] ?>">
        <p class="font-bold">
            <?= lang('Kelas.tugas.versiKe', [(int) $v['versi']]) ?>
            <?php if ($i === 0): ?><span class="lencana keadaan-buka" data-versi-terakhir><?= lang('Kelas.tugas.versiTerakhir') ?></span><?php endif ?>
            <?php if ((int) $v['terlambat'] === 1): ?><span class="lencana" data-terlambat><?= lang('Kelas.tugas.keadaan.terlambat') ?></span><?php endif ?>
        </p>
        <p class="redup"><?= lang('Kelas.tugas.dikirimPada') ?> <span class="ltr" data-dikirim-pada><?= esc(Waktu::lokal($v['dikirim_pada'])) ?></span>
            <?php if (isset($orang)): ?> · <?= lang('Kelas.tugas.dikirimOleh') ?> <span data-pengirim><?= esc($orang[$v['user_id']]['nama'] ?? lang('Kelas.akunHilang')) ?></span><?php endif ?></p>
        <?php if ($v['berkas'] !== []): ?>
            <ul data-berkas-kiriman>
                <?php foreach ($v['berkas'] as $b): ?>
                    <li><a href="<?= $alamatBerkas ?>/<?= (int) $v['versi'] ?>/berkas/<?= (int) $b['urutan'] ?>" dir="auto" class="break-all"><?= esc($b['nama_asli']) ?></a>
                        <span class="redup ltr">(<?= esc(strtoupper((string) $b['tipe'])) ?>, <?= esc(Unggah::ukuran((int) $b['byte'])) ?>)</span></li>
                <?php endforeach ?>
            </ul>
        <?php endif ?>
        <?php if ((string) $v['tautan'] !== '' && Materi::tautanSah((string) $v['tautan'])): ?>
            <p><?= lang('Kelas.tugas.tautan') ?>: <a href="<?= esc((string) $v['tautan'], 'attr') ?>" target="_blank" rel="noopener noreferrer" class="ltr break-all" data-tautan-kiriman><?= esc((string) $v['tautan']) ?></a></p>
            <?php if ($staf): ?><p class="petunjuk"><?= lang('Kelas.tugas.tautanPeringatan') ?></p><?php endif ?>
        <?php endif ?>
        <?php if (trim((string) $v['teks']) !== ''): ?>
            <article class="prosa wrap-anywhere overflow-x-auto" dir="auto" data-teks-kiriman><?= Markdown::html((string) $v['teks']) ?></article>
        <?php endif ?>
    </div>
<?php endforeach ?>
