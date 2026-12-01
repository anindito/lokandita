#!/usr/bin/env bash
# Mode pemeliharaan per host. Bawaan: pemeliharaan menyala (aman).
#
#   infra/pemeliharaan.sh status
#   infra/pemeliharaan.sh <auth|lokakode|portal|lokaujian|lokakelas> on    -> halaman pemeliharaan (503)
#   infra/pemeliharaan.sh <auth|lokakode|portal|lokaujian|lokakelas> off   -> Caddy meneruskan ke aplikasi
#
# Izin gerbang LokaKelas (KONTRAK.md §9 "Edge"): selama lokakelas di pemeliharaan, peramban yang
# membuka tautan izin diteruskan ke aplikasi selama 12 jam; semua orang lain tetap mendapat 503.
#   infra/pemeliharaan.sh lokakelas gerbang         -> membuat rahasianya bila belum ada; TIDAK mencetaknya
#   infra/pemeliharaan.sh lokakelas gerbang-cabut   -> menghapusnya; semua izin yang beredar langsung mati
#
# Berlaku langsung; Caddy memeriksa berkas bendera pada setiap permintaan.
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
BENDERA="$AKAR/infra/caddy/bendera"
GERBANG="$BENDERA/lokakelas.gerbang"

status() {
	for a in "${APLIKASI[@]}"; do
		if sudah_buka "$a"; then s="DIBUKA (diteruskan ke kontainer $a)"; else s="pemeliharaan (503)"; fi
		if [ "$a" = "lokakelas" ] && [ -s "$GERBANG" ]; then s="$s — izin gerbang ADA (cabut: $0 lokakelas gerbang-cabut)"; fi
		printf '%-28s %s\n' "$(host_aplikasi "$a")" "$s"
	done
}

if [ "${1:-}" = "status" ]; then
	status
	exit 0
fi

app="${1:-}"
aksi="${2:-}"
case "$app" in auth | lokakode | portal | lokaujian | lokakelas) ;; *) gagal "pemakaian: $0 status | <auth|lokakode|portal|lokaujian|lokakelas> <on|off>" ;; esac

case "$aksi" in
	on)
		rm -f "${BENDERA:?}/${app:?}.buka"
		;;
	off)
		sehat="$(docker inspect -f '{{.State.Health.Status}}' "$app" 2>/dev/null || true)"
		[ "$sehat" = "healthy" ] || gagal "kontainer $app tidak sehat (status: ${sehat:-tidak ada}); host tidak dibuka"
		touch "$BENDERA/$app.buka"
		;;
	gerbang)
		[ "$app" = "lokakelas" ] || gagal "izin gerbang hanya ada untuk lokakelas"
		if [ ! -s "$GERBANG" ]; then
			# 64 karakter heksadesimal, tanpa baris baru; hanya pemilik berkas yang bisa membacanya di host.
			(umask 077 && printf '%s' "$(openssl rand -hex 32)" > "$GERBANG.baru" && mv "$GERBANG.baru" "$GERBANG")
			# Caddy berjalan sebagai root di kontainernya dan membaca direktori ini lewat mount baca-saja.
			echo "izin gerbang dibuat."
		else
			echo "izin gerbang sudah ada; tidak diubah."
		fi
		echo "Rahasianya TIDAK dicetak di sini. Tautan izin untuk satu peramban (berlaku 12 jam di peramban itu):"
		echo "  https://$(host_aplikasi lokakelas)/_gerbang/\$(cat $GERBANG)"
		echo "Cetak sendiri di terminal Anda:  echo \"https://$(host_aplikasi lokakelas)/_gerbang/\$(cat $GERBANG)\""
		echo "Jangan bagikan tautan itu. Mencabut semua izin: $0 lokakelas gerbang-cabut"
		;;
	gerbang-cabut)
		[ "$app" = "lokakelas" ] || gagal "izin gerbang hanya ada untuk lokakelas"
		rm -f "${GERBANG:?}"
		echo "izin gerbang dicabut: tanpa berkas itu tidak ada peramban yang diteruskan."
		;;
	*) gagal "pemakaian: $0 status | <auth|lokakode|portal|lokaujian|lokakelas> <on|off> | lokakelas <gerbang|gerbang-cabut>" ;;
esac
status
