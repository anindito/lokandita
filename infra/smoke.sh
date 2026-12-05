#!/usr/bin/env bash
# Uji asap dengan permintaan sungguhan (KONTRAK.md §11). Jalankan setelah
# setiap deploy. Keluar 0 hanya bila semua cek yang AKTIF lulus.
#
# Cek 3–5 membutuhkan LokaAuth (tahap 5) dan cek 6 membutuhkan judge (tahap 7).
# Sampai saat itu keduanya dicetak sebagai "BELUM AKTIF" — bukan lulus.
# Mengaktifkan: ubah angka di bawah menjadi 1 pada tahap yang bersangkutan.
CEK_AUTH_AKTIF=1   # tahap 5: cek 3, 4, 5 — aktif sejak tahap 5
CEK_JUDGE_AKTIF=1  # tahap 7: cek 6 — aktif sejak tahap 7; cek 7 (VALIDATE) sejak tahap 8
# Cek 8 (halaman publik, tahap 11) selalu aktif.

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

lulus=0
gagal_n=0
tunda=0
ok() { echo "  LULUS  $*"; lulus=$((lulus + 1)); }
tidak() { echo "  GAGAL  $*"; gagal_n=$((gagal_n + 1)); }
belum() { echo "  BELUM AKTIF  $*"; tunda=$((tunda + 1)); }

domain="$(nilai_env "$AKAR/infra/.env" DOMAIN)"
kode() { curl -sS -o /dev/null --max-time 15 -w '%{http_code}' "$1" 2>&1 || true; }

echo "0. kontainer aplikasi menjalankan commit HEAD"
head="$(git -C "$AKAR" rev-parse HEAD)"
for a in "${APLIKASI[@]}"; do
	jawab="$(docker exec "$a" curl -fsS --max-time 3 http://127.0.0.1:8080/healthz 2>/dev/null || true)"
	if [ "$(jq -r '.commit' <<< "$jawab" 2>/dev/null)" = "$head" ]; then
		ok "$a -> $jawab"
	else
		tidak "$a seharusnya commit $head, /healthz menjawab: ${jawab:-<tidak ada jawaban>}"
	fi
done

echo "1. setiap host publik menjawab lewat HTTPS dengan sertifikat yang sah"
for a in "${APLIKASI[@]}"; do
	h="$(host_aplikasi "$a")"
	k="$(kode "https://$h/")"
	if sudah_buka "$a"; then
		case "$k" in 2?? | 3??) ok "https://$h/ -> $k (dibuka)" ;; *) tidak "https://$h/ -> $k (dibuka, seharusnya 2xx/3xx)" ;; esac
	else
		if [ "$k" = "503" ]; then ok "https://$h/ -> 503 (halaman pemeliharaan)"; else tidak "https://$h/ -> $k (seharusnya 503 pemeliharaan)"; fi
	fi
done
k="$(curl -sS -o /dev/null --max-time 15 -w '%{http_code} %{redirect_url}' "https://www.$domain/" 2>&1 || true)"
if [ "$k" = "301 https://$domain/" ]; then ok "https://www.$domain/ -> $k"; else tidak "https://www.$domain/ -> $k (seharusnya 301 ke https://$domain/)"; fi

echo "2. /internal/* dijawab 404 dari internet di setiap host"
for h in $(daftar_host); do
	k="$(kode "https://$h/internal/session/touch")"
	if [ "$k" = "404" ]; then ok "https://$h/internal/session/touch -> 404"; else tidak "https://$h/internal/session/touch -> $k (seharusnya 404)"; fi
done

# Dari dalam kontainer klien, dengan token milik kontainer itu sendiri.
# Mencetak hanya kode status dan jenis isi, tidak pernah tokennya.
sentuh() { # <kontainer> <benar|salah>
	docker exec -e MODE="$2" "$1" sh -c '
		token="$AUTH_SERVICE_TOKEN"
		[ "$MODE" = "salah" ] && token="token-yang-salah"
		curl -s --max-time 5 -o /tmp/smoke-body -w "%{http_code}" -X POST \
			-H "Content-Type: application/json" -H "X-Service-Token: $token" \
			-d "{\"sid\":\"sid-palsu-untuk-smoke\"}" "$AUTH_INTERNAL_URL/internal/session/touch"
		if head -c 1 /tmp/smoke-body | grep -q "{"; then echo " json"; else echo " bukan-json"; fi
	' 2>&1 || true
}

echo "3. lokakode, portal dan lokaujian mencapai API internal LokaAuth dengan token masing-masing"
if [ "$CEK_AUTH_AKTIF" = "1" ]; then
	for a in lokakode portal lokaujian; do
		j="$(sentuh "$a" benar)"
		case "$j" in "422 json" | "404 json") ok "$a -> $j" ;; *) tidak "$a -> $j (seharusnya 422, atau 404 berisi JSON; 401 berarti token salah)" ;; esac
	done
else
	belum "menunggu API internal LokaAuth (tahap 5)"
fi

echo "4. token yang salah ditolak 401"
if [ "$CEK_AUTH_AKTIF" = "1" ]; then
	for a in lokakode portal lokaujian; do
		j="$(sentuh "$a" salah)"
		case "$j" in "401 json") ok "$a -> $j" ;; *) tidak "$a -> $j (seharusnya 401)" ;; esac
	done
else
	belum "menunggu API internal LokaAuth (tahap 5)"
fi

echo "5. identity_reader bisa membaca session_identity dan tidak bisa membaca users"
if [ "$CEK_AUTH_AKTIF" = "1" ]; then
	for a in lokakode lokaujian; do
	j="$(docker exec -i "$a" php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('IDENTITY_READER_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$a = $m->query('SELECT 1 FROM session_identity LIMIT 1') !== false ? 'view-terbaca' : 'view-ditolak-' . $m->errno;
$b = $m->query('SELECT 1 FROM users LIMIT 1') === false ? 'users-ditolak-' . $m->errno : 'users-TERBACA';
echo $a, ' ', $b;
PHP
)"
	case "$j" in "view-terbaca users-ditolak-1142") ok "$a: $j" ;; *) tidak "$a: $j" ;; esac
	done
else
	belum "menunggu skema identity dan view-nya (tahap 5)"
fi

echo "6. judge worker berjalan dan satu job RUN sederhana selesai"
if [ "$CEK_JUDGE_AKTIF" = "1" ]; then
	status="$(systemctl --user is-active "$LAYANAN_JUDGE" 2>&1 || true)"
	if [ "$status" = "active" ]; then ok "layanan $LAYANAN_JUDGE: active"; else tidak "layanan $LAYANAN_JUDGE: $status (seharusnya active)"; fi

	denyut="$(denyut_judge)"
	if [ -n "$denyut" ] && [ "$(jq -r '.commit' <<< "$denyut" 2>/dev/null)" = "$head" ]; then
		ok "denyut worker -> $denyut"
	else
		tidak "worker seharusnya commit $head, denyut di Redis: ${denyut:-<tidak ada>}"
	fi

	if linger_aktif; then
		ok "linger aktif: worker tetap hidup tanpa sesi login dan menyala setelah reboot"
	else
		tidak "linger belum aktif: worker mati saat tidak ada sesi login. Pemilik: sudo loginctl enable-linger $(id -un)"
	fi

	# Pekerjaan RUN sungguhan lewat jalur web: baris judge_jobs, Redis, worker, kontainer.
	keluaran="$(docker exec lokakode php spark judge:coba 2>&1)" && kode_coba=0 || kode_coba=$?
	ringkas="$(grep -E '^(\{"job"|judge:coba )' <<< "$keluaran" | tr '\n' ' ')"
	if [ "$kode_coba" = "0" ] && grep -q 'judge:coba LULUS' <<< "$keluaran"; then
		ok "RUN lewat lokakode -> $ringkas"
	else
		tidak "RUN lewat lokakode gagal (kode $kode_coba): ${ringkas:-$(tail -n 3 <<< "$keluaran" | tr '\n' ' ')}"
	fi

else
	belum "menunggu judge worker (tahap 7)"
fi

echo "7. judge memvalidasi satu soal kecil (VALIDATE: generator, konsep, 240 tes)"
if [ "$CEK_JUDGE_AKTIF" = "1" ]; then
	# Soal bawaan, lewat jalur yang sama dengan impor: generator, analisis konsep,
	# mode kelompok, solusi referensi. Tidak ada yang disimpan ke bank soal.
	keluaran="$(docker exec lokakode php spark judge:coba --validasi 2>&1)" && kode_coba=0 || kode_coba=$?
	ringkas="$(grep -E '^(\{"job"|judge:coba )' <<< "$keluaran" | tr '\n' ' ')"
	if [ "$kode_coba" = "0" ] && grep -q 'judge:coba LULUS' <<< "$keluaran"; then
		ok "VALIDATE lewat lokakode -> $ringkas"
	else
		tidak "VALIDATE lewat lokakode gagal (kode $kode_coba): ${ringkas:-$(tail -n 3 <<< "$keluaran" | tr '\n' ' ')}"
	fi

	sisa="$(docker ps -a --filter label=lokandita.judge=true --filter label=lokandita.judge.instans=lokakode --format '{{.Names}}' | wc -l)"
	if [ "$sisa" = "0" ]; then ok "tidak ada kontainer judge yang tertinggal"; else tidak "$sisa kontainer judge tertinggal"; fi
else
	belum "menunggu judge worker (tahap 7)"
fi

echo "8. halaman publik terbuka dan beranda mengarah ke LokaAuth (tahap 11)"
# Ditanyakan langsung ke kontainer aplikasi dari kontainer aplikasi lain, dengan header yang
# dikirim Caddy, supaya cek ini juga berjalan selagi host-nya masih pemeliharaan.
# tanya <kontainer penanya> <kontainer tujuan> <jalur>  ->  "<status> <tujuan redirect>"
tanya() { docker exec "$1" curl -sS -o /tmp/smoke-publik --max-time 10 -H 'X-Forwarded-Proto: https' -w '%{http_code} %{redirect_url}' "http://$2:8080$3" 2>&1 || true; }
isi() { docker exec "$1" cat /tmp/smoke-publik 2>/dev/null || true; }
login_url="$(nilai_env "$AKAR/apps/portal/.env" AUTH_LOGIN_URL)"
for pasangan in "lokakode portal" "portal lokakode"; do
	read -r penanya a <<< "$pasangan"
	url="$(nilai_env "$AKAR/apps/$a/.env" APP_URL)"
	j="$(tanya "$penanya" "$a" /)"
	if [ "$j" = "200 " ] && isi "$penanya" | grep -q '<meta name="robots" content="index, follow">'; then
		ok "$a GET / tanpa cookie -> 200, halaman publik yang boleh diindeks"
	else
		tidak "$a GET / tanpa cookie -> '$j' (seharusnya 200 dengan robots index, follow)"
	fi
	j="$(tanya "$penanya" "$a" /beranda)"
	harap="302 $login_url?next=$(jq -rn --arg u "$url/beranda" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "$a GET /beranda tanpa cookie -> $j"; else tidak "$a GET /beranda tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
j="$(tanya lokakode portal /privasi)"
if [ "$j" = "200 " ]; then ok "portal GET /privasi -> 200"; else tidak "portal GET /privasi -> '$j' (seharusnya 200)"; fi

echo "9. foto pembuka Portal (tahap 11c, KONTRAK.md §16)"
# Foto yang ditunjuk halaman depan (bawaan atau unggahan) harus benar-benar terjawab sebagai gambar.
tanya lokakode portal / > /dev/null
foto="$(isi lokakode | grep -o '<source type="image/avif" srcset="[^" ]*' | head -n 1 | sed 's/.*srcset="//; s/&amp;/\&/g')"
if [ -n "$foto" ]; then
	j="$(docker exec lokakode curl -sS -o /dev/null --max-time 10 -w '%{http_code} %{content_type}' "http://portal:8080$foto" 2>&1 || true)"
	if [ "$j" = "200 image/avif" ]; then ok "portal: foto pembuka halaman depan ($foto) -> $j"; else tidak "portal: foto pembuka $foto -> '$j' (seharusnya 200 image/avif)"; fi
else
	tidak "portal: halaman depan tidak memuat <source type=\"image/avif\"> untuk foto pembuka"
fi
j="$(docker exec lokakode curl -sS -o /dev/null --max-time 10 -w '%{http_code}' "http://portal:8080/media/hero/smoke.php" 2>&1 || true)"
if [ "$j" = "403" ]; then ok "portal: /media/ hanya menjawab berkas foto buatan server (smoke.php -> 403)"; else tidak "portal: /media/hero/smoke.php -> '$j' (seharusnya 403)"; fi

echo "10. Safe Exam Browser (tahap 10a, KONTRAK.md §8)"
# Halaman petunjuk dan halaman periksa terjawab, dan keadaan penegakan yang BERJALAN di kontainer
# sama dengan yang tertulis di apps/lokakode/.env. Keadaan "disabled" lulus, tetapi disebut jelas.
seb_env="$(nilai_env "$AKAR/apps/lokakode/.env" SEB_ENFORCEMENT)"
seb_jalan="$(docker exec lokakode printenv SEB_ENFORCEMENT 2>/dev/null || true)"
j="$(tanya portal lokakode /seb)"
case "$seb_jalan" in enabled) harap_keadaan=berlaku ;; disabled) harap_keadaan=belum ;; *) harap_keadaan=tidak-sah ;; esac
if [ "$j" = "200 " ] && isi portal | grep -q "data-seb-keadaan=\"$harap_keadaan\""; then
	ok "lokakode GET /seb -> 200, halaman petunjuk menyebut keadaan '$harap_keadaan'"
else
	tidak "lokakode GET /seb -> '$j' atau keadaan di halaman bukan '$harap_keadaan'"
fi
j="$(tanya portal lokakode /seb/periksa)"
if [ "$j" = "200 " ] && isi portal | grep -q 'data-seb-periksa="tanpa_'; then
	ok "lokakode GET /seb/periksa tanpa header SEB -> 200, melaporkan tidak ada header atau konfigurasi"
else
	tidak "lokakode GET /seb/periksa -> '$j' (seharusnya 200 dengan hasil tanpa_header atau tanpa_konfigurasi)"
fi
if [ -n "$seb_jalan" ] && [ "$seb_jalan" = "$seb_env" ]; then
	if [ "$seb_jalan" = "disabled" ]; then
		ok "SEB_ENFORCEMENT=disabled di .env dan di kontainer — PERINGATAN: MODE UJI, mahasiswa TIDAK diwajibkan memakai SEB"
	else
		ok "SEB_ENFORCEMENT=$seb_jalan di .env dan di kontainer: mahasiswa wajib memakai SEB"
	fi
else
	tidak "SEB_ENFORCEMENT di kontainer ('$seb_jalan') berbeda dari apps/lokakode/.env ('$seb_env'): deploy ulang lokakode"
fi

echo "11. integritas dan komunikasi (tahap 10b, KONTRAK.md §17)"
# Tabelnya ada di skema yang sungguhan (migrasi sudah berjalan), rute barunya terdaftar di kode yang
# BERJALAN (tanpa cookie: dialihkan ke login, bukan 404), dan halaman ketentuan memuat kalimat barunya.
tabel="$(docker exec mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = '"'"'lokakode'"'"' AND table_name IN ('"'"'notifications'"'"', '"'"'clarifications'"'"', '"'"'announcements'"'"')"' 2>/dev/null || true)"
if [ "$tabel" = "3" ]; then ok "skema lokakode punya notifications, clarifications, announcements"; else tidak "skema lokakode: $tabel dari 3 tabel tahap 10b ada (migrasi belum berjalan?)"; fi
url_kode="$(nilai_env "$AKAR/apps/lokakode/.env" APP_URL)"
for jalur in /notifikasi /pengumuman /kelas/1/integritas /kelas/1/klarifikasi /kelas/1/pengumuman; do
	j="$(tanya portal lokakode "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url_kode$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokakode GET $jalur tanpa cookie -> 302 ke login"; else tidak "lokakode GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
j="$(tanya lokakode portal /ketentuan)"
if [ "$j" = "200 " ] && isi lokakode | grep -q 'jauh lebih cepat daripada ketikan orang'; then
	ok "portal GET /ketentuan -> 200, memuat kalimat tentang ketikan tak wajar"
else
	tidak "portal GET /ketentuan -> '$j' atau tidak memuat kalimat tentang ketikan tak wajar (bila teksnya diubah lewat /admin/teks, tambahkan kalimat itu di sana)"
fi
# Sejak LokaUjian tahap U6: halaman privasi menyebut LokaUjian dan penyimpanan jawaban ujian.
j="$(tanya lokakode portal /privasi)"
if [ "$j" = "200 " ] && isi lokakode | grep -q 'Data ujian di LokaUjian' && isi lokakode | grep -q 'tidak dihapus secara otomatis'; then
	ok "portal GET /privasi -> 200, menyebut LokaUjian dan penyimpanan jawaban ujian"
else
	tidak "portal GET /privasi -> '$j' atau tidak menyebut LokaUjian dan penyimpanan jawaban (bila teksnya diubah lewat /admin/teks, tambahkan di sana)"
fi

echo "12. merek (KONTRAK.md §16 \"Brand files\")"
# Setiap situs menyajikan ikon, manifest dan logo kepalanya dari kode yang BERJALAN; halaman depan
# Portal memuat keenam kartu aplikasi dalam urutannya; nama lama "LokaAuth" tidak tampil — juga
# tidak lewat teks pengganti dari /admin/teks.
for pasangan in "lokakode auth" "lokakode portal" "portal lokakode" "portal lokaujian" "portal lokakelas"; do
	read -r penanya a <<< "$pasangan"
	kurang=""
	for jalur in /favicon.ico /merek/icon-16.png /merek/icon-32.png /merek/icon-180.png /merek/icon-192.png /merek/icon-512.png /merek/logo-terang.webp /merek/logo-gelap.webp; do
		j="$(tanya "$penanya" "$a" "$jalur")"
		[ "$j" = "200 " ] || kurang="$kurang $jalur($j)"
	done
	j="$(tanya "$penanya" "$a" /merek/site.webmanifest)"
	if [ "$j" != "200 " ] || ! isi "$penanya" | jq -e '.name and (.icons | length == 2)' > /dev/null 2>&1; then kurang="$kurang /merek/site.webmanifest($j)"; fi
	if [ -z "$kurang" ]; then ok "$a: favicon, ikon 16/32/180/192/512, logo kepala dan manifest terjawab"; else tidak "$a: berkas merek tidak terjawab:$kurang"; fi
done
tanya lokakode portal / > /dev/null
kartu="$(isi lokakode | grep -o 'data-aplikasi="[a-z]*"' | sed 's/.*="//; s/"//' | tr '\n' ' ')"
if [ "$kartu" = "lokakode lokaujian lokakelas lokasiber lokaretas lokadata " ]; then ok "portal GET /: enam kartu aplikasi dalam urutannya"; else tidak "portal GET /: kartu aplikasi '$kartu'"; fi
# Sejak LokaUjian tahap U6 kartu LokaUjian adalah tautan ke host-nya (KONTRAK.md §16).
if isi lokakode | grep -q "<a class=\"kartu-aplikasi\" href=\"https://$(host_aplikasi lokaujian)/\" data-aplikasi=\"lokaujian\">"; then ok "portal GET /: kartu LokaUjian bertaut ke https://$(host_aplikasi lokaujian)/"; else tidak "portal GET /: kartu LokaUjian bukan tautan ke https://$(host_aplikasi lokaujian)/"; fi
sisa=""
for jalur in / /tentang /privasi /ketentuan; do
	tanya lokakode portal "$jalur" > /dev/null
	if isi lokakode | grep -qi 'lokaauth'; then sisa="$sisa $jalur"; fi
done
tanya portal lokakode / > /dev/null
if isi portal | grep -qi 'lokaauth'; then sisa="$sisa lokakode:/"; fi
if [ -z "$sisa" ]; then ok "halaman publik tidak memuat nama lama LokaAuth"; else tidak "nama lama LokaAuth masih tampil di:$sisa (bila dari /admin/teks, betulkan di sana)"; fi

echo "19. MySQL mengizinkan sekurangnya 500 sambungan (KONTRAK.md §9)"
maks="$(docker exec mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N -e "SELECT @@global.max_connections"' 2> /dev/null || true)"
if [[ "$maks" =~ ^[0-9]+$ ]] && [ "$maks" -ge 500 ]; then ok "max_connections = $maks"; else tidak "max_connections = '${maks:-tidak terbaca}' (seharusnya >= 500; infra/compose.yml)"; fi

echo "13. view roster (KONTRAK.md §18): lokaujian membaca kelima view sebagai roster_reader, dan tidak lebih"
# Dari dalam kontainer lokaujian, lewat ROSTER_READER_DSN miliknya — sejak tahap A1 skema inti
# `roster`. Hanya jumlah baris yang dicetak.
j="$(docker exec -i lokaujian php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('ROSTER_READER_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$n = [];
foreach (['roster_academic_years', 'roster_courses', 'roster_classes', 'roster_class_teachers', 'roster_enrollments'] as $v) {
    $r = $m->query("SELECT COUNT(*) FROM $v");
    $n[] = $r === false ? 'ditolak-' . $m->errno : $r->fetch_row()[0];
}
$tolak = [];
foreach (['SELECT 1 FROM enrollments LIMIT 1', 'SELECT 1 FROM submissions LIMIT 1', "INSERT INTO roster_classes (course_id, academic_year_id, name) VALUES (1, 1, 'smoke')"] as $q) {
    $tolak[] = $m->query($q) === false ? $m->errno : 'DITERIMA';
}
echo $u['user'], ' ', implode(',', $n), ' ', implode(',', $tolak);
PHP
)"
read -r siapa hitung tolak <<< "$j"
# Jumlah yang sama ditanyakan lewat lokakode, dengan nama lama tabelnya (sejak tahap A1 view
# di atas tabel inti): kedua aplikasi melihat roster yang sama.
tabel="$(docker exec -i lokakode php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('DB_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$n = [];
foreach (['academic_years', 'courses', 'classes', 'class_teachers', 'enrollments'] as $t) { $n[] = $m->query("SELECT COUNT(*) FROM $t")->fetch_row()[0]; }
echo implode(',', $n);
PHP
)"
if [ "$siapa" = "roster_reader" ] && [[ "$hitung" =~ ^[0-9]+(,[0-9]+){4}$ ]]; then
	ok "roster_reader membaca kelima view (tahun, mata kuliah, kelas, pengajar, pendaftaran): $hitung baris"
else
	tidak "lokaujian tidak bisa membaca view roster: '$j' (ROSTER_READER_DSN harus menunjuk skema roster; lihat infra/mysql-pindah-roster.sh status)"
fi
if [ "$tolak" = "1142,1142,1142" ]; then ok "roster_reader ditolak membaca tabel enrollments dan submissions, dan ditolak menulis ke view (1142)"; else tidak "roster_reader seharusnya ditolak tiga kali (1142,1142,1142): '$tolak'"; fi
if [ -n "$hitung" ] && [ "$hitung" = "$tabel" ]; then ok "jumlah baris tiap view sama dengan tabelnya, ditanyakan lewat lokakode"; else tidak "jumlah baris view ($hitung) berbeda dari tabelnya ($tabel)"; fi

echo "20. roster di inti Lokandita (tahap A1 dan A2, KONTRAK.md §18)"
# Ditanyakan sebagai root MySQL: letak tabel, view nama lama, kunci asing lintas skema, dan hak —
# persis yang disebut kontrak, tidak lebih. Hanya angka dan nama obyek yang dicetak.
mysql_root() { docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N' 2> /dev/null || true; }
enam="'academic_years','courses','classes','class_teachers','enrollments','enrollment_moves'"
letak="$(mysql_root <<SQL
SELECT CONCAT_WS(',',
 (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='roster' AND table_type='BASE TABLE' AND table_name IN ($enam)),
 (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='roster' AND table_type='BASE TABLE'),
 (SELECT COUNT(*) FROM information_schema.views WHERE table_schema='lokakode' AND security_type='INVOKER' AND table_name IN ($enam)),
 (SELECT COUNT(*) FROM information_schema.views WHERE table_schema='lokakode'),
 (SELECT COUNT(*) FROM information_schema.views WHERE table_schema='roster' AND security_type='DEFINER' AND definer='auth_app@%' AND table_name LIKE 'roster\\_%'),
 (SELECT COUNT(*) FROM information_schema.views WHERE table_schema='roster'));
SQL
)"
if [ "$letak" = "6,6,6,6,5,5" ]; then
	ok "enam tabel roster di skema roster; di lokakode keenam nama lama adalah view (INVOKER) dan tidak ada view lain; lima view kontrak di roster"
else
	tidak "letak roster: '$letak' (seharusnya 6,6,6,6,5,5 = tabel roster, semua tabel di roster, view nama lama, semua view di lokakode, view kontrak, semua view di roster)"
fi
kunci="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.referential_constraints WHERE constraint_schema='lokakode' AND unique_constraint_schema='roster';")"
if [ "$kunci" = "6" ]; then ok "enam kunci asing tabel LokaKode menunjuk ke roster.classes dan roster.courses"; else tidak "kunci asing dari lokakode ke roster: '$kunci' (seharusnya 6)"; fi
hak="$(mysql_root <<SQL
SELECT CONCAT_WS(',',
 (SELECT COUNT(*) FROM information_schema.table_privileges WHERE table_schema='roster' AND grantee="'lokakode_app'@'%'" AND privilege_type='SELECT' AND table_name IN ($enam)),
 (SELECT COUNT(*) FROM information_schema.table_privileges WHERE table_schema='roster' AND grantee="'roster_reader'@'%'" AND privilege_type='SELECT' AND table_name LIKE 'roster\\_%'),
 (SELECT COUNT(*) FROM information_schema.table_privileges WHERE table_schema='roster'),
 (SELECT COUNT(*) FROM information_schema.table_privileges WHERE grantee="'roster_reader'@'%'" AND table_schema NOT IN ('roster','roster_test')),
 (SELECT COUNT(*) FROM information_schema.schema_privileges WHERE table_schema IN ('roster','roster\\_test') AND grantee <> "'auth_app'@'%'"),
 (SELECT COUNT(*) FROM information_schema.column_privileges WHERE table_schema='roster'));
SQL
)"
if [ "$hak" = "6,5,11,0,0,0" ]; then
	ok "hak di skema roster: lokakode_app SELECT saja pada enam tabel (tahap A2), roster_reader SELECT pada lima view, tidak ada hak lain; hanya auth_app berhak atas skemanya"
else
	tidak "hak di skema roster: '$hak' (seharusnya 6,5,11,0,0,0; jalankan infra/mysql-pindah-roster.sh pasang lokakode) = lokakode_app, roster_reader, semua hak tabel, hak roster_reader di skema lain, hak skema selain auth_app, hak kolom)"
fi
skema_dsn="$(docker exec lokaujian sh -c 'printf %s "${ROSTER_READER_DSN##*/}"' 2> /dev/null || true)"
if [ "$skema_dsn" = "roster" ]; then ok "ROSTER_READER_DSN di kontainer lokaujian menunjuk skema roster"; else tidak "ROSTER_READER_DSN di kontainer lokaujian menunjuk skema '$skema_dsn' (seharusnya roster)"; fi
jadwal_dsn="$(docker exec lokaujian-jadwal sh -c 'printf %s "${ROSTER_READER_DSN##*/}"' 2> /dev/null || true)"
if [ "$jadwal_dsn" = "roster" ]; then ok "ROSTER_READER_DSN di kontainer lokaujian-jadwal menunjuk skema roster"; else tidak "ROSTER_READER_DSN di kontainer lokaujian-jadwal menunjuk skema '$jadwal_dsn' (seharusnya roster)"; fi

echo "21. roster dikelola di Akun Lokandita (tahap A2, KONTRAK.md §18)"
# Halaman roster ada di kode LokaAuth yang berjalan dan tidak terbuka tanpa masuk: tanpa cookie
# setiap alamatnya mengarah ke halaman login dengan next ke alamat itu sendiri.
url_auth="$(nilai_env "$AKAR/apps/auth/.env" APP_URL)"
for jalur in /admin/roster /admin/tahun-ajaran /admin/tahun-ajaran/baru /admin/mata-kuliah /admin/mata-kuliah/1 /admin/kelas/1; do
	j="$(curl -sS -o /dev/null --max-time 15 -w '%{http_code} %{redirect_url}' "$url_auth$jalur" 2>&1 || true)"
	harap="302 $url_auth/login?next=$(jq -rn --arg u "$url_auth$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "auth GET $jalur tanpa cookie -> $j"; else tidak "auth GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
skema_roster="$(docker exec auth printenv ROSTER_SCHEMA 2> /dev/null || true)"
if [ "$skema_roster" = "roster" ]; then ok "ROSTER_SCHEMA di kontainer auth adalah roster"; else tidak "ROSTER_SCHEMA di kontainer auth: '$skema_roster' (seharusnya roster; lihat apps/auth/.env lalu deploy ulang auth)"; fi
# Hanya Akun Lokandita yang menulis roster. Dari dalam kontainer lokakode, dengan DB_DSN miliknya,
# keenam tabel terbaca dan setiap penulisan ditolak MySQL (1142 atau 1356). Pernyataan ujinya memakai
# WHERE 1 = 0: seandainya hak itu masih ada pun, tidak ada baris yang berubah.
tulis="$(docker exec -i lokakode php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('DB_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$baca = 0;
foreach (['academic_years', 'courses', 'classes', 'class_teachers', 'enrollments', 'enrollment_moves'] as $t) {
    $baca += $m->query("SELECT COUNT(*) FROM $t") === false ? 0 : 1;
}
$tolak = [];
foreach ([
    "UPDATE academic_years SET label = label WHERE 1 = 0",
    "UPDATE courses SET name = name WHERE 1 = 0",
    "UPDATE classes SET name = name WHERE 1 = 0",
    "DELETE FROM class_teachers WHERE 1 = 0",
    "UPDATE enrollments SET status = status WHERE 1 = 0",
    "DELETE FROM enrollment_moves WHERE 1 = 0",
    "INSERT INTO class_teachers (class_id, user_id, assigned_by, assigned_at) SELECT class_id, user_id, assigned_by, assigned_at FROM class_teachers WHERE 1 = 0",
    "UPDATE roster.enrollments SET status = status WHERE 1 = 0",
] as $q) {
    $tolak[] = $m->query($q) === false ? $m->errno : 'DITERIMA';
}
echo $u['user'], ' ', $baca, ' ', implode(',', $tolak);
PHP
)"
# Lewat nama lama (view INVOKER) penolakannya 1142 atau 1356, tergantung pernyataannya; langsung ke inti 1142.
if [[ "$tulis" =~ ^lokakode_app\ 6\ ((1142|1356),){7}1142$ ]]; then
	ok "lokakode_app membaca keenam tabel roster dan ditolak menulis ke semuanya, lewat nama lama maupun langsung: $tulis"
else
	tidak "lokakode_app seharusnya membaca 6 tabel dan ditolak 8 kali (1142 atau 1356): '$tulis' (infra/mysql-pindah-roster.sh pasang lokakode)"
fi
# Alamat lama pengelolaan roster di LokaKode tidak lagi melayani halaman: tanpa cookie ke login seperti
# rute lain; perintah yang menulis roster dari berkas ada di kontainer auth dan tidak ada di lokakode.
perintah="$(docker exec auth php spark list 2> /dev/null | grep -c -E '^\s+data:(pengajar|pendaftaran)\s' || true),$(docker exec lokakode php spark list 2> /dev/null | grep -c -E '^\s+data:(pengajar|pendaftaran)\s' || true)"
if [ "$perintah" = "2,0" ]; then ok "spark data:pengajar dan data:pendaftaran ada di auth dan tidak ada di lokakode"; else tidak "perintah roster dari berkas: '$perintah' (seharusnya 2 di auth, 0 di lokakode)"; fi
# Riwayat audit roster satu (infra/mysql-salin-audit-roster.sh): setiap baris roster lama LokaKode
# punya salinannya di identity.audit_log dengan app = roster. Hanya jumlah yang dicetak.
salin="$("$AKAR/infra/mysql-salin-audit-roster.sh" hitung lokakode 2>&1 || true)"
if [[ "$salin" =~ audit_log:\ ([0-9]+)\ \(sudah\ disalin:\ ([0-9]+)\) ]] && [ "${BASH_REMATCH[1]}" = "${BASH_REMATCH[2]}" ]; then
	ok "riwayat audit roster satu: ${BASH_REMATCH[1]} baris roster lama LokaKode, ${BASH_REMATCH[2]} sudah ada di identity.audit_log (app = roster)"
else
	tidak "riwayat audit roster belum disalin seluruhnya: '$salin' (SETUJU=produksi infra/mysql-salin-audit-roster.sh salin lokakode)"
fi

echo "14. jalan masuk LokaUjian (tahap U1, KONTRAK.md §19)"
# Ditanyakan seperti cek 8: langsung ke kontainer lokaujian dari kontainer portal, dengan header
# yang dikirim Caddy, supaya cek ini juga berjalan selagi host-nya masih pemeliharaan.
url="$(nilai_env "$AKAR/apps/lokaujian/.env" APP_URL)"
login_url="$(nilai_env "$AKAR/apps/lokaujian/.env" AUTH_LOGIN_URL)"
j="$(tanya portal lokaujian /)"
if [ "$j" = "200 " ] && isi portal | grep -q '<meta name="robots" content="noindex, nofollow">' && isi portal | grep -q 'href="/beranda"'; then
	ok "lokaujian GET / tanpa cookie -> 200, halaman depan dengan tombol Masuk, tidak untuk diindeks"
else
	tidak "lokaujian GET / tanpa cookie -> '$j' (seharusnya 200 dengan robots noindex dan tautan ke /beranda)"
fi
# Tanpa cookie setiap halaman bersesi mengarah ke LokaAuth dengan next ke alamat itu sendiri:
# rutenya ada di kode yang berjalan, dan tidak ada yang terbuka tanpa masuk.
for jalur in /beranda /mata-kuliah /mata-kuliah/1 /kelas/1; do
	j="$(tanya portal lokaujian "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done

echo "15. gambar soal LokaUjian (tahap U2, KONTRAK.md §20)"
# Gambar soal bukan berkas statis: di bawah /media/ Apache menjawab 403 apa pun namanya, dan
# satu-satunya jalan keluarnya, /gambar/<kunci>, meminta masuk lebih dulu. Ditanyakan seperti cek 8.
for jalur in /media/soal/smoke.png /media/soal/smoke.php; do
	j="$(tanya portal lokaujian "$jalur")"
	if [ "$j" = "403 " ]; then ok "lokaujian GET $jalur -> 403 (bukan berkas statis)"; else tidak "lokaujian GET $jalur -> '$j' (seharusnya 403)"; fi
done
jalur="/gambar/00000000000000000000000000000000"
j="$(tanya portal lokaujian "$jalur")"
harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
# Rute bank soal dan draf ujian ada di kode yang berjalan, dan tidak terbuka tanpa masuk.
for jalur in /mata-kuliah/1/bank /mata-kuliah/1/ujian; do
	j="$(tanya portal lokaujian "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
# Volume gambar terpasang: tanpa volume, gambar hilang pada deploy berikutnya.
vol="$(docker inspect -f '{{range .Mounts}}{{if eq .Destination "/srv/media"}}{{.Name}}{{end}}{{end}}' lokaujian 2> /dev/null || true)"
if [ "$vol" = "lokandita_lokaujian_media" ]; then ok "lokaujian: /srv/media adalah volume $vol"; else tidak "lokaujian: /srv/media bukan volume lokandita_lokaujian_media ('$vol')"; fi

echo "16. penjadwal LokaUjian (tahap U3, KONTRAK.md §21)"
# Denyutnya di Redis ada, lebih muda dari 60 detik, membawa commit HEAD, dan ditulis kontainer yang berjalan.
denyut="$(denyut_jadwal)"
if denyut_jadwal_sah "$denyut" "$head"; then
	ok "denyut penjadwal, dari kontainer yang berjalan -> $denyut"
else
	tidak "penjadwal seharusnya commit $head dan berdenyut dari kontainer lokaujian-jadwal yang berjalan; denyut di Redis: ${denyut:-<tidak ada>} (infra/deploy.sh lokaujian)"
fi
umur="$(jq -r '(now - (.waktu | fromdateiso8601)) | floor' <<< "$denyut" 2> /dev/null || true)"
if [[ "$umur" =~ ^-?[0-9]+$ ]] && [ "$umur" -ge -5 ] && [ "$umur" -lt 60 ]; then ok "denyut penjadwal berumur $umur detik (batas 60)"; else tidak "denyut penjadwal tidak ada atau terlalu tua ('${umur:-tidak ada}' detik)"; fi
s="$(docker inspect -f '{{.State.Status}}' lokaujian-jadwal 2> /dev/null || true)"
if [ "$s" = "running" ]; then ok "kontainer lokaujian-jadwal: running"; else tidak "kontainer lokaujian-jadwal: '${s:-tidak ada}' (seharusnya running)"; fi

echo "18. rute LokaUjian ada di kode yang berjalan (tahap U3 dan U5, KONTRAK.md §22, §24)"
# Ditanyakan seperti cek 8. Tanpa cookie setiap rute staf dan mahasiswa mengarah ke LokaAuth
# dengan next ke alamat itu sendiri: rutenya terdaftar, dan tidak ada yang terbuka tanpa masuk.
for jalur in /mata-kuliah/1/ujian/1/sunting /sesi/1 /sesi/1/pratinjau /ujian-saya/1 /ujian-saya/1/kerjakan /api/sesi/1/keadaan; do
	j="$(tanya portal lokaujian "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
# Tabel tahap U3 ada di skema yang sungguhan (migrasi sudah berjalan).
ada="$(printf "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='lokaujian' AND table_name IN ('exam_questions','exam_groups','exam_options','sessions','attempts','answers','integrity_events');\n" \
	| docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N' 2> /dev/null || true)"
if [ "$ada" = "7" ]; then ok "skema lokaujian memuat ketujuh tabel tahap U3"; else tidak "skema lokaujian: $ada dari 7 tabel tahap U3 (infra/deploy.sh lokaujian menjalankan migrasinya)"; fi
# Tahap U5 (KONTRAK.md §24): tampilan langsung, koreksi, tinjauan, log audit, data saya — rutenya
# terdaftar dan tidak ada yang terbuka tanpa masuk; migrasinya sudah berjalan.
for jalur in /sesi/1/langsung /mata-kuliah/1/ujian/1/koreksi /ujian-saya/1/tinjau /audit /data-saya; do
	j="$(tanya portal lokaujian "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
ada="$(printf "SELECT (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='lokaujian' AND table_name='time_grants') + (SELECT COUNT(*) FROM information_schema.columns WHERE table_schema='lokaujian' AND ((table_name='attempts' AND column_name IN ('score','reopen_until')) OR (table_name='sessions' AND column_name='release_level')));\n" \
	| docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N' 2> /dev/null || true)"
if [ "$ada" = "4" ]; then ok "skema lokaujian memuat time_grants dan kolom nilai, buka ulang dan rilis (tahap U5)"; else tidak "skema lokaujian: $ada dari 4 tanda migrasi tahap U5 (infra/deploy.sh lokaujian menjalankan migrasinya)"; fi

echo "17. Safe Exam Browser LokaUjian (tahap U4, KONTRAK.md §23)"
# Seperti cek 10, untuk lokaujian — dengan satu beda: konfigurasinya per ujian, jadi tidak ada
# daftar atau unduhan publik. Ditanyakan seperti cek 8.
seb_env="$(nilai_env "$AKAR/apps/lokaujian/.env" SEB_ENFORCEMENT)"
seb_jalan="$(docker exec lokaujian printenv SEB_ENFORCEMENT 2> /dev/null || true)"
harap_keadaan="berlaku"
if [ "$seb_jalan" = "disabled" ]; then harap_keadaan="belum"; fi
j="$(tanya portal lokaujian /seb)"
if [ "$j" = "200 " ] && isi portal | grep -q "data-seb-keadaan=\"$harap_keadaan\"" && ! isi portal | grep -q '\.seb"'; then
	ok "lokaujian GET /seb -> 200, menyebut keadaan penegakan ($harap_keadaan), tanpa tautan berkas ujian"
else
	tidak "lokaujian GET /seb -> '$j' (seharusnya 200 dengan data-seb-keadaan=\"$harap_keadaan\" dan tanpa tautan berkas)"
fi
j="$(tanya portal lokaujian /seb/periksa)"
if [ "$j" = "200 " ] && isi portal | grep -q 'data-seb-periksa="tanpa_header"'; then
	ok "lokaujian GET /seb/periksa tanpa header SEB -> 200, melaporkan tidak ada header"
else
	tidak "lokaujian GET /seb/periksa -> '$j' (seharusnya 200 dengan hasil tanpa_header)"
fi
j="$(tanya portal lokaujian /seb/unduh/UJI.seb)"
if [ "$j" = "404 " ]; then ok "lokaujian GET /seb/unduh/UJI.seb -> 404 (tidak ada unduhan publik)"; else tidak "lokaujian GET /seb/unduh/UJI.seb -> '$j' (seharusnya 404)"; fi
for jalur in /mata-kuliah/1/ujian/1/seb /sesi/1/peristiwa /ujian-saya/1/seb /ujian/1/masuk; do
	j="$(tanya portal lokaujian "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokaujian GET $jalur tanpa cookie -> $j"; else tidak "lokaujian GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done
ada="$(printf "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='lokaujian' AND table_name IN ('seb_configs','seb_exam_keys');\n" \
	| docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N' 2> /dev/null || true)"
if [ "$ada" = "2" ]; then ok "skema lokaujian memuat seb_configs dan seb_exam_keys"; else tidak "skema lokaujian: $ada dari 2 tabel SEB (infra/deploy.sh lokaujian menjalankan migrasinya)"; fi
# Kunci enkripsi ada di kontainer (nilainya tidak pernah ditampilkan).
if docker exec lokaujian sh -c 'printenv SEB_ENCRYPTION_KEY | grep -Eq "^[0-9a-f]{64}$"' 2> /dev/null; then ok "lokaujian: SEB_ENCRYPTION_KEY ada di kontainer (64 karakter heksadesimal; nilainya tidak ditampilkan)"; else tidak "lokaujian: SEB_ENCRYPTION_KEY tidak ada atau bukan 64 karakter heksadesimal di kontainer"; fi
if [ -n "$seb_jalan" ] && [ "$seb_jalan" = "$seb_env" ]; then
	if [ "$seb_jalan" = "disabled" ]; then
		ok "lokaujian: SEB_ENFORCEMENT=disabled di .env dan di kontainer — PERINGATAN: MODE UJI, mahasiswa TIDAK diwajibkan memakai SEB"
	else
		ok "lokaujian: SEB_ENFORCEMENT=$seb_jalan di .env dan di kontainer: mahasiswa wajib memakai SEB dengan berkas ujiannya"
	fi
else
	tidak "lokaujian: SEB_ENFORCEMENT di kontainer ('$seb_jalan') berbeda dari apps/lokaujian/.env ('$seb_env'): deploy ulang lokaujian"
fi

# ---- LokaKelas (tahap K1, SPEC-LOKAKELAS.md §19; KONTRAK.md §9–§11) ----------------------------
echo "22. LokaKelas: host, pemeliharaan dan commit (tahap K1, KONTRAK.md §9)"
# Cek 0, 1 dan 2 di atas sudah mencakup lokakelas (commit HEAD, HTTPS, /internal -> 404), karena
# daftarnya berasal dari infra/lib.sh. Di sini: selama pemilik belum membukanya, host itu HARUS
# pemeliharaan, dan itu disebut jelas.
h="$(host_aplikasi lokakelas)"
if sudah_buka lokakelas; then
	ok "https://$h/ DIBUKA oleh pemilik (infra/pemeliharaan.sh lokakelas off)"
else
	k="$(kode "https://$h/beranda")"
	if [ "$k" = "503" ]; then ok "https://$h/beranda -> 503: LokaKelas masih di belakang halaman pemeliharaan"; else tidak "https://$h/beranda -> $k (seharusnya 503 pemeliharaan)"; fi
fi
s="$(docker inspect -f '{{.State.Status}} {{range $n, $_ := .NetworkSettings.Networks}}{{$n}} {{end}}' lokakelas 2> /dev/null || true)"
if [ "$s" = "running data edge internal " ]; then ok "kontainer lokakelas: running, di jaringan data, edge, internal"; else tidak "kontainer lokakelas: '$s' (seharusnya running di data, edge, internal)"; fi

echo "23. LokaKelas mencapai API internal LokaAuth dengan tokennya sendiri (KONTRAK.md §5)"
j="$(sentuh lokakelas benar)"
case "$j" in "422 json" | "404 json") ok "lokakelas -> $j" ;; *) tidak "lokakelas -> $j (seharusnya 422, atau 404 berisi JSON; 401 berarti token salah)" ;; esac
j="$(sentuh lokakelas salah)"
case "$j" in "401 json") ok "lokakelas dengan token salah -> $j" ;; *) tidak "lokakelas dengan token salah -> $j (seharusnya 401)" ;; esac
# LokaKelas tidak mereset kata sandi: tokennya ditolak di rute itu sebelum isinya dibaca.
j="$(docker exec lokakelas sh -c 'curl -s --max-time 5 -w " %{http_code}" -X POST -H "Content-Type: application/json" -H "X-Service-Token: $AUTH_SERVICE_TOKEN" -d "{}" "$AUTH_INTERNAL_URL/internal/password-reset"' 2>&1 || true)"
if [ "$j" = '{"error":"app_not_allowed"} 403' ]; then ok "lokakelas POST /internal/password-reset -> 403 app_not_allowed"; else tidak "lokakelas POST /internal/password-reset -> '$j' (seharusnya 403 app_not_allowed)"; fi

echo "24. LokaKelas membaca identitas dan roster hanya lewat view, dan tidak bisa menulis (KONTRAK.md §3, §18)"
j="$(docker exec -i lokakelas php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('IDENTITY_READER_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$a = $m->query('SELECT 1 FROM session_identity LIMIT 1') !== false ? 'view-terbaca' : 'view-ditolak-' . $m->errno;
$b = $m->query('SELECT 1 FROM users LIMIT 1') === false ? 'users-ditolak-' . $m->errno : 'users-TERBACA';
echo $a, ' ', $b;
PHP
)"
case "$j" in "view-terbaca users-ditolak-1142") ok "lokakelas, identity_reader: $j" ;; *) tidak "lokakelas, identity_reader: $j" ;; esac
j="$(docker exec -i lokakelas php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('ROSTER_READER_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$n = [];
foreach (['roster_academic_years', 'roster_courses', 'roster_classes', 'roster_class_teachers', 'roster_enrollments'] as $v) {
    $r = $m->query("SELECT COUNT(*) FROM $v");
    $n[] = $r === false ? 'ditolak-' . $m->errno : $r->fetch_row()[0];
}
$tolak = [];
// WHERE 1 = 0 dan nilai yang tidak mungkin: seandainya hak itu ada pun, tidak ada baris yang berubah.
foreach (['SELECT 1 FROM enrollments LIMIT 1', "INSERT INTO roster_classes (course_id, academic_year_id, name) SELECT 0, 0, 'smoke' FROM DUAL WHERE 1 = 0", "UPDATE roster_enrollments SET status = status WHERE 1 = 0", 'DELETE FROM roster_class_teachers WHERE 1 = 0'] as $q) {
    $tolak[] = $m->query($q) === false ? $m->errno : 'DITERIMA';
}
echo $u['user'], ' ', ltrim($u['path'], '/'), ' ', implode(',', $n), ' ', implode(',', $tolak);
PHP
)"
read -r siapa skema_r hitung tolak <<< "$j"
if [ "$siapa" = "roster_reader" ] && [ "$skema_r" = "roster" ] && [[ "$hitung" =~ ^[0-9]+(,[0-9]+){4}$ ]]; then
	ok "lokakelas membaca kelima view roster sebagai roster_reader di skema roster: $hitung baris"
else
	tidak "lokakelas tidak bisa membaca view roster: '$j'"
fi
if [[ "$tolak" =~ ^1142,1142,114[23],1142$ ]]; then ok "roster_reader ditolak membaca tabel enrollments dan ditolak INSERT, UPDATE, DELETE pada view ($tolak)"; else tidak "roster_reader seharusnya ditolak empat kali (1142/1143): '$tolak'"; fi
# Roster TIDAK disalin: skema lokakelas tidak punya tabel atau view roster.
salinan="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='lokakelas' AND (table_name LIKE 'roster%' OR table_name IN ('academic_years','courses','classes','class_teachers','enrollments','enrollment_moves'));")"
if [ "$salinan" = "0" ]; then ok "skema lokakelas tidak memuat salinan roster (0 tabel atau view roster)"; else tidak "skema lokakelas memuat $salinan tabel/view bernama roster: roster tidak boleh disalin"; fi

echo "25. jalan masuk LokaKelas (KONTRAK.md §4)"
url="$(nilai_env "$AKAR/apps/lokakelas/.env" APP_URL)"
login_url="$(nilai_env "$AKAR/apps/lokakelas/.env" AUTH_LOGIN_URL)"
j="$(tanya portal lokakelas /)"
if [ "$j" = "200 " ] && isi portal | grep -q '<meta name="robots" content="noindex, nofollow">' && isi portal | grep -q 'href="/beranda"'; then
	ok "lokakelas GET / tanpa cookie -> 200, halaman depan dengan tombol Masuk, tidak untuk diindeks"
else
	tidak "lokakelas GET / tanpa cookie -> '$j' (seharusnya 200 dengan robots noindex dan tautan ke /beranda)"
fi
j="$(tanya portal lokakelas /beranda)"
harap="302 $login_url?next=$(jq -rn --arg u "$url/beranda" '$u|@uri')"
if [ "$j" = "$harap" ]; then ok "lokakelas GET /beranda tanpa cookie -> $j"; else tidak "lokakelas GET /beranda tanpa cookie -> '$j' (seharusnya '$harap')"; fi
j="$(tanya portal lokakelas /robots.txt)"
if [ "$j" = "200 " ] && [ "$(isi portal | tr '\n' '|')" = "User-agent: *|Disallow: /|" ]; then ok "lokakelas GET /robots.txt melarang semuanya"; else tidak "lokakelas GET /robots.txt -> '$j'"; fi

echo "26. volume berkas LokaKelas hanya ada di kontainer lokakelas (KONTRAK.md §9 \"File volume\")"
VOL_BERKAS=lokandita_lokakelas_berkas
vol="$(docker inspect -f '{{range .Mounts}}{{if eq .Destination "/srv/berkas"}}{{.Type}} {{.Name}}{{end}}{{end}}' lokakelas 2> /dev/null || true)"
if [ "$vol" = "volume $VOL_BERKAS" ]; then ok "lokakelas: /srv/berkas adalah volume $VOL_BERKAS"; else tidak "lokakelas: /srv/berkas bukan volume $VOL_BERKAS ('$vol')"; fi
# Setiap kontainer yang ADA (berjalan atau berhenti), bukan hanya yang disebut compose: tidak satu
# pun selain lokakelas boleh memasang volume itu atau direktorinya di host, dengan nama apa pun.
jalur_vol="$(docker volume inspect -f '{{.Mountpoint}}' "$VOL_BERKAS" 2> /dev/null || true)"
pelanggar=""
diperiksa=0
while read -r nama; do
	[ -n "$nama" ] || continue
	diperiksa=$((diperiksa + 1))
	[ "$nama" = "lokakelas" ] && continue
	pasang="$(docker inspect -f '{{range .Mounts}}{{.Name}}|{{.Source}}{{"\n"}}{{end}}' "$nama" 2> /dev/null || true)"
	if grep -q -e "^$VOL_BERKAS|" -e "|${jalur_vol:-tidak-ada}" -e 'lokakelas_berkas' <<< "$pasang"; then pelanggar="$pelanggar $nama"; fi
done < <(docker ps -a --format '{{.Names}}')
if [ -n "$jalur_vol" ] && [ -z "$pelanggar" ]; then ok "$diperiksa kontainer diperiksa: hanya lokakelas yang memasang volume berkas"; else tidak "volume berkas juga dipasang di:${pelanggar:- (volume tidak ditemukan)}"; fi
# Kontainer judge (label lokandita.judge=true), yang berjalan maupun yang tersisa.
judge_n=0
judge_salah=""
while read -r nama; do
	[ -n "$nama" ] || continue
	judge_n=$((judge_n + 1))
	if docker inspect -f '{{range .Mounts}}{{.Name}}|{{.Source}}|{{.Destination}}{{"\n"}}{{end}}' "$nama" | grep -q -e 'berkas' -e "${jalur_vol:-tidak-ada}"; then judge_salah="$judge_salah $nama"; fi
done < <(docker ps -a --filter label=lokandita.judge=true --format '{{.Names}}')
if [ -z "$judge_salah" ]; then ok "kontainer judge: $judge_n ada saat ini, tidak satu pun memasang volume berkas (kasus dengan program jahat sungguhan: infra/tes.sh judge)"; else tidak "kontainer judge memasang volume berkas:$judge_salah"; fi
# Pengguna judge worker di host tidak bisa membaca direktori volume itu.
if [ -n "$jalur_vol" ] && ! ls "$jalur_vol" > /dev/null 2>&1; then ok "pengguna $(id -un) (judge worker) tidak bisa membaca direktori volume di host"; else tidak "direktori volume ($jalur_vol) terbaca oleh $(id -un), pengguna judge worker"; fi
# Berkas uji pemulihan ada dan utuh — dan TIDAK ada alamat yang menjawabnya sebagai berkas.
j="$(docker exec lokakelas php spark berkas:uji --no-header 2>&1 | grep '^berkas:uji ' || true)"
if grep -q '^berkas:uji ADA kunci=0\{32\} ' <<< "$j"; then ok "$j"; else tidak "berkas uji pemulihan: '${j:-tidak ada jawaban}' (infra/deploy.sh lokakelas membuatnya)"; fi
kunci_uji=00000000000000000000000000000000
bocor=""
for jalur in "/berkas/anything" "/media/anything" "/berkas/00/$kunci_uji" "/media/00/$kunci_uji" "/srv/berkas/00/$kunci_uji" "/berkas/$kunci_uji"; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in "403 " | "404 ") ;; *) bocor="$bocor $jalur($j)" ;; esac
	if isi portal | grep -q 'berkas uji pemulihan'; then bocor="$bocor $jalur(ISI-BERKAS)"; fi
done
if [ -z "$bocor" ]; then ok "lokakelas: /berkas/…, /media/… dan /srv/berkas/… dijawab 403 atau 404, tidak pernah sebuah berkas"; else tidak "lokakelas menjawab alamat berkas:$bocor"; fi

echo "27. skema lokakelas ada dan lokakelas_app tidak punya hak di skema lain (KONTRAK.md §10)"
ada="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.schemata WHERE schema_name='lokakelas';")"
if [ "$ada" = "1" ]; then ok "skema lokakelas ada"; else tidak "skema lokakelas tidak ada (infra/deploy.sh infra)"; fi
hak="$(mysql_root <<< "SELECT GROUP_CONCAT(DISTINCT REPLACE(table_schema, '\\\\', '') ORDER BY 1) FROM information_schema.schema_privileges WHERE grantee = \"'lokakelas_app'@'%'\";")"
lain="$(mysql_root <<< "SELECT (SELECT COUNT(*) FROM information_schema.table_privileges WHERE grantee = \"'lokakelas_app'@'%'\") + (SELECT COUNT(*) FROM information_schema.column_privileges WHERE grantee = \"'lokakelas_app'@'%'\") + (SELECT COUNT(*) FROM information_schema.user_privileges WHERE grantee = \"'lokakelas_app'@'%'\" AND privilege_type <> 'USAGE');")"
if [ "$hak" = "lokakelas,lokakelas_test" ] && [ "$lain" = "0" ]; then ok "lokakelas_app: hak hanya pada skema $hak; tidak ada hak tabel, kolom atau global"; else tidak "lokakelas_app: hak skema '$hak', hak lain $lain (seharusnya lokakelas,lokakelas_test dan 0)"; fi
j="$(docker exec -i lokakelas php <<'PHP' 2>&1 || true
<?php
mysqli_report(MYSQLI_REPORT_OFF);
$u = parse_url(getenv('DB_DSN'));
$m = @new mysqli($u['host'], $u['user'], $u['pass'], ltrim($u['path'], '/'), $u['port']);
if ($m->connect_errno) { echo 'koneksi gagal: ', $m->connect_errno; exit; }
$t = [];
foreach (['SELECT 1 FROM roster.enrollments LIMIT 1', 'SELECT 1 FROM roster.roster_enrollments LIMIT 1', 'SELECT 1 FROM identity.users LIMIT 1', 'SELECT 1 FROM lokakode.submissions LIMIT 1', 'SELECT 1 FROM lokaujian.answers LIMIT 1', 'SELECT 1 FROM portal.foto LIMIT 1'] as $q) {
    $t[] = $m->query($q) === false ? $m->errno : 'TERBACA';
}
echo $u['user'], ' ', implode(',', $t);
PHP
)"
if [ "$j" = "lokakelas_app 1142,1142,1142,1142,1142,1142" ]; then ok "dari kontainer lokakelas, DB_DSN: roster, identity, lokakode, lokaujian dan portal ditolak (1142)"; else tidak "lokakelas_app seharusnya ditolak di enam tabel skema lain: '$j'"; fi

echo "28. batas unggah PHP: LokaKelas 64M / 128M, aplikasi lain tetap 24M / 25M (KONTRAK.md §10)"
batas() { docker exec "$1" php -r 'echo ini_get("upload_max_filesize"), " ", ini_get("post_max_size");' 2> /dev/null || true; }
# Dibaca lewat php CLI di kontainer yang berjalan; Apache (mod_php) memuat direktori conf.d yang sama.
# Unggahan sungguhan lewat Apache baru ada di tahap K3.
j="$(batas lokakelas)"
if [ "$j" = "64M 128M" ]; then ok "lokakelas: upload_max_filesize dan post_max_size = $j"; else tidak "lokakelas: '$j' (seharusnya 64M 128M)"; fi
for a in auth lokakode portal lokaujian; do
	j="$(batas "$a")"
	if [ "$j" = "24M 25M" ]; then ok "$a: tetap $j"; else tidak "$a: '$j' (seharusnya tetap 24M 25M)"; fi
	if docker exec "$a" test -e /srv/berkas 2> /dev/null; then tidak "$a: punya direktori /srv/berkas (hanya lokakelas yang boleh)"; fi
done

echo "29. ruang disk bebas (SPEC-LOKAKELAS.md §14)"
# Berkas LokaKelas hanya bertambah, dan backupnya ada di disk yang sama. Peringatan di bawah 30 GB,
# GAGAL di bawah 15 GB.
bebas="$(df -BG --output=avail "$AKAR" | tail -n 1 | tr -dc '0-9')"
if [ -z "$bebas" ]; then
	tidak "ruang disk bebas tidak terbaca"
elif [ "$bebas" -lt 15 ]; then
	tidak "ruang disk bebas $bebas GB — di bawah 15 GB: unggahan dan backup terancam"
elif [ "$bebas" -lt 30 ]; then
	ok "ruang disk bebas $bebas GB — PERINGATAN: di bawah 30 GB, satu semester berkas LokaKelas dan backupnya butuh sekitar 28 GB"
else
	ok "ruang disk bebas $bebas GB (peringatan di bawah 30 GB, gagal di bawah 15 GB)"
fi

# ---- LokaKelas tahap K2 (SPEC-LOKAKELAS.md §3–§5; KONTRAK.md §25) -------------------------------
echo "30. LokaKelas: tabel dan rute tahap K2 (KONTRAK.md §25)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('jadwal_pertemuan','log_audit','matkul_tahun','pertemuan');")"
if [ "$tabel" = "jadwal_pertemuan,log_audit,matkul_tahun,pertemuan" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya jadwal_pertemuan,log_audit,matkul_tahun,pertemuan — infra/deploy.sh lokakelas)"; fi
for jalur in /kelas/1 /mata-kuliah/1/1 /mata-kuliah/1/1/salin /audit; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap')"; fi
done

echo "31. akses lokakelas untuk setiap akun (KONTRAK.md §3)"
# Hanya jumlah yang dicetak. Akun tanpa BARIS akses berarti belum pernah diberi (akun baru lewat
# jalur yang tidak memberikannya); akses yang sengaja dimatikan punya baris dengan enabled = 0.
hit="$(mysql_root <<< "SELECT CONCAT((SELECT COUNT(*) FROM identity.users), ' ', (SELECT COUNT(*) FROM identity.app_access WHERE app='lokakelas' AND enabled=1), ' ', (SELECT COUNT(*) FROM identity.app_access WHERE app='lokakelas' AND enabled=0), ' ', (SELECT COUNT(*) FROM identity.users u WHERE NOT EXISTS (SELECT 1 FROM identity.app_access a WHERE a.user_id=u.id AND a.app='lokakelas')));")"
read -r n_akun n_nyala n_mati n_tanpa <<< "$hit"
if [ -z "${n_tanpa:-}" ]; then
	tidak "akses lokakelas tidak terbaca: '$hit'"
elif [ "$n_tanpa" = "0" ]; then
	ok "$n_akun akun: akses lokakelas menyala $n_nyala, dimatikan $n_mati, tanpa baris 0"
else
	ok "$n_akun akun: akses lokakelas menyala $n_nyala, dimatikan $n_mati — PERINGATAN: $n_tanpa akun TANPA baris akses lokakelas (docker exec auth php spark akses:beri lokakelas --oleh <nomor induk>)"
fi

echo "32. izin gerbang LokaKelas (KONTRAK.md §9 \"Edge\")"
# Rahasianya tidak pernah dicetak dan tidak pernah masuk ke daftar proses: curl membacanya dari stdin.
f_gerbang="$AKAR/infra/caddy/bendera/lokakelas.gerbang"
h="$(host_aplikasi lokakelas)"
dengan_cookie() { printf 'header = "Cookie: __Host-gerbang=%s"\n' "$1" | curl -sS -K - -o /dev/null --max-time 15 -w '%{http_code}' "https://$h$2" 2>&1 || true; }
if sudah_buka lokakelas; then
	if [ -e "$f_gerbang" ]; then tidak "host lokakelas sudah dibuka tetapi izin gerbang masih ada: infra/pemeliharaan.sh lokakelas gerbang-cabut"; else ok "host lokakelas dibuka; tidak ada izin gerbang"; fi
elif [ ! -e "$f_gerbang" ]; then
	k="$(dengan_cookie "$(printf '%064d' 0)" /beranda)"
	if [ "$k" = "503" ]; then ok "tidak ada izin gerbang: cookie izin apa pun tetap mendapat 503"; else tidak "tanpa berkas izin, cookie izin mendapat $k (seharusnya 503)"; fi
else
	mode="$(stat -c '%a' "$f_gerbang")"
	if [ "$mode" = "600" ] && grep -q -E '^[0-9a-f]{64}$' "$f_gerbang"; then ok "berkas izin gerbang: mode 600, 64 karakter heksadesimal"; else tidak "berkas izin gerbang: mode $mode atau isinya bukan 64 karakter heksadesimal"; fi
	k="$(dengan_cookie "$(cat "$f_gerbang")" /beranda)"
	case "$k" in 302 | 303) ok "dengan cookie izin: /beranda -> $k (diteruskan ke aplikasi, yang meminta login)" ;; *) tidak "dengan cookie izin: /beranda -> $k (seharusnya 302 ke halaman masuk)" ;; esac
	k="$(dengan_cookie "$(openssl rand -hex 32)" /beranda)"
	if [ "$k" = "503" ]; then ok "dengan cookie izin yang salah: /beranda -> 503"; else tidak "dengan cookie izin yang salah: /beranda -> $k (seharusnya 503)"; fi
	k="$(kode "https://$h/_gerbang/$(openssl rand -hex 32)")"
	if [ "$k" = "503" ]; then ok "tautan izin dengan rahasia yang salah -> 503"; else tidak "tautan izin dengan rahasia yang salah -> $k (seharusnya 503)"; fi
fi

# ---- LokaKelas tahap K3 (SPEC-LOKAKELAS.md §6, §11; KONTRAK.md §26, §10 "Upload limits") --------
echo "33. LokaKelas: materi tahap K3 (KONTRAK.md §26)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('akses_materi','dokumen','materi','materi_versi');")"
if [ "$tabel" = "akses_materi,dokumen,materi,materi_versi" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya akses_materi,dokumen,materi,materi_versi — infra/deploy.sh lokakelas)"; fi
kolom="$(mysql_root <<< "SELECT GROUP_CONCAT(column_name ORDER BY column_name) FROM information_schema.columns WHERE table_schema='lokakelas' AND table_name='dokumen' AND column_name IN ('kunci','byte','sha256');")"
if [ "$kolom" = "byte,kunci,sha256" ]; then ok "lokakelas.dokumen punya kolom kunci, byte, sha256 (dipakai infra/uji-restore.sh)"; else tidak "lokakelas.dokumen: kolom '$kolom' (seharusnya byte,kunci,sha256)"; fi
# Rute materi dan berkasnya ada di kode yang berjalan, dan tanpa sesi tidak menjawab apa pun.
for jalur in /kelas/1/materi/1 /kelas/1/materi/1/berkas /kelas/1/materi/1/buka /kelas/1/materi/1/versi/1/berkas /mata-kuliah/1/1/materi/baru /mata-kuliah/1/1/materi/1/berkas /data-saya; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ] && [ -z "$(isi portal)" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk, tanpa isi"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap', tanpa isi)"; fi
done
# Tidak ada jalan ke berkas di luar materinya: tidak ada rute ber-id atau berkunci dokumen.
for jalur in /dokumen/1 /materi/1/berkas /berkas/1; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in 404*) ok "lokakelas GET $jalur -> 404 (bukan rute)" ;; *) tidak "lokakelas GET $jalur -> '$j' (seharusnya 404)" ;; esac
done
# Jumlah saja: setiap baris dokumen punya berkasnya di volume dengan ukuran yang tercatat.
hit="$(mysql_root <<< "SELECT CONCAT(LEFT(kunci, 2), '/', kunci, ' ', byte) FROM lokakelas.dokumen ORDER BY id;")"
if [ -z "$hit" ]; then
	ok "lokakelas.dokumen berisi 0 baris: belum ada materi yang diunggah (pencocokan baris-ke-berkas belum membuktikan apa pun)"
else
	salah_berkas="$(docker exec -i lokakelas sh -c 'n=0; while read -r nama byte; do [ "$(stat -c %s "/srv/berkas/$nama" 2>/dev/null)" = "$byte" ] || n=$((n + 1)); done; echo $n' <<< "$hit" 2> /dev/null || echo "?")"
	if [ "$salah_berkas" = "0" ]; then ok "$(grep -c . <<< "$hit") baris lokakelas.dokumen, semuanya punya berkasnya di volume dengan ukuran yang tercatat"; else tidak "$salah_berkas baris lokakelas.dokumen tanpa berkasnya di volume atau ukurannya lain"; fi
fi

echo "34. batas unggah di edge untuk LokaKelas (KONTRAK.md §10 \"Upload limits\")"
h="$(host_aplikasi lokakelas)"
# Content-Length yang dinyatakan di atas 128 MB: 413 dari Caddy dengan halaman tiga bahasa, tanpa
# badan yang dikirim. Berlaku juga selama pemeliharaan.
k="$(curl -sS --http1.1 -o /tmp/smoke-413 --max-time 15 -w '%{http_code}' -X POST -H 'Content-Length: 134217729' -H 'Expect:' --data-binary '' "https://$h/kelas/1/materi" 2>&1 || true)"
if [ "$k" = "413" ] && grep -q '50 MB' /tmp/smoke-413 && grep -q 'lang="en"' /tmp/smoke-413 && grep -q 'lang="ar"' /tmp/smoke-413; then ok "POST dengan Content-Length 134217729 ke $h -> 413 dengan halaman tiga bahasa"; else tidak "POST dengan Content-Length di atas 128 MB ke $h -> $k (seharusnya 413 dengan halaman tiga bahasa)"; fi
k="$(curl -sS --http1.1 -o /dev/null --max-time 15 -w '%{http_code}' -X POST -H 'Expect:' --data-binary 'a=1' "https://$h/kelas/1/materi" 2>&1 || true)"
case "$k" in 413) tidak "POST kecil ke $h -> 413: batas edge menolak permintaan biasa" ;; *) ok "POST kecil ke $h -> $k (bukan 413)" ;; esac
k="$(curl -sS -o /dev/null --max-time 15 -w '%{http_code}' "https://$h/_pemeliharaan/gaya.css" 2>&1 || true)"
if [ "$k" = "200" ]; then ok "gaya halaman 413 terjangkau di $h"; else tidak "gaya halaman 413 di $h -> $k"; fi
# Badan yang bukan multipart/form-data: 2 MB. Yang dinyatakan (Content-Length) ditolak tanpa badan
# dikirim; yang chunked sungguh dikirim 3 MB dan dipotong Caddy. Multipart 3 MB tidak boleh 413.
k="$(curl -sS --http1.1 -o /tmp/smoke-413 --max-time 15 -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H 'Content-Length: 2097153' -H 'Expect:' --data-binary '' "https://$h/kelas/1/materi" 2>&1 || true)"
if [ "$k" = "413" ] && grep -q 'lang="ar"' /tmp/smoke-413; then ok "POST bukan multipart dengan Content-Length 2097153 ke $h -> 413 dengan halaman tiga bahasa"; else tidak "POST bukan multipart di atas 2 MB ke $h -> $k (seharusnya 413)"; fi
# Badan chunked hanya dibaca bila permintaannya diteruskan ke aplikasi: selama pemeliharaan Caddy
# menjawab tanpa membacanya. Karena itu dikirim dengan cookie izin gerbang bila ada (rahasianya
# dibaca curl dari stdin, tidak pernah dicetak); tanpa izin dan tanpa host terbuka, 405/503 diterima.
head -c 3145728 /dev/zero > /tmp/smoke-badan
if [ -e "$f_gerbang" ]; then kue="$(printf 'header = "Cookie: __Host-gerbang=%s"\n' "$(cat "$f_gerbang")")"; else kue=""; fi
k="$(printf '%s\n' "$kue" | curl -sS --http1.1 -K - -o /dev/null --max-time 30 -w '%{http_code}' -X POST -H 'Content-Type: application/x-www-form-urlencoded' -H 'Transfer-Encoding: chunked' -H 'Expect:' --data-binary @/tmp/smoke-badan "https://$h/kelas/1/materi" 2>&1 || true)"
rm -f /tmp/smoke-badan
if [ "$k" = "413" ]; then ok "POST bukan multipart 3 MB chunked ke $h -> 413"
elif ! sudah_buka lokakelas && [ ! -e "$f_gerbang" ] && { [ "$k" = "405" ] || [ "$k" = "503" ]; }; then ok "POST bukan multipart 3 MB chunked ke $h -> $k (pemeliharaan tanpa izin: badan tidak dibaca, tidak sampai ke PHP)"
else tidak "POST bukan multipart 3 MB chunked ke $h -> $k (seharusnya 413)"; fi
k="$(head -c 3145728 /dev/zero | curl -sS --http1.1 -o /dev/null --max-time 30 -w '%{http_code}' -H 'Expect:' -F 'berkas=@-;filename=a.bin' "https://$h/kelas/1/materi" 2>&1 || true)"
case "$k" in 413 | 000*) tidak "POST multipart 3 MB ke $h -> $k: batas 2 MB mengenai unggahan berkas" ;; *) ok "POST multipart 3 MB ke $h -> $k (bukan 413)" ;; esac
rm -f /tmp/smoke-413

echo "35. LokaKelas: tugas tahap K4 (KONTRAK.md §27)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('kiriman','kiriman_berkas','nilai','perpanjangan','tugas','tugas_kelas');")"
if [ "$tabel" = "kiriman,kiriman_berkas,nilai,perpanjangan,tugas,tugas_kelas" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya kiriman,kiriman_berkas,nilai,perpanjangan,tugas,tugas_kelas — infra/deploy.sh lokakelas)"; fi
# Rute tugas, kiriman dan berkasnya ada di kode yang berjalan, dan tanpa sesi tidak menjawab apa pun.
u=00000000-0000-0000-0000-000000000000
for jalur in /kelas/1/tugas/1 /kelas/1/tugas/baru /kelas/1/tugas/1/kiriman/1/berkas/1 /kelas/1/tugas/1/umpan-balik "/kelas/1/tugas/1/mahasiswa/$u" "/kelas/1/tugas/1/mahasiswa/$u/kiriman/1/berkas/1" "/kelas/1/tugas/1/mahasiswa/$u/umpan-balik" /mata-kuliah/1/1/tugas/baru /mata-kuliah/1/1/tugas/1; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ] && [ -z "$(isi portal)" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk, tanpa isi"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap', tanpa isi)"; fi
done
# Ekspor hanya lewat POST: GET-nya bukan rute, jadi tautan tidak bisa memicu unduhan.
for jalur in /kelas/1/tugas/1/csv /kelas/1/tugas/1/zip /kelas/1/tugas/csv; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in 404*) ok "lokakelas GET $jalur -> 404 (ekspor hanya lewat POST)" ;; *) tidak "lokakelas GET $jalur -> '$j' (seharusnya 404)" ;; esac
done

echo "36. LokaKelas: pengumuman tahap K5 (KONTRAK.md §28)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('pengumuman','pengumuman_baca','pengumuman_lampiran');")"
if [ "$tabel" = "pengumuman,pengumuman_baca,pengumuman_lampiran" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya pengumuman,pengumuman_baca,pengumuman_lampiran — infra/deploy.sh lokakelas menjalankan migrasinya)"; fi
# Rute pengumuman dan lampirannya ada di kode yang berjalan, dan tanpa sesi tidak menjawab apa pun.
for jalur in /kelas/1/pengumuman /kelas/1/pengumuman/1 /kelas/1/pengumuman/1/lampiran/1 /kelas/1/pengumuman/baru /kelas/1/pengumuman/1/pembaca /mata-kuliah/1/1/pengumuman /mata-kuliah/1/1/pengumuman/baru /mata-kuliah/1/1/pengumuman/1 /mata-kuliah/1/1/pengumuman/1/lampiran/1; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ] && [ -z "$(isi portal)" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk, tanpa isi"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap', tanpa isi)"; fi
done
# Mengubah hanya lewat POST, dan tidak ada alamat yang menerima id dokumen: GET-nya bukan rute.
for jalur in /kelas/1/pengumuman/1/status /kelas/1/pengumuman/1/lampiran /kelas/1/pengumuman/1/lampiran/1/lepas /mata-kuliah/1/1/pengumuman/1/pembaca /kelas/1/pengumuman/1/dokumen/1 /dokumen/1; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in 404*) ok "lokakelas GET $jalur -> 404 (bukan rute)" ;; *) tidak "lokakelas GET $jalur -> '$j' (seharusnya 404)" ;; esac
done

echo "37. LokaKelas: tugas kelompok tahap K4b (KONTRAK.md §29)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('set_kelompok','kelompok','anggota_kelompok','tugas_anggota','nilai_kelompok');")"
if [ "$tabel" = "anggota_kelompok,kelompok,nilai_kelompok,set_kelompok,tugas_anggota" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya anggota_kelompok,kelompok,nilai_kelompok,set_kelompok,tugas_anggota — infra/deploy.sh lokakelas menjalankan migrasinya)"; fi
kolom="$(mysql_root <<< "SELECT GROUP_CONCAT(CONCAT(table_name,'.',column_name) ORDER BY table_name, column_name) FROM information_schema.columns WHERE table_schema='lokakelas' AND ((table_name IN ('kiriman','perpanjangan','nilai') AND column_name='kelompok_id') OR (table_name='tugas_kelas' AND column_name='set_kelompok_id'));")"
if [ "$kolom" = "kiriman.kelompok_id,nilai.kelompok_id,perpanjangan.kelompok_id,tugas_kelas.set_kelompok_id" ]; then ok "tabel tugas punya kolom kelompok: $kolom"; else tidak "kolom kelompok pada tabel tugas: '$kolom'"; fi
# Seorang mahasiswa paling banyak di satu kelompok per set: dijamin kunci unik, ditanyakan ke basis data yang berjalan.
unik="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.statistics WHERE table_schema='lokakelas' AND table_name='anggota_kelompok' AND index_name='uq_anggota_satu' AND non_unique=0;")"
if [ "$unik" = "3" ]; then ok "anggota_kelompok: kunci unik (set, mahasiswa, terbuka) ada"; else tidak "anggota_kelompok: kunci unik uq_anggota_satu tidak lengkap ($unik kolom, seharusnya 3)"; fi
ganda="$(mysql_root <<< "SELECT COUNT(*) FROM (SELECT 1 FROM lokakelas.anggota_kelompok WHERE keluar_pada IS NULL GROUP BY set_id, user_id HAVING COUNT(*) > 1) x;")"
if [ "$ganda" = "0" ]; then ok "tidak ada mahasiswa di dua kelompok pada set yang sama"; else tidak "$ganda mahasiswa berada di lebih dari satu kelompok pada set yang sama"; fi
# Rute kelompok ada di kode yang berjalan, dan tanpa sesi tidak menjawab apa pun.
for jalur in /kelas/1/kelompok /kelas/1/kelompok/1 /kelas/1/tugas/1/kelompok/1 /kelas/1/tugas/1/kelompok/1/kiriman/1/berkas/1 /kelas/1/tugas/1/kelompok/1/umpan-balik; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ] && [ -z "$(isi portal)" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk, tanpa isi"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap', tanpa isi)"; fi
done
# Mengubah hanya lewat POST: GET-nya bukan rute.
for jalur in /kelas/1/kelompok/1/pendaftaran /kelas/1/kelompok/1/gabung /kelas/1/kelompok/1/keluar /kelas/1/kelompok/1/anggota /kelas/1/kelompok/1/acak /kelas/1/tugas/1/kelompok/1/nilai /kelas/1/tugas/1/kelompok/1/penyesuaian; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in 404*) ok "lokakelas GET $jalur -> 404 (bukan rute)" ;; *) tidak "lokakelas GET $jalur -> '$j' (seharusnya 404)" ;; esac
done

echo
echo "38. LokaKelas: presensi tahap K6 (KONTRAK.md §30)"
tabel="$(mysql_root <<< "SELECT GROUP_CONCAT(table_name ORDER BY table_name) FROM information_schema.tables WHERE table_schema='lokakelas' AND table_name IN ('lembar_presensi','presensi','presensi_riwayat');")"
if [ "$tabel" = "lembar_presensi,presensi,presensi_riwayat" ]; then ok "skema lokakelas punya tabel $tabel"; else tidak "skema lokakelas: tabel '$tabel' (seharusnya lembar_presensi,presensi,presensi_riwayat — infra/deploy.sh lokakelas menjalankan migrasinya)"; fi
kolom="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.columns WHERE table_schema='lokakelas' AND table_name='matkul_tahun' AND column_name='ambang_presensi';")"
if [ "$kolom" = "1" ]; then ok "matkul_tahun punya kolom ambang_presensi"; else tidak "matkul_tahun tidak punya kolom ambang_presensi"; fi
# Satu lembar per kelas per pertemuan, satu baris per mahasiswa per lembar: dijamin kunci unik, ditanyakan ke basis data yang berjalan.
unik="$(mysql_root <<< "SELECT COUNT(*) FROM information_schema.statistics WHERE table_schema='lokakelas' AND non_unique=0 AND ((table_name='lembar_presensi' AND index_name='uq_lembar') OR (table_name='presensi' AND index_name='uq_presensi'));")"
if [ "$unik" = "4" ]; then ok "lembar_presensi dan presensi: kunci unik ada"; else tidak "kunci unik uq_lembar / uq_presensi tidak lengkap ($unik kolom, seharusnya 4)"; fi
# Setiap status yang tercatat punya riwayatnya, dan riwayat terakhir sama dengan keadaan sekarang (hitungan saja).
yatim="$(mysql_root <<< "SELECT COUNT(*) FROM lokakelas.presensi pr WHERE pr.status IS NOT NULL AND NOT EXISTS (SELECT 1 FROM lokakelas.presensi_riwayat r WHERE r.presensi_id = pr.id AND r.status_baru = pr.status AND r.id = (SELECT MAX(id) FROM lokakelas.presensi_riwayat WHERE presensi_id = pr.id));")"
if [ "$yatim" = "0" ]; then ok "setiap status presensi sama dengan baris riwayat terakhirnya"; else tidak "$yatim baris presensi tidak cocok dengan riwayat terakhirnya"; fi
# Rute presensi ada di kode yang berjalan, dan tanpa sesi tidak menjawab apa pun.
for jalur in /kelas/1/presensi /kelas/1/presensi/1 /kelas/1/presensi/1/riwayat /kelas/1/presensi/mahasiswa/00000000-0000-4000-8000-000000000000; do
	j="$(tanya portal lokakelas "$jalur")"
	harap="302 $login_url?next=$(jq -rn --arg u "$url$jalur" '$u|@uri')"
	if [ "$j" = "$harap" ] && [ -z "$(isi portal)" ]; then ok "lokakelas GET $jalur tanpa cookie -> ke halaman masuk, tanpa isi"; else tidak "lokakelas GET $jalur tanpa cookie -> '$j' (seharusnya '$harap', tanpa isi)"; fi
done
# Mengubah dan mengekspor hanya lewat POST: GET-nya bukan rute.
for jalur in /kelas/1/presensi/csv /kelas/1/presensi/1/semua-hadir /kelas/1/presensi/1/tanggal /kelas/1/presensi/1/mahasiswa/00000000-0000-4000-8000-000000000000 /mata-kuliah/1/1/ambang; do
	j="$(tanya portal lokakelas "$jalur")"
	case "$j" in 404*) ok "lokakelas GET $jalur -> 404 (bukan rute)" ;; *) tidak "lokakelas GET $jalur -> '$j' (seharusnya 404)" ;; esac
done

echo "smoke: $lulus lulus, $gagal_n gagal, $tunda belum aktif"
if [ "$gagal_n" -gt 0 ]; then
	echo "smoke: GAGAL"
	exit 1
fi
if [ "$tunda" -gt 0 ]; then
	echo "smoke: LULUS untuk cek yang aktif — $tunda cek BELUM AKTIF dan belum membuktikan apa pun"
else
	echo "smoke: LULUS"
fi
