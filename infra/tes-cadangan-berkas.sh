#!/usr/bin/env bash
# Tes backup inkremental berkas LokaKelas (infra/lib-berkas.sh; KONTRAK.md §11 "Backup coverage"),
# dengan berkas sungguhan di volume Docker sungguhan — tetapi BUKAN volume produksi: volume
# sementara di kontainer sementara tanpa jaringan, dan gudang sementara di host. Volume produksi,
# kontainer lokakelas dan BACKUP_DIR tidak disentuh. Semuanya dibuang sesudahnya.
#
#   infra/tes-cadangan-berkas.sh
#
# Yang dibuktikan, termasuk kasus gagalnya:
#   - backup pertama menyalin semua berkas; backup kedua tidak menyalin apa pun; berkas baru
#     hanya dia yang disalin; backup lama tetap memulihkan tepat berkasnya sendiri;
#   - berkas yang sedang ditulis (.sementara/) dilewati;
#   - nama yang bukan kunci di volume MENGGAGALKAN backup; berkas yang berubah sesudah
#     dicadangkan MENGGAGALKAN backup;
#   - berkas gudang yang rusak, hilang, atau berkas uji yang isinya salah MENGGAGALKAN pemeriksaan;
#   - berkas hasil pemulihan sama byte demi byte dengan yang di volume;
#   - (K3) baris `dokumen` tanpa berkasnya, atau dengan ukuran atau SHA-256 yang lain, MENGGAGALKAN
#     pemeriksaan; berkas dokumen benar-benar disalin keluar dari gudang dan dibandingkan.
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
source "$AKAR/infra/lib-berkas.sh"

IMAGE="${CITRA_TES:-lokandita/lokakelas:aktif}"
docker image inspect "$IMAGE" > /dev/null 2>&1 || IMAGE=lokandita/lokakelas:tes
docker image inspect "$IMAGE" > /dev/null 2>&1 || gagal "image LokaKelas belum ada (infra/deploy.sh lokakelas atau infra/tes.sh lokakelas membuatnya)"

K=lokakelas-uji-cadangan
VOL=lokandita_uji_cadangan_berkas
# Kontainer dan volume kedua, kosong: sasaran pemulihan sungguhan (langkah 4).
K2=lokakelas-uji-pulih
VOL2=lokandita_uji_pulih_berkas
kerja="$(mktemp -d)"
bersih() {
	docker rm -f "$K" "$K2" > /dev/null 2>&1 || true
	docker volume rm "$VOL" "$VOL2" > /dev/null 2>&1 || true
	chmod -R u+w "$kerja" 2> /dev/null || true
	rm -rf "${kerja:?}"
}
trap bersih EXIT
docker rm -f "$K" "$K2" > /dev/null 2>&1 || true
docker volume rm "$VOL" "$VOL2" > /dev/null 2>&1 || true

lulus=0
salah=0
ok() { echo "  LULUS  $*"; lulus=$((lulus + 1)); }
tidak() { echo "  GAGAL  $*"; salah=$((salah + 1)); }
sama() { if [ "$2" = "$3" ]; then ok "$1 ($2)"; else tidak "$1: '$2', seharusnya '$3'"; fi; }
# harus_gagal <keterangan> <kata yang harus ada di pesan> <perintah…>
harus_gagal() {
	local ket="$1" kata="$2" keluar
	shift 2
	if keluar="$("$@" 2>&1)"; then tidak "$ket: diterima, seharusnya ditolak"; return; fi
	if grep -q "$kata" <<< "$keluar"; then ok "$ket: ditolak — $(head -n 1 <<< "$keluar" | cut -c 1-110)"; else tidak "$ket: ditolak dengan pesan lain: $keluar"; fi
}

echo "image: $IMAGE; volume sementara: $VOL; gudang sementara: $kerja/gudang"
docker volume create "$VOL" > /dev/null
docker run -d --name "$K" --network none --entrypoint sleep -v "$VOL:/srv/berkas" "$IMAGE" 3600 > /dev/null

# Berkas ditulis lewat kelas penyimpanan aplikasinya sendiri (tanpa basis data): berkas uji
# pemulihan dan <n> berkas acak berukuran <kb> KiB. Mencetak kunci-kuncinya.
tulis() { # <jumlah> <kb>
	docker exec -e N="$1" -e KB="$2" "$K" php -r '
		require "/srv/app/app/Libraries/Berkas/Penyimpanan.php";
		$g = new App\Libraries\Berkas\Penyimpanan();
		$g->pastikanBerkasUji();
		for ($i = 0; $i < (int) getenv("N"); $i++) {
			$f = tempnam("/tmp", "uji");
			file_put_contents($f, random_bytes((int) getenv("KB") * 1024));
			echo $g->simpan($f)["kunci"], "\n";
			unlink($f);
		}'
}
di_gudang() { find "$kerja/gudang" -mindepth 2 -type f ! -path '*/.masuk.*' | wc -l; }

echo "1. backup pertama: semua berkas disalin"
tulis 5 300 > "$kerja/kunci1"
cadang_berkas "$K" "$kerja/gudang" "$kerja/b1.daftar" || gagal "backup pertama gagal"
sama "berkas terdaftar di backup 1" "$BERKAS_JUMLAH" "6"
sama "berkas baru disalin" "$BERKAS_BARU" "6"
sama "berkas di gudang" "$(di_gudang)" "6"
sama "byte terdaftar" "$BERKAS_BYTE" "$((5 * 300 * 1024 + 65))"
if periksa_berkas "$kerja/gudang" "$kerja/b1.daftar"; then ok "pemeriksaan penuh backup 1: $PERIKSA_JUMLAH berkas utuh (ukuran dan SHA-256)"; else tidak "pemeriksaan penuh backup 1"; fi
sama "mode gudang" "$(stat -c %a "$kerja/gudang")" "700"

echo "2. backup kedua tanpa perubahan: tidak ada yang disalin"
sidik_gudang="$(cd "$kerja/gudang" && find . -type f -exec sha256sum {} + | sort -k 2 | sha256sum)"
cadang_berkas "$K" "$kerja/gudang" "$kerja/b2.daftar" || gagal "backup kedua gagal"
sama "berkas baru disalin" "$BERKAS_BARU" "0"
sama "daftar backup 2 sama dengan backup 1" "$(sha256sum < "$kerja/b2.daftar")" "$(sha256sum < "$kerja/b1.daftar")"
sama "gudang tidak berubah satu byte pun" "$(cd "$kerja/gudang" && find . -type f -exec sha256sum {} + | sort -k 2 | sha256sum)" "$sidik_gudang"

echo "3. dua berkas baru dan satu berkas yang sedang ditulis"
tulis 2 50 > "$kerja/kunci3"
docker exec "$K" sh -c 'mkdir -p /srv/berkas/.sementara && echo setengah-jadi > /srv/berkas/.sementara/ffffffffffffffffffffffffffffffff.abc123'
cadang_berkas "$K" "$kerja/gudang" "$kerja/b3.daftar" || gagal "backup ketiga gagal"
sama "berkas terdaftar di backup 3" "$BERKAS_JUMLAH" "8"
sama "hanya berkas baru yang disalin" "$BERKAS_BARU" "2"
sama "berkas di gudang" "$(di_gudang)" "8"
sama "berkas sementara tidak ikut" "$(grep -c 'ffffffff' "$kerja/b3.daftar" || true)" "0"
if periksa_berkas "$kerja/gudang" "$kerja/b3.daftar"; then ok "pemeriksaan penuh backup 3: $PERIKSA_JUMLAH berkas"; else tidak "pemeriksaan penuh backup 3"; fi
# Backup lama tetap memulihkan tepat berkasnya sendiri.
if periksa_berkas "$kerja/gudang" "$kerja/b1.daftar" && [ "$PERIKSA_JUMLAH" = "6" ]; then ok "backup 1 masih utuh sesudah backup 3: tetap 6 berkas"; else tidak "backup 1 sesudah backup 3"; fi
docker exec "$K" rm -f /srv/berkas/.sementara/ffffffffffffffffffffffffffffffff.abc123

echo "4. pemulihan: berkas dari gudang sama byte demi byte dengan yang di volume"
mkdir "$kerja/pulih"
while IFS=$'\t' read -r _ _ nama; do
	mkdir -p "$kerja/pulih/${nama%/*}"
	cp "$kerja/gudang/$nama" "$kerja/pulih/$nama"
done < "$kerja/b3.daftar"
sama "sidik seluruh berkas hasil pemulihan = volume" \
	"$(cd "$kerja/pulih" && find . -type f -exec sha256sum {} + | sort -k 2 | sha256sum | cut -c 1-16)" \
	"$(docker exec "$K" sh -c 'cd /srv/berkas && find . -path ./.sementara -prune -o -type f -exec sha256sum {} + | sort -k 2 | sha256sum' | cut -c 1-16)"
sama "berkas uji pemulihan terbaca dari hasil pemulihan" "$(cat "$kerja/pulih/$NAMA_BERKAS_UJI")" "Lokandita LokaKelas - berkas uji pemulihan. Bukan data pengguna."

# Pemulihan sungguhan, dengan perintah yang tertulis di docs/RESTORE.md, ke volume KOSONG di
# kontainer kedua: sesudahnya volume itu sama dengan volume asal, dan aplikasinya menemukan
# berkas ujinya. Dijalankan dua kali: yang kedua tidak mengubah apa pun (--skip-old-files).
docker volume create "$VOL2" > /dev/null
docker run -d --name "$K2" --network none --entrypoint sleep -v "$VOL2:/srv/berkas" "$IMAGE" 3600 > /dev/null
sidik_vol() { docker exec "$1" sh -c 'cd /srv/berkas && find . -path ./.sementara -prune -o -type f -exec sha256sum {} + | sort -k 2 | sha256sum' | cut -c 1-16; }
pulihkan() { (cd "$kerja/gudang" && cut -f 3 "$kerja/b3.daftar" | tar -cf - -T - | docker exec -i -u www-data "$K2" tar -C /srv/berkas -xf - --skip-old-files); }
if pulihkan; then ok "perintah pemulihan docs/RESTORE.md berjalan pada volume kosong"; else tidak "perintah pemulihan docs/RESTORE.md gagal"; fi
sama "volume hasil pemulihan = volume asal" "$(sidik_vol "$K2")" "$(sidik_vol "$K")"
sama "berkas hasil pemulihan milik www-data dan tidak bisa ditulis" "$(docker exec "$K2" stat -c '%U %a' "/srv/berkas/$NAMA_BERKAS_UJI")" "www-data 400"
sama "aplikasi menemukan berkas ujinya di volume hasil pemulihan" "$(docker exec "$K2" php -r 'require "/srv/app/app/Libraries/Berkas/Penyimpanan.php"; $h = (new App\Libraries\Berkas\Penyimpanan())->pastikanBerkasUji(); echo $h["baru"] ? "DIBUAT" : "ADA";')" "ADA"
if pulihkan; then ok "pemulihan kedua kalinya diterima"; else tidak "pemulihan kedua kalinya gagal"; fi
sama "pemulihan kedua tidak mengubah apa pun" "$(sidik_vol "$K2")" "$(sidik_vol "$K")"
if cadang_berkas "$K2" "$kerja/gudang2" "$kerja/p.daftar" && [ "$(sort "$kerja/p.daftar" | sha256sum)" = "$(sort "$kerja/b3.daftar" | sha256sum)" ]; then
	ok "backup atas volume hasil pemulihan menghasilkan daftar yang sama dengan backup 3"
else
	tidak "backup atas volume hasil pemulihan berbeda dari backup 3"
fi

echo "5. yang harus GAGAL — pemeriksaan gudang"
korban="$(sed -n 2p "$kerja/b3.daftar" | cut -f 3)"
cp -p "$kerja/gudang/$korban" "$kerja/simpan"
chmod u+w "$kerja/gudang/$korban"
# Satu byte diubah, ukurannya tetap: hanya SHA-256 yang bisa melihatnya.
printf 'X' | dd of="$kerja/gudang/$korban" bs=1 seek=100 conv=notrunc status=none
harus_gagal "satu byte berkas gudang berubah" "berbeda dari yang tercatat" periksa_berkas "$kerja/gudang" "$kerja/b3.daftar"
if periksa_berkas "$kerja/gudang" "$kerja/b3.daftar" cepat 2> /dev/null; then ok "…dan pemeriksaan cepat (ukuran saja) memang tidak melihatnya: karena itu uji restore memakai pemeriksaan penuh"; else tidak "pemeriksaan cepat seharusnya lolos pada ukuran yang sama"; fi
printf 'tambahan' >> "$kerja/gudang/$korban"
harus_gagal "ukuran berkas gudang berubah" "tidak utuh di gudang" periksa_berkas "$kerja/gudang" "$kerja/b3.daftar" cepat
rm -f "$kerja/gudang/$korban"
harus_gagal "berkas gudang hilang" "tidak ada di gudang" periksa_berkas "$kerja/gudang" "$kerja/b3.daftar"
cp -p "$kerja/simpan" "$kerja/gudang/$korban"
if periksa_berkas "$kerja/gudang" "$kerja/b3.daftar"; then ok "sesudah berkasnya dikembalikan, pemeriksaan lulus lagi"; else tidak "pemeriksaan sesudah dikembalikan"; fi
grep -v "$NAMA_BERKAS_UJI" "$kerja/b3.daftar" > "$kerja/tanpa-uji.daftar"
harus_gagal "daftar tanpa berkas uji pemulihan" "berkas uji pemulihan" periksa_berkas "$kerja/gudang" "$kerja/tanpa-uji.daftar"
{ cat "$kerja/b3.daftar"; printf '%s\t5\t../../etc/passwd\n' "$SHA_BERKAS_UJI"; } > "$kerja/asing.daftar"
harus_gagal "daftar dengan nama yang bukan kunci" "bukan <sha256> <byte> <kunci>" periksa_berkas "$kerja/gudang" "$kerja/asing.daftar"

echo "6. yang harus GAGAL — isi volume"
docker exec "$K" sh -c 'echo "<?php echo 1;" > /srv/berkas/00/jahat.php'
harus_gagal "nama yang bukan kunci di volume" "bukan kunci acak" cadang_berkas "$K" "$kerja/gudang" "$kerja/x.daftar"
docker exec "$K" rm -f /srv/berkas/00/jahat.php
docker exec "$K" sh -c 'mkdir -p /srv/berkas/ab && echo x > /srv/berkas/ab/00000000000000000000000000000001'
harus_gagal "kunci di direktori yang salah" "bukan kunci acak" cadang_berkas "$K" "$kerja/gudang" "$kerja/x.daftar"
docker exec "$K" rm -f /srv/berkas/ab/00000000000000000000000000000001
docker exec "$K" ln -s /etc/passwd /srv/berkas/00/00000000000000000000000000000002
harus_gagal "tautan simbolik di volume" "bukan kunci acak" cadang_berkas "$K" "$kerja/gudang" "$kerja/x.daftar"
docker exec "$K" rm -f /srv/berkas/00/00000000000000000000000000000002
ubah="$(head -n 1 "$kerja/kunci1")"
docker exec "$K" sh -c "chmod u+w /srv/berkas/${ubah:0:2}/$ubah && echo tambahan >> /srv/berkas/${ubah:0:2}/$ubah"
sebelum="$(sha256sum < "$kerja/gudang/INDEKS")"
harus_gagal "berkas di volume berubah sesudah dicadangkan" "berubah ukuran" cadang_berkas "$K" "$kerja/gudang" "$kerja/x.daftar"
sama "backup yang gagal tidak mengubah INDEKS" "$(sha256sum < "$kerja/gudang/INDEKS")" "$sebelum"
sama "salinan di gudang tetap isi yang lama" "$(sha256sum < "$kerja/gudang/${ubah:0:2}/$ubah" | cut -d ' ' -f 1)" "$(awk -F'\t' -v n="${ubah:0:2}/$ubah" '$3 == n { print $1 }' "$kerja/gudang/INDEKS")"
sama "tidak ada sisa direktori .masuk di gudang" "$(find "$kerja/gudang" -maxdepth 1 -name '.masuk.*' | wc -l)" "0"

echo "7. baris dokumen (tahap K3): setiap materi unggahan harus ada di backup dengan isi yang tercatat"
# Baris seperti yang dibaca infra/uji-restore.sh dari lokakelas.dokumen hasil restore: di sini
# dibuat dari berkas-berkas unggahan backup 3 (tanpa berkas uji, yang bukan dokumen siapa pun).
grep -v "$NAMA_BERKAS_UJI" "$kerja/b3.daftar" > "$kerja/baris"
if periksa_baris_dokumen "$kerja/b3.daftar" < "$kerja/baris"; then ok "$BARIS_JUMLAH baris dokumen, semuanya punya berkasnya di backup 3"; else tidak "baris dokumen yang benar ditolak"; fi
if pulihkan_dokumen "$kerja/gudang" "$kerja/pulih-dokumen" < "$kerja/baris"; then ok "$PULIH_JUMLAH berkas dokumen dipulihkan dari gudang, SHA-256 sama dengan barisnya"; else tidak "pemulihan berkas dokumen gagal"; fi
satu_baris="$(head -n 1 "$kerja/baris")"
sama "berkas hasil pemulihan sama byte demi byte dengan yang di volume" "$(sha256sum < "$kerja/pulih-dokumen/$(cut -f 3 <<< "$satu_baris" | cut -d / -f 2)" | cut -d ' ' -f 1)" "$(docker exec "$K2" sha256sum "/srv/berkas/$(cut -f 3 <<< "$satu_baris")" | cut -d ' ' -f 1)"
if periksa_baris_dokumen "$kerja/b3.daftar" < /dev/null && [ "$BARIS_JUMLAH" = "0" ]; then ok "nol baris diterima dan dilaporkan sebagai 0 (belum ada unggahan)"; else tidak "nol baris"; fi
# Unggahan sesudah backup 1 tidak ada di backup 1: barisnya tidak boleh lolos terhadap daftar backup 1.
harus_gagal "baris dokumen yang berkasnya tidak ada di backup itu" "tidak punya berkasnya" periksa_baris_dokumen "$kerja/b1.daftar" < "$kerja/baris"
{ cat "$kerja/baris"; printf '%s\t10\tab/abababababababababababababababab\n' "$SHA_BERKAS_UJI"; } > "$kerja/baris-hilang"
harus_gagal "baris dokumen tanpa berkas sama sekali" "1 baris dokumen tidak punya berkasnya" periksa_baris_dokumen "$kerja/b3.daftar" < "$kerja/baris-hilang"
awk -F'\t' 'NR == 1 { $1 = "0000000000000000000000000000000000000000000000000000000000000000" } { print $1 "\t" $2 "\t" $3 }' "$kerja/baris" > "$kerja/baris-sha"
harus_gagal "baris dokumen dengan SHA-256 yang lain dari berkasnya" "1 baris dokumen tidak punya berkasnya" periksa_baris_dokumen "$kerja/b3.daftar" < "$kerja/baris-sha"
harus_gagal "…dan pemulihannya juga ditolak" "berbeda dari SHA-256" pulihkan_dokumen "$kerja/gudang" "$kerja/pulih-sha" < "$kerja/baris-sha"
awk -F'\t' 'NR == 1 { $2 = $2 + 1 } { print $1 "\t" $2 "\t" $3 }' "$kerja/baris" > "$kerja/baris-byte"
harus_gagal "baris dokumen dengan ukuran yang lain dari berkasnya" "1 baris dokumen tidak punya berkasnya" periksa_baris_dokumen "$kerja/b3.daftar" < "$kerja/baris-byte"
printf '%s\t5\t../../etc/passwd\n' "$SHA_BERKAS_UJI" > "$kerja/baris-asing"
harus_gagal "baris dokumen dengan nama yang bukan kunci" "bukan <sha256> <byte> <kunci>" periksa_baris_dokumen "$kerja/b3.daftar" < "$kerja/baris-asing"

echo
echo "tes-cadangan-berkas: $lulus lulus, $salah gagal"
[ "$salah" -eq 0 ] || { echo "tes-cadangan-berkas: GAGAL"; exit 1; }
echo "tes-cadangan-berkas: LULUS"
