# Backup and restore

## What is backed up

`infra/backup.sh` runs every day at 02:00 WIB from the crontab of user `deploy` and writes

```
/srv/lokandita-data/backups/lokandita-YYYYmmdd-HHMMSS/     (time in UTC)
├── db.sql.gz      mysqldump of identity, roster, lokakode, portal, lokaujian, lokakelas (one consistent snapshot)
├── env.tar.gz     every component's .env, including INSTANCE_SECRET and SEB_ENCRYPTION_KEY
├── media.tar.gz   the Portal's uploaded hero photos (Docker volume lokandita_portal_media, KONTRAK.md §16)
├── media-lokaujian.tar.gz   LokaUjian's question pictures (Docker volume lokandita_lokaujian_media, KONTRAK.md §20)
├── berkas-lokakelas.daftar  the LIST of LokaKelas's files at that moment: sha256, bytes, name (KONTRAK.md §11)
└── SHA256SUMS

/srv/lokandita-data/backups/berkas-lokakelas/              the STORE of LokaKelas's files
├── INDEKS         one line per stored file: sha256, bytes, name; only appended to
└── <2 hex>/<32 hex>   each file once, for ever
```

**LokaKelas's files are not inside the backup folder.** They are too large to copy into every backup, so each file is kept once in the store and every backup carries the list of the files it needs. **A backup of LokaKelas is its folder plus the store.** The 14-day clean-up never removes anything from the store. See "LokaKelas's files" below.

Folders older than `BACKUP_RETENTION_DAYS` (14) are deleted. Output of each run is appended to `/srv/lokandita-data/backups/backup.log`.

Not included: the Portal's default hero photo (it is part of the image, built from `docs/branding/foto/hero-portal.jpg`), `*_test` schemas, Redis (it only carries job IDs; the database is the source of truth), and Caddy's certificates (they are issued again automatically).

**Limits you should know.** The backups are not encrypted and sit on the same disk as the database. If the disk or the server is lost, the backups are lost with it. **Nothing is copied off the server automatically** (your decision of 2026-11-29): download from time to time, and always both parts —

```
/srv/lokandita-data/backups/lokandita-<newest>/     the dump, the .env files, the pictures, the list
/srv/lokandita-data/backups/berkas-lokakelas/       the store of LokaKelas's files
```

For example, from your own computer: `rsync -a --ignore-existing <server>:/srv/lokandita-data/backups/berkas-lokakelas/ <local folder>/berkas-lokakelas/` copies only the files you do not have yet. The folder holds every `.env` secret and students' work: keep it where only you can read it.

## Restore test (safe, run it any time)

```
infra/uji-restore.sh                 # newest backup
infra/uji-restore.sh <backup folder>
```

It verifies the checksums, loads the dump into a temporary MySQL container that has no network, compares the list of schemas, tables and views (`identity`, `roster`, `lokakode`, `portal`, `lokaujian`) with the live database (since LokaKelas K1 also `lokakelas`), and removes the container. Since stage A1 it also checks the roster: the six tables of `roster` are printed with their row counts next to the live ones, the views with the old table names in `lokakode` must be readable in the restored database with the same counts, and the six foreign keys from `lokakode` into `roster` must have come back. It then unpacks `media.tar.gz` into a temporary directory and checks that it holds only server-generated photo files, that every photo named in the restored `portal.foto` table is complete there (12 files each), that the published photo is among them, and that every file equals the one in the live volume. It does the same for `media-lokaujian.tar.gz`: only files named `soal/<32 hex>.png|jpg` may be in it, every row of the restored `lokaujian.images` table must have its file there with the size and SHA-256 recorded in that row, and every file must equal the one in the live volume. Since LokaUjian stage U6 it also prints the number of rows of LokaUjian's tables in the restored database next to the live one and, when no attempt is in progress and no answer was stored after the backup, compares `CHECKSUM TABLE` of `answers` and `attempts` — every answer must come back exactly. For LokaKelas (since stage K1) it checks every file named in `berkas-lokakelas.daftar` against the store, by size and SHA-256, refuses a name that is not a random key, copies the test file (`00/000…0`, 65 bytes of fixed text) out of the store and compares it with the live volume, and requires every listed file to exist unchanged in the live volume. Since stage K3 every row of the restored `lokakelas.dokumen` table — one per uploaded file — must have its file in that backup with the size and SHA-256 recorded in the row; the files of the five newest rows are really copied out of the store into a temporary directory and compared with their rows; and every materi of kind `BERKAS` must have a version with its dokumen. While there is no uploaded file it says that this check proved nothing yet. A backup made before K3 has no `dokumen` table and is refused. It never writes to the live database or the live volumes. Run it after each stage that adds tables. A backup made before the photos, the question pictures or LokaKelas were included lacks `media.tar.gz`, `media-lokaujian.tar.gz` or `berkas-lokakelas.daftar` and is refused; make a new backup first.

`infra/tes-cadangan-berkas.sh` tests the file backup itself on a temporary volume, with the cases that must fail (a changed byte, a missing file, a foreign name). It touches nothing of production.

## Real restore

This overwrites live data. Do it only on purpose.

1. Put every host in maintenance: `infra/pemeliharaan.sh auth on`, then `lokakode`, `portal`, `lokaujian` and `lokakelas`.
2. Take a fresh backup of the current state first: `infra/backup.sh`.
3. Check the backup you want to restore: `cd <backup folder> && sha256sum -c SHA256SUMS`.
4. If the `.env` files are lost too, restore them: `tar -C /srv/lokandita -xzf <backup folder>/env.tar.gz`, then `infra/cek-env.sh`.
5. On a new server only: `infra/deploy.sh infra` to create MySQL, Redis, Caddy, schemas and users.
6. Load the dump (it drops and recreates the tables it contains):
   ```
   zcat <backup folder>/db.sql.gz | docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot'
   ```
7. `infra/deploy.sh auth`, `lokakode`, `portal`, `lokaujian`, `lokakelas`, then `infra/smoke.sh`. The roster tables (schema `roster`), the views with the old names in `lokakode` and the contract views come back with the dump; deploying `lokakode` gives `lokakode_app` and `roster_reader` their rights on them again (`infra/mysql-pindah-roster.sh pasang`, `KONTRAK.md` §18).
8. Restore the Portal's uploaded photos into the volume of the running `portal` container (after step 7, so that the container and its volume exist). Files that are already there are overwritten with the same content; nothing is deleted:
   ```
   docker exec -i -u www-data portal tar -C /srv/media -xzf - < <backup folder>/media.tar.gz
   ```
   Then open `https://lokandita.com/` and `/admin/teks/foto`. If a published photo's files are missing the landing page shows the default photo and the Portal log has a line `foto.berkas_hilang`.
9. Restore LokaUjian's question pictures into the volume of the running `lokaujian` container, in the same way:
   ```
   docker exec -i -u www-data lokaujian tar -C /srv/media -xzf - < <backup folder>/media-lokaujian.tar.gz
   ```
   Then open a question with a picture in a course's *Bank soal*. A picture whose file is missing is answered `404` and the LokaUjian log has a line `gambar.berkas_hilang`; exporting an exam that uses it fails with the same words.
10. Restore LokaKelas's files — see "LokaKelas's files" below.
11. Open the hosts again with `infra/pemeliharaan.sh <app> off`.

## LokaKelas's files (since stage K1)

The files live in the Docker volume `lokandita_lokakelas_berkas`, mounted at `/srv/berkas` in the `lokakelas` container and nowhere else. A file is written once, under a random name, and is never changed or deleted.

To put the files of one backup back into the volume (after step 7 above, so that the container and its volume exist). Files that are already there are left as they are; nothing is deleted:

```
cd /srv/lokandita-data/backups/berkas-lokakelas
cut -f 3 <backup folder>/berkas-lokakelas.daftar \
  | tar -cf - -T - \
  | docker exec -i -u www-data lokakelas tar -C /srv/berkas -xf - --skip-old-files
docker exec lokakelas php spark berkas:uji      # must print: berkas:uji ADA …
infra/backup.sh && infra/uji-restore.sh         # the list of the new backup must equal the volume
```

If you restore on a new server from a copy you downloaded: put the store back at `/srv/lokandita-data/backups/berkas-lokakelas/` first (with its `INDEKS`), then do the above.

What the pieces are for:

- `berkas-lokakelas.daftar` in a backup folder names the files that backup needs. Without the store the list restores nothing; without the list the store is every file ever uploaded, with no way to tell which database state they belong to — but still every file.
- `INDEKS` in the store is what the next backup compares the volume with. If it is lost, the next backup rebuilds it line by line (it hashes each file again on both sides).
- A file of the store that is damaged or missing is found by `infra/uji-restore.sh`, which names it. While the file still exists in the live volume, remove the damaged copy from the store and its line from `INDEKS`, and run `infra/backup.sh` again.

## The roster lives in two schemas (since stage A1)

The six roster tables are in `roster`; LokaKode uses them through views with the old names and through foreign keys that cross from `lokakode` into `roster` (`KONTRAK.md` §18). Two consequences:

- **Never restore `lokakode` without `roster`, or the other way round.** The dump holds both, `roster` first, and is loaded whole.
- **A backup from before the move (before 2026-11-28, stage A1) does not fit the new layout.** In it the six tables are still in `lokakode`. To go back to such a backup, with every host in maintenance:
  1. `infra/backup.sh` (the current state, in case you change your mind).
  2. `SETUJU=produksi infra/mysql-pindah-roster.sh balik lokakode` — puts the tables back into `lokakode`; rows and ids are not touched.
  3. Set the schema at the end of `ROSTER_READER_DSN` in `apps/lokaujian/.env` back to `lokakode`.
  4. Load the old dump as in step 6 above, check out the commit of that time (the tag before `tahap-a1`), and deploy `lokakode` and `lokaujian` from it.

  Everything written to the roster after that backup — enrolments, class moves — is lost, as with any restore.

Check where the tables are at any time, without changing anything: `infra/mysql-pindah-roster.sh status`.
