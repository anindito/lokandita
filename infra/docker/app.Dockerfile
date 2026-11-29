# Satu Dockerfile untuk semua aplikasi CI4. Konteks build = akar repositori,
# supaya paket bersama packages/lokandita-auth ikut tersalin.
# Dibangun hanya lewat infra/deploy.sh (yang mengisi APP dan GIT_COMMIT).

FROM composer:2.11.2 AS vendor
ARG APP
# infra/tes.sh mengosongkan nilai ini supaya PHPUnit ikut terpasang di image :tes.
ARG COMPOSER_DEV=--no-dev
COPY packages/lokandita-auth /srv/lokandita/packages/lokandita-auth
WORKDIR /srv/lokandita/apps/${APP}
COPY apps/${APP}/composer.json apps/${APP}/composer.lock ./
RUN composer install ${COMPOSER_DEV} --no-interaction --no-progress --no-scripts \
        --optimize-autoloader --ignore-platform-reqs

# Tailwind CSS (SPEC.md §2) dikompilasi di sini, di dalam build, dari berkas biner
# resmi yang versinya dipatok dan sha256-nya diperiksa. Tidak ada yang dijalankan
# di host dan tidak ada CDN. Menaikkan versi: ganti versi DAN sha256 (dari
# sha256sums.txt pada rilis GitHub tailwindlabs/tailwindcss).
FROM php:8.3.36-apache AS gaya
ARG APP
ADD --checksum=sha256:e47695cee3f0d90623a91f3939b08bdee610eb5ad99340adff9d4145b284d6cc --chmod=755 \
    https://github.com/tailwindlabs/tailwindcss/releases/download/v4.3.5/tailwindcss-linux-x64 /usr/local/bin/tailwindcss
COPY packages/lokandita-auth/gaya /srv/lokandita/packages/lokandita-auth/gaya
COPY packages/lokandita-auth/src/Views /srv/lokandita/packages/lokandita-auth/src/Views
COPY apps/${APP}/app/Views /srv/lokandita/apps/${APP}/app/Views
# Gagal bila hasilnya kosong atau masih berisi perintah Tailwind yang belum terkompilasi.
RUN mkdir /keluar \
 && tailwindcss --input /srv/lokandita/packages/lokandita-auth/gaya/lokandita.css --output /keluar/lokandita.css --minify \
 && grep -q 'kartu' /keluar/lokandita.css \
 && ! grep -q -e '@apply' -e '@source' -e '@import' /keluar/lokandita.css

# Monaco editor (SPEC.md §2, §11) untuk halaman soal LokaKode: paket resmi dari
# registry npm, versinya dipatok dan sha256-nya diperiksa; hanya build "min"
# (AMD) yang diambil. Tidak ada Node, tidak ada CDN. Aplikasi lain mendapat
# direktori kosong. Menaikkan versi: ganti versi DAN sha256 (hitung dari berkas
# .tgz; sha1-nya harus sama dengan "shasum" di registry.npmjs.org/monaco-editor/<versi>).
FROM php:8.3.36-apache AS monaco
ARG APP
ADD --checksum=sha256:c280cdcf0b0c13d1a2bf01af958d4387ed06d7f6c918401d00c4adcae1bc72b6 \
    https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.52.2.tgz /tmp/monaco.tgz
RUN mkdir -p /keluar/monaco \
 && if [ "$APP" = "lokakode" ]; then \
        tar -xzf /tmp/monaco.tgz -C /tmp package/min/vs package/LICENSE package/ThirdPartyNotices.txt \
     && mv /tmp/package/min/vs /tmp/package/LICENSE /tmp/package/ThirdPartyNotices.txt /keluar/monaco/ \
     && test -s /keluar/monaco/vs/loader.js && test -s /keluar/monaco/vs/editor/editor.main.js; \
    fi

# Chart.js (SPEC.md §2, §12) untuk grafik analitik LokaKode: sama seperti Monaco — paket
# resmi dari registry npm, versi dipatok, sha256 diperiksa (sha1-nya sama dengan "shasum"
# di registry.npmjs.org/chart.js/<versi>). Hanya satu berkas UMD yang sudah diperkecil,
# yang sudah memuat @kurkle/color; lisensinya MIT dan ikut disalin.
FROM php:8.3.36-apache AS grafik
ARG APP
ADD --checksum=sha256:9345dacdf4bb4c5d40321f4b9aafab6fe676d37a534fc0bc2d17c4c4e29c4f00 \
    https://registry.npmjs.org/chart.js/-/chart.js-4.6.1.tgz /tmp/chart.tgz
RUN mkdir -p /keluar/grafik \
 && if [ "$APP" = "lokakode" ]; then \
        tar -xzf /tmp/chart.tgz -C /tmp package/dist/chart.umd.min.js package/LICENSE.md \
     && mv /tmp/package/dist/chart.umd.min.js /tmp/package/LICENSE.md /keluar/grafik/ \
     && test -s /keluar/grafik/chart.umd.min.js; \
    fi

# Dasar bersama: PHP dengan ekstensinya dan Apache. GD dibangun dengan JPEG, WebP dan AVIF,
# dan exif dipasang, untuk foto pembuka Portal (KONTRAK.md §16): foto dibuka menjadi piksel
# dan ditulis ulang, orientasi EXIF-nya diterapkan dulu.
# upload_max_filesize: unggahan soal JSON sampai 8 MB (SPEC.md §8.3) dan foto sampai 10 MB.
# Batas PHP sengaja lebih longgar daripada batas aplikasi, supaya berkas yang sedikit terlalu
# besar ditolak aplikasi dengan pesan yang jelas, bukan dibuang PHP tanpa penjelasan.
FROM php:8.3.36-apache AS dasar
RUN apt-get update \
 && apt-get install -y --no-install-recommends libicu-dev libzip-dev libpng-dev libjpeg62-turbo-dev libwebp-dev libavif-dev \
 && docker-php-ext-configure gd --with-jpeg --with-webp --with-avif \
 && docker-php-ext-install -j"$(nproc)" intl mysqli pdo_mysql opcache zip gd exif \
 && pecl install redis-6.2.0 \
 && docker-php-ext-enable redis \
 && rm -rf /var/lib/apt/lists/* /tmp/pear \
 && mv "$PHP_INI_DIR/php.ini-production" "$PHP_INI_DIR/php.ini" \
 && printf 'expose_php = Off\ndate.timezone = UTC\nupload_max_filesize = 24M\npost_max_size = 25M\n' > "$PHP_INI_DIR/conf.d/lokandita.ini" \
 && php -r 'foreach (["JPEG Support", "WebP Support", "AVIF Support"] as $k) { gd_info()[$k] || exit(1); } function_exists("exif_read_data") || exit(1);'

COPY infra/docker/apache-app.conf /etc/apache2/sites-available/000-default.conf
RUN sed -i 's/^Listen 80$/Listen 8080/' /etc/apache2/ports.conf \
 && printf 'ServerName localhost\nServerTokens Prod\nServerSignature Off\n' > /etc/apache2/conf-available/zz-lokandita.conf \
 && a2enconf zz-lokandita >/dev/null \
 && a2enmod headers >/dev/null

# Foto pembuka BAWAAN Portal dan gambar Open Graph-nya dibuat di sini, saat build, dari
# docs/branding/foto/hero-portal.jpg dan dengan kode yang sama yang mengolah foto unggahan.
# Aplikasi lain mendapat direktori kosong.
FROM dasar AS foto
ARG APP
COPY docs/branding/foto/hero-portal.jpg infra/docker/foto-bawaan.php apps/portal/app/Libraries/Gambar.php /tmp/foto/
RUN mkdir -p /keluar \
 && if [ "$APP" = "portal" ]; then \
        php /tmp/foto/foto-bawaan.php /tmp/foto/Gambar.php /tmp/foto/hero-portal.jpg /keluar \
     && test -s /keluar/hero/hero-1600.avif && test -s /keluar/hero/hero-480.jpg && test -s /keluar/og-image.jpg; \
    fi

FROM dasar
ARG APP
COPY apps/${APP} /srv/lokandita/apps/${APP}
COPY --from=vendor /srv/lokandita/apps/${APP}/vendor /srv/lokandita/apps/${APP}/vendor
# Aset bersama (CSS, JS) disajikan dari host aplikasi itu sendiri: tidak ada CDN.
COPY packages/lokandita-auth/aset /srv/lokandita/apps/${APP}/public/aset
# Skrip halaman SEB bersama (KONTRAK.md §8), di jalur yang sama di setiap aplikasi: /js/seb.js, /js/seb-periksa.js.
COPY packages/lokandita-auth/js /srv/lokandita/apps/${APP}/public/js
COPY --from=gaya /keluar/lokandita.css /srv/lokandita/apps/${APP}/public/aset/lokandita.css
COPY --from=monaco /keluar/monaco /srv/lokandita/apps/${APP}/public/monaco
COPY --from=grafik /keluar/grafik /srv/lokandita/apps/${APP}/public/grafik
COPY --from=foto /keluar/ /srv/lokandita/apps/${APP}/public/merek/
COPY infra/docker/mulai.sh /usr/local/bin/mulai.sh
# /srv/media: foto unggahan Portal (volume lokandita_portal_media, KONTRAK.md §16). Di luar
# akar dokumen; Apache menyajikannya sebagai berkas statis dan tidak pernah menjalankan PHP di sana.
RUN ln -s /srv/lokandita/apps/${APP} /srv/app \
 && cd /srv/app \
 && mkdir -p writable/cache writable/logs writable/session writable/uploads writable/debugbar \
 && chown -R www-data:www-data writable \
 && mkdir -p /srv/media/hero && chown -R www-data:www-data /srv/media \
 && chmod 755 /usr/local/bin/mulai.sh

# HANYA LokaKelas (KONTRAK.md §9 "File volume", §10 "Upload limits"):
#   /srv/berkas  tempat volume lokandita_lokakelas_berkas dipasang. Di luar akar dokumen dan
#                TIDAK disebut konfigurasi Apache mana pun: tidak ada berkasnya yang dijawab
#                sebagai berkas statis. Image aplikasi lain tidak punya direktori ini.
#   batas unggah materi 50 MB dan kiriman 20 MB per berkas diperiksa aplikasi; batas PHP sengaja
#                di atasnya (64M per berkas, 128M per permintaan) supaya berkas yang sedikit
#                terlalu besar ditolak aplikasi dengan pesannya sendiri. Berkasnya bernama zz-…
#                supaya dibaca SESUDAH lokandita.ini (24M / 25M), yang tetap berlaku bagi auth,
#                lokakode, portal dan lokaujian. Build gagal bila nilainya tidak berlaku.
RUN if [ "$APP" = "lokakelas" ]; then \
        mkdir -p /srv/berkas && chown www-data:www-data /srv/berkas && chmod 750 /srv/berkas \
     && printf 'upload_max_filesize = 64M\npost_max_size = 128M\n' > "$PHP_INI_DIR/conf.d/zz-lokakelas-unggah.ini" \
     && php -r 'ini_get("upload_max_filesize") === "64M" && ini_get("post_max_size") === "128M" || exit(1);'; \
    else \
        php -r 'ini_get("upload_max_filesize") === "24M" && ini_get("post_max_size") === "25M" || exit(1);' \
     && test ! -e /srv/berkas; \
    fi

ARG GIT_COMMIT
ENV LOKANDITA_APP=${APP} \
    LOKANDITA_COMMIT=${GIT_COMMIT} \
    CI_ENVIRONMENT=production

USER www-data
WORKDIR /srv/app
EXPOSE 8080
ENTRYPOINT ["/usr/local/bin/mulai.sh"]
