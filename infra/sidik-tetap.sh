#!/usr/bin/env bash
# Sidik dari semua yang TIDAK BOLEH berubah oleh sebuah tahap LokaKelas (SPEC-LOKAKELAS.md §15:
# "LokaKode dan LokaUjian berjalan dengan mahasiswa sungguhan"). Jalankan sebelum dan sesudah
# deploy, lalu bandingkan kedua keluarannya dengan diff: tidak boleh ada baris yang berbeda.
#
#   infra/sidik-tetap.sh > sebelum.txt        (sebelum deploy)
#   infra/sidik-tetap.sh > sesudah.txt        (sesudah deploy)
#   diff sebelum.txt sesudah.txt && echo SAMA
#
# Hanya MEMBACA. Hanya sidik dan jumlah yang dicetak: tidak ada baris data, nama atau nomor induk.
# Yang disidik:
#   1. berkas aplikasi di dalam image yang SEDANG BERJALAN untuk lokakode, lokaujian, portal
#      (kode aplikasi, vendor — termasuk paket bersama — dan aset) — tanpa writable/ dan tanpa label commit;
#   2. hak MySQL setiap pengguna aplikasi selain lokakelas_app;
#   3. bentuk (tabel, kolom, tipe, indeks, kunci asing, view) skema lokakode, lokaujian, portal, roster;
#   4. isi keenam tabel roster — LokaKelas tidak pernah menulis roster;
#   5. baris app_access milik aplikasi SELAIN lokakelas.
# Yang sengaja TIDAK disidik: isi tabel LokaKode dan LokaUjian (berubah setiap kali mahasiswa
# bekerja) dan skema identity selain app_access (login mengubahnya).
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

sql() { docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N --batch'; }

echo "# 1. berkas di image yang berjalan"
for a in lokakode lokaujian portal; do
	gambar="$(docker inspect -f '{{.Image}}' "$a")"
	sidik="$(docker run --rm --network none --entrypoint sh "$gambar" -c \
		"cd /srv/lokandita && find apps/$a -path apps/$a/writable -prune -o -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum | sha256sum | cut -d ' ' -f 1")"
	jumlah="$(docker run --rm --network none --entrypoint sh "$gambar" -c "cd /srv/lokandita && find apps/$a -path apps/$a/writable -prune -o -type f -print | wc -l")"
	echo "$a: $jumlah berkas, sha256 $sidik"
done

echo "# 2. hak MySQL"
for u in auth_app lokakode_app portal_app lokaujian_app identity_reader roster_reader judge_worker; do
	sql <<< "SHOW GRANTS FOR '$u'@'%';" | sed -E "s/IDENTIFIED BY PASSWORD '[^']*'//" | LC_ALL=C sort | sed "s/^/$u: /"
done

echo "# 3. bentuk skema"
for s in lokakode lokaujian portal roster; do
	kolom="$(sql <<< "SELECT table_name, column_name, column_type, is_nullable, COALESCE(column_default,'~'), extra FROM information_schema.columns WHERE table_schema='$s' ORDER BY 1, ordinal_position;" | sha256sum | cut -d ' ' -f 1)"
	indeks="$(sql <<< "SELECT table_name, index_name, seq_in_index, column_name, non_unique FROM information_schema.statistics WHERE table_schema='$s' ORDER BY 1,2,3;" | sha256sum | cut -d ' ' -f 1)"
	kunci="$(sql <<< "SELECT table_name, constraint_name, column_name, COALESCE(referenced_table_schema,'~'), COALESCE(referenced_table_name,'~') FROM information_schema.key_column_usage WHERE table_schema='$s' ORDER BY 1,2,ordinal_position;" | sha256sum | cut -d ' ' -f 1)"
	view="$(sql <<< "SELECT table_name, security_type, definer, view_definition FROM information_schema.views WHERE table_schema='$s' ORDER BY 1;" | sha256sum | cut -d ' ' -f 1)"
	tabel="$(sql <<< "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='$s';")"
	echo "$s: $tabel tabel/view, kolom $kolom, indeks $indeks, kunci $kunci, view $view"
done

echo "# 4. isi tabel roster"
sql <<< "CHECKSUM TABLE roster.academic_years, roster.courses, roster.classes, roster.class_teachers, roster.enrollments, roster.enrollment_moves;"
sql <<< "SELECT 'baris', (SELECT COUNT(*) FROM roster.academic_years), (SELECT COUNT(*) FROM roster.courses), (SELECT COUNT(*) FROM roster.classes), (SELECT COUNT(*) FROM roster.class_teachers), (SELECT COUNT(*) FROM roster.enrollments), (SELECT COUNT(*) FROM roster.enrollment_moves);"

echo "# 5. baris app_access selain lokakelas"
sql <<< "SELECT app, COUNT(*), SUM(enabled), SUM(CRC32(CONCAT_WS('|', user_id, app, enabled, COALESCE(granted_by,''), granted_at))) FROM identity.app_access WHERE app <> 'lokakelas' GROUP BY app ORDER BY CAST(app AS CHAR);"
