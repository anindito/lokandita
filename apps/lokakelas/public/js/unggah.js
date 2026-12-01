// Pemeriksaan ukuran berkas SEBELUM dikirim (KONTRAK.md §10 "Upload limits"): kenyamanan saja —
// server tetap menolak di Caddy, PHP dan aplikasi. Tanpa skrip ini berkas yang terlalu besar baru
// ditolak sesudah seluruhnya terkirim, atau sambungannya diputus edge di tengah jalan.
(function () {
    'use strict';
    function periksa(isian) {
        var maks = parseInt(isian.getAttribute('data-maks-byte'), 10);
        var galat = isian.form ? isian.form.querySelector('[data-unggah-galat]') : null;
        var berkas = isian.files && isian.files[0];
        var lebih = !!(berkas && maks > 0 && berkas.size > maks);
        if (galat) {
            galat.textContent = lebih ? isian.getAttribute('data-pesan') : '';
            galat.hidden = !lebih;
        }
        isian.setCustomValidity(lebih ? isian.getAttribute('data-pesan') : '');
        return !lebih;
    }
    document.querySelectorAll('input[type=file][data-maks-byte]').forEach(function (isian) {
        isian.addEventListener('change', function () { periksa(isian); });
        if (isian.form) {
            isian.form.addEventListener('submit', function (e) {
                if (!periksa(isian)) { e.preventDefault(); isian.focus(); }
            });
        }
    });
})();
