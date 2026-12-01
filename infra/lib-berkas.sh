#!/usr/bin/env bash
# Backup INKREMENTAL berkas LokaKelas (KONTRAK.md §11 "Backup coverage"). Di-source oleh
# infra/backup.sh, infra/uji-restore.sh dan infra/tes-cadangan-berkas.sh; tidak dijalankan sendiri.
# Pemanggil sudah men-source lib.sh (set -euo pipefail, gagal()).
#
# Mengapa bukan arsip penuh seperti foto Portal: berkas LokaKelas diperkirakan 14 GB per semester
# dan tidak mengecil bila dimampatkan; 14 arsip penuh tidak muat di disk (SPEC-LOKAKELAS.md §14).
# Sebuah berkas ditulis SEKALI dengan nama acak dan tidak pernah berubah atau dihapus, jadi:
#
#   <gudang>/<2 heks>/<32 heks>   setiap berkas disimpan SATU kali, selamanya
#   <gudang>/INDEKS               "sha256<TAB>byte<TAB>nama" per berkas; hanya ditambah
#   <backup>/berkas-lokakelas.daftar
#                                 baris INDEKS untuk setiap berkas yang ada di volume saat backup
#                                 itu dibuat. Inilah yang membuat SETIAP backup tetap memulihkan
#                                 setiap berkasnya: daftar + gudang = isi volume saat itu.
#
# Backup hanya menyalin berkas yang belum ada di INDEKS. Retensi menghapus direktori backup lama
# (dump dan daftarnya), TIDAK PERNAH isi gudang.
#
# Volume hanya dibaca lewat `docker exec <kontainer>`: volumenya tidak dipasang ke kontainer lain
# dan direktorinya di host tidak disentuh.

# Nama yang sah di volume: <dua heks pertama kunci>/<kunci 32 heks> — 35 karakter. Diperiksa di
# awk tanpa pengulangan {n}, yang tidak dikenal mawk.
# Berkas uji pemulihan (App\Libraries\Berkas\Penyimpanan::KUNCI_UJI / ISI_UJI): kunci dan isi tetap.
NAMA_BERKAS_UJI='00/00000000000000000000000000000000'
SHA_BERKAS_UJI="$(printf 'Lokandita LokaKelas - berkas uji pemulihan. Bukan data pengguna.\n' | sha256sum | cut -d ' ' -f 1)"

# isi_volume <kontainer> — "nama<TAB>byte" setiap berkas di /srv/berkas, terurut.
# Gagal bila ada yang bukan berkas biasa atau namanya bukan kunci. <akar>/.sementara/ berisi
# berkas yang SEDANG ditulis aplikasi dan dilewati: berkas baru mendapat namanya sesudah lengkap.
isi_volume() {
	local mentah asing
	mentah="$(docker exec "$1" sh -c 'cd /srv/berkas && find . -path ./.sementara -prune -o ! -type d -printf "%y\t%P\t%s\n"')" \
		|| { echo "GAGAL: volume berkas di kontainer $1 tidak dapat dibaca" >&2; return 1; }
	[ -n "$mentah" ] || return 0
	asing="$(awk -F'\t' '
		$1 != "f" { print $2 " (bukan berkas biasa)"; next }
		{ n = $2; if (n !~ /^[0-9a-f][0-9a-f]\/[0-9a-f]+$/ || length(n) != 35 || substr(n, 1, 2) != substr(n, 4, 2)) print n }' <<< "$mentah")"
	if [ -n "$asing" ]; then
		echo "GAGAL: volume berkas memuat nama yang bukan kunci acak: $(head -n 5 <<< "$asing" | tr '\n' ' ')" >&2
		return 1
	fi
	cut -f 2,3 <<< "$mentah" | LC_ALL=C sort
}

# cadang_berkas <kontainer> <gudang> <berkas daftar keluaran>
# Menyalin berkas yang belum ada di INDEKS ke gudang, lalu menulis daftar backup ini.
# Mengisi variabel BERKAS_JUMLAH, BERKAS_BARU, BERKAS_BYTE untuk laporan pemanggil.
cadang_berkas() {
	local k="$1" gudang="$2" keluar="$3" indeks isi perlu masuk sidik_k sidik_h sha nama
	mkdir -p "$gudang"
	chmod 700 "$gudang"
	indeks="$gudang/INDEKS"
	touch "$indeks"
	isi="$(isi_volume "$k")" || return 1
	BERKAS_JUMLAH=0 BERKAS_BARU=0 BERKAS_BYTE=0
	if [ -z "$isi" ]; then
		: > "$keluar"
		return 0
	fi

	# Yang sudah tercatat harus masih berukuran sama: berkas ditulis sekali. Yang belum tercatat = baru.
	perlu="$(awk -F'\t' '
		FILENAME == ARGV[1] { byte[$3] = $2; next }
		!($1 in byte) { print $1; next }
		byte[$1] != $2 { print "GAGAL: berkas " $1 " berubah ukuran sejak dicadangkan (" byte[$1] " -> " $2 " byte); berkas tidak boleh berubah" > "/dev/stderr"; salah = 1 }
		END { exit salah }' "$indeks" - <<< "$isi")" || return 1

	if [ -n "$perlu" ]; then
		masuk="$(mktemp -d "$gudang/.masuk.XXXXXX")"
		# Salin lewat tar dari dalam kontainer; sidik dihitung di KEDUA sisi dan harus sama.
		if ! docker exec -i "$k" tar -C /srv/berkas -cf - -T - <<< "$perlu" | tar -C "$masuk" -xf -; then
			rm -rf "$masuk"
			echo "GAGAL: berkas baru tidak dapat disalin dari kontainer $k" >&2
			return 1
		fi
		sidik_k="$(docker exec -i "$k" sh -c 'cd /srv/berkas && xargs -r sha256sum' <<< "$perlu" | LC_ALL=C sort -k 2)"
		sidik_h="$(cd "$masuk" && xargs -r sha256sum <<< "$perlu" | LC_ALL=C sort -k 2)"
		if [ -z "$sidik_k" ] || [ "$sidik_k" != "$sidik_h" ]; then
			rm -rf "$masuk"
			echo "GAGAL: sidik berkas di salinan berbeda dari yang di volume; tidak ada yang dicatat" >&2
			return 1
		fi
		while read -r sha nama; do
			mkdir -p "$gudang/${nama%/*}"
			if [ -e "$gudang/$nama" ]; then
				# Sisa backup yang terputus sebelum sempat mencatat: harus berkas yang sama.
				cmp -s "$masuk/$nama" "$gudang/$nama" || { rm -rf "$masuk"; echo "GAGAL: $nama sudah ada di gudang dengan isi yang berbeda" >&2; return 1; }
			else
				mv "$masuk/$nama" "$gudang/$nama" && chmod 400 "$gudang/$nama" \
					|| { rm -rf "$masuk"; echo "GAGAL: $nama tidak dapat ditaruh di gudang" >&2; return 1; }
			fi
			printf '%s\t%s\t%s\n' "$sha" "$(stat -c %s "$gudang/$nama")" "$nama" >> "$indeks"
			BERKAS_BARU=$((BERKAS_BARU + 1))
		done <<< "$sidik_k"
		rm -rf "$masuk"
	fi

	# Daftar backup ini: baris INDEKS setiap berkas yang ada di volume sekarang.
	awk -F'\t' 'FILENAME == ARGV[1] { baris[$3] = $0; next } { if (!($1 in baris)) { print "GAGAL: " $1 " tidak tercatat di INDEKS" > "/dev/stderr"; exit 1 } print baris[$1] }' \
		"$indeks" - <<< "$isi" > "$keluar" || return 1
	BERKAS_JUMLAH="$(wc -l < "$keluar")"
	BERKAS_BYTE="$(awk -F'\t' '{ s += $2 } END { print s + 0 }' "$keluar")"
	# Setiap berkas yang didaftar harus benar-benar ada di gudang dengan ukuran itu.
	periksa_berkas "$gudang" "$keluar" cepat
}

# periksa_berkas <gudang> <daftar> [cepat]
# Setiap baris daftar: namanya kunci, berkasnya ada di gudang, ukurannya sama, dan — kecuali
# dengan `cepat` — SHA-256-nya sama dengan yang tercatat. Berkas uji pemulihan harus terdaftar
# dengan isi yang ditetapkan. Mengisi PERIKSA_JUMLAH.
periksa_berkas() {
	local gudang="$1" daftar="$2" cara="${3:-penuh}" salah
	[ -f "$daftar" ] || { echo "GAGAL: daftar berkas tidak ada: $daftar" >&2; return 1; }
	PERIKSA_JUMLAH="$(wc -l < "$daftar")"
	salah="$(awk -F'\t' 'NF != 3 || $1 !~ /^[0-9a-f]+$/ || length($1) != 64 || $2 !~ /^[0-9]+$/ || $3 !~ /^[0-9a-f][0-9a-f]\/[0-9a-f]+$/ || length($3) != 35 || substr($3, 1, 2) != substr($3, 4, 2) { print $3 }' "$daftar")"
	[ -z "$salah" ] || { echo "GAGAL: daftar berkas memuat baris yang bukan <sha256> <byte> <kunci>: $(head -n 3 <<< "$salah" | tr '\n' ' ')" >&2; return 1; }
	awk -F'\t' -v n="$NAMA_BERKAS_UJI" -v s="$SHA_BERKAS_UJI" '$3 == n && $1 == s { ada = 1 } END { exit !ada }' "$daftar" \
		|| { echo "GAGAL: berkas uji pemulihan ($NAMA_BERKAS_UJI) tidak terdaftar atau isinya bukan yang ditetapkan" >&2; return 1; }
	# Ukuran: satu kali find atas gudang, dibandingkan dengan daftar.
	salah="$(awk -F'\t' 'FILENAME == ARGV[1] { byte[$1] = $2; next } !($3 in byte) { print $3 " (tidak ada di gudang)"; next } byte[$3] != $2 { print $3 " (ukuran " byte[$3] ", tercatat " $2 ")" }' \
		<(cd "$gudang" && find . -mindepth 2 -path './.masuk.*' -prune -o -type f -printf '%P\t%s\n') "$daftar")"
	[ -z "$salah" ] || { echo "GAGAL: berkas yang didaftar tidak utuh di gudang: $(head -n 3 <<< "$salah" | tr '\n' ';')" >&2; return 1; }
	[ "$cara" = "cepat" ] && return 0
	salah="$(cd "$gudang" && awk -F'\t' '{ print $1 "  " $3 }' "$daftar" | sha256sum -c --quiet 2>&1 | head -n 3 || true)"
	[ -z "$salah" ] || { echo "GAGAL: isi berkas di gudang berbeda dari yang tercatat: $(tr '\n' ';' <<< "$salah")" >&2; return 1; }
}

# periksa_baris_dokumen <daftar>   (baris dari stdin: "<sha256><TAB><byte><TAB><2 heks>/<kunci>")
# Sejak tahap K3 setiap berkas unggahan punya baris `lokakelas.dokumen`. Setiap baris yang
# diberikan harus punya barisnya di daftar backup itu dengan ukuran dan SHA-256 yang SAMA:
# materi yang diunggah benar-benar ada di backup, dengan isi yang dicatat aplikasi saat menerimanya.
# Mengisi BARIS_JUMLAH. Nol baris diterima (belum ada unggahan) — pemanggil yang mengatakannya.
periksa_baris_dokumen() {
	local daftar="$1" baris hilang
	baris="$(grep . || true)"
	BARIS_JUMLAH="$(grep -c . <<< "$baris" || true)"
	if grep -qvE "^[0-9a-f]{64}	[0-9]+	[0-9a-f]{2}/[0-9a-f]{32}$" <<< "${baris:-$SHA_BERKAS_UJI	65	$NAMA_BERKAS_UJI}"; then
		echo "baris dokumen bukan <sha256> <byte> <kunci>" >&2
		return 1
	fi
	hilang="$(comm -23 <(LC_ALL=C sort <<< "$baris" | grep . || true) <(LC_ALL=C sort "$daftar") | grep -c . || true)"
	if [ "$hilang" != "0" ]; then
		echo "$hilang baris dokumen tidak punya berkasnya di backup ini dengan ukuran dan SHA-256 yang tercatat" >&2
		return 1
	fi
}

# pulihkan_dokumen <gudang> <direktori tujuan>   (baris dari stdin, seperti di atas)
# Benar-benar MEMULIHKAN berkas tiap baris: disalin dari gudang ke direktori tujuan dan SHA-256
# salinannya dibandingkan dengan yang tercatat di baris itu. Mengisi PULIH_JUMLAH.
pulihkan_dokumen() {
	local gudang="$1" tujuan="$2" sha byte nama
	PULIH_JUMLAH=0
	mkdir -p "$tujuan"
	while IFS=$'\t' read -r sha byte nama; do
		[ -n "$sha" ] || continue
		[[ "$nama" =~ ^[0-9a-f]{2}/[0-9a-f]{32}$ ]] || { echo "nama berkas dokumen bukan kunci: $nama" >&2; return 1; }
		cp "$gudang/$nama" "$tujuan/${nama#*/}" 2> /dev/null || { echo "berkas dokumen $nama tidak dapat disalin dari gudang" >&2; return 1; }
		[ "$(wc -c < "$tujuan/${nama#*/}")" = "$byte" ] || { echo "berkas dokumen $nama hasil pemulihan bukan $byte byte" >&2; return 1; }
		[ "$(sha256sum < "$tujuan/${nama#*/}" | cut -d ' ' -f 1)" = "$sha" ] || { echo "berkas dokumen $nama hasil pemulihan berbeda dari SHA-256 yang tercatat di barisnya" >&2; return 1; }
		PULIH_JUMLAH=$((PULIH_JUMLAH + 1))
	done
}
