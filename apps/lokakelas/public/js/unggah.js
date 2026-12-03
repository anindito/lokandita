// Pemeriksaan ukuran berkas SEBELUM dikirim (KONTRAK.md §10 "Upload limits"): kenyamanan saja —
// server tetap menolak di Caddy, PHP dan aplikasi. Tanpa skrip ini berkas yang terlalu besar baru
// ditolak sesudah seluruhnya terkirim, atau sambungannya diputus edge di tengah jalan.
(function () {
    'use strict';
    function periksa(isian) {
        var maks = parseInt(isian.getAttribute('data-maks-byte'), 10);
        var maksJumlah = parseInt(isian.getAttribute('data-maks-jumlah'), 10);
        var galat = isian.form ? isian.form.querySelector('[data-unggah-galat]') : null;
        var berkas = isian.files ? Array.prototype.slice.call(isian.files) : [];
        var pesan = '';
        if (maksJumlah > 0 && berkas.length > maksJumlah) {
            pesan = isian.getAttribute('data-pesan-jumlah');
        } else if (maks > 0 && berkas.some(function (b) { return b.size > maks; })) {
            pesan = isian.getAttribute('data-pesan');
        }
        if (galat) {
            galat.textContent = pesan;
            galat.hidden = pesan === '';
        }
        isian.setCustomValidity(pesan);
        return pesan === '';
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
