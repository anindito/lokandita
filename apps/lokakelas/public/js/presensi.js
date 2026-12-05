// Lembar presensi (KONTRAK.md §30): menyimpan tiap perubahan satu mahasiswa tanpa memuat ulang
// halaman, dan menampilkan keadaannya di baris itu (menyimpan / tersimpan / gagal). Kenyamanan
// saja: tanpa skrip ini tiap baris tetap tersimpan lewat tombol Simpan-nya. Hak dan jendela
// koreksi diperiksa server pada setiap permintaan.
(function () {
    'use strict';
    var daftar = document.querySelector('[data-lembar]');
    if (!daftar || !window.fetch || !window.FormData) { return; }
    var teks = {
        menyimpan: daftar.getAttribute('data-teks-menyimpan'),
        tersimpan: daftar.getAttribute('data-teks-tersimpan'),
        gagal: daftar.getAttribute('data-teks-gagal')
    };
    daftar.querySelectorAll('form[data-form-presensi]').forEach(function (form) {
        var baris = form.closest('[data-baris]');
        var keadaan = form.querySelector('[data-keadaan]');
        var tombol = form.querySelector('[data-simpan]');
        var catatan = form.querySelector('input[name=keterangan]');
        if (!tombol) { return; } // lembar yang hanya bisa dibaca
        var antre = Promise.resolve();
        tombol.hidden = true;

        function tanda(apa, pesan) {
            baris.setAttribute('data-keadaan-simpan', apa);
            keadaan.textContent = pesan || teks[apa];
            // Bila gagal, tombol Simpan biasa muncul lagi supaya bisa dicoba tanpa skrip.
            tombol.hidden = apa !== 'gagal';
        }
        function sakit() {
            var dipilih = form.querySelector('input[name=status]:checked');
            var ya = !!dipilih && dipilih.value === 'SAKIT';
            if (catatan) {
                if (ya) { catatan.value = ''; }
                catatan.readOnly = ya;
            }
        }
        function kirim() {
            if (!form.querySelector('input[name=status]:checked')) { return; }
            tanda('menyimpan');
            var isi = new FormData(form);
            // Permintaan satu baris dikirim berurutan, supaya pilihan terakhir yang tersimpan terakhir.
            antre = antre.then(function () {
                return fetch(form.action, { method: 'POST', body: isi, credentials: 'same-origin', headers: { Accept: 'application/json' } })
                    .then(function (r) {
                        return r.json().then(function (j) { return { ok: r.ok && j.ok === true, j: j }; }, function () { return { ok: false, j: {} }; });
                    })
                    .then(function (h) {
                        if (h.ok) {
                            baris.setAttribute('data-status-sekarang', h.j.status);
                            tanda('tersimpan');
                        } else {
                            tanda('gagal', h.j.pesan);
                        }
                    }, function () { tanda('gagal'); });
            });
        }
        form.querySelectorAll('input[name=status]').forEach(function (r) {
            r.addEventListener('change', function () { sakit(); kirim(); });
        });
        if (catatan) { catatan.addEventListener('change', kirim); }
        form.addEventListener('submit', function (e) { e.preventDefault(); kirim(); });
        sakit();
    });
})();
