# KONTRAK — shared contract between Lokandita components

The single source of truth for anything two components must agree on. If code needs something that is not here, add it here first, in the same commit.

Every item in this file must be covered by a test that runs against **real containers**.

---

## 1. Repository layout

```
/srv/lokandita/                 Git repository
├── apps/auth/                  CodeIgniter 4 — LokaAuth
├── apps/lokakode/              CodeIgniter 4 — LokaKode
├── apps/portal/                CodeIgniter 4 — Portal
├── apps/lokaujian/             CodeIgniter 4 — LokaUjian (`SPEC-LOKAUJIAN.md`)
├── apps/lokakelas/             CodeIgniter 4 — LokaKelas (`SPEC-LOKAKELAS.md`)
├── packages/lokandita-auth/    Composer path package used by all five apps (session check, account menu, SEB §8, roster connection §18)
├── judge/                      Python worker, images, seccomp profile, tests
├── infra/                      compose files, Caddyfile, scripts
├── docs/                       PETA-KONSEP.md, silabus/, branding/
├── SPEC.md  SPEC-LOKAUJIAN.md  SPEC-LOKAKELAS.md  KONTRAK.md  CLAUDE.md  PROGRESS.md  DECISIONS.md

/srv/lokandita-data/            NOT in Git: CSV of accounts, enrollments, backups
```

The **Lokandita core** is what every app shares and LokaAuth owns: the `identity` schema (§3) and, since stage A1, the `roster` schema (§18).

## 2. Session cookie

| Property | Value |
|---|---|
| Name | `lokandita_sid` |
| Value | 32 random bytes, base64url (43 characters) |
| Domain | `.lokandita.com` |
| Path | `/` |
| Flags | `HttpOnly`, `Secure`, `SameSite=Lax` |
| Lifetime | 12 h, sliding |

Only LokaAuth sets or clears this cookie. The database stores `SHA-256(value)` as lowercase hex, never the value.

The cookie is sent with `Max-Age=43200`. LokaAuth sends it again, unchanged, whenever it extends a session, so the cookie slides together with the row in `sessions`.

`GET AUTH_PUBLIC_URL/keluar-selesai` is where a client app sends the browser after it has revoked the session through §5. LokaAuth clears the cookie there only when the session is already dead, so the link cannot be used to log somebody else out. It then redirects to `PORTAL_URL/`, the public landing of the Portal; with a session that is still alive it redirects to LokaAuth's own `/` and clears nothing. LokaAuth's own **Keluar** (`POST /keluar`) ends at `PORTAL_URL/` too: since 2026-11-21 every logout, from whichever app, ends on the Portal's landing (the owner's decision). The login page still shows "you have logged out" for `/login?keluar=1`, but nothing links there any more.

CSRF and other per-app cookies use the `__Host-` prefix and therefore carry no `Domain` attribute: `__Host-csrf` (form field `csrf`) and `__Host-bahasa` (language chosen before login), and on LokaAuth `__Host-tunda` (a login whose password step passed and whose TOTP step has not; state in Redis for 10 minutes, key prefix `auth:tunda:`). No row exists in `sessions` until every login step has passed.

Apps set `Secure` cookies and therefore answer `500` to a cookie-setting page requested without `X-Forwarded-Proto: https` from a trusted proxy. Requests reach apps only through Caddy, which sends it. `/healthz` and `/internal/*` set no cookies and are exempt from CSRF, so they work over plain HTTP inside the Docker networks. Apps take the client address from `X-Forwarded-For` only when the request comes from a private (Docker) address.

## 3. Identity schema (`identity` database)

Owned and migrated only by LokaAuth.

```
users
  id CHAR(36) PK (UUID v4)        nomor_induk VARCHAR(40) UNIQUE NOT NULL
  email VARCHAR(190) UNIQUE NULL  nama VARCHAR(190) NOT NULL
  password_hash VARCHAR(255)      must_change_password TINYINT(1) DEFAULT 1
  initial_password_expires_at DATETIME NULL   -- §13, deadline for the initial password
  global_role ENUM('superadmin','dosen','mahasiswa')
  status ENUM('active','suspended','disabled') DEFAULT 'active'
  mfa_enabled TINYINT(1) DEFAULT 0   mfa_secret_enc VARBINARY(255) NULL
  failed_attempts INT DEFAULT 0      locked_until DATETIME NULL
  idle_logout TINYINT(1) DEFAULT 0   locale ENUM('id','en','ar') DEFAULT 'id'
  paste_allowed TINYINT(1) DEFAULT 0
  last_login_at DATETIME NULL        created_by CHAR(36) NULL
  created_at, updated_at

app_access      (user_id, app ENUM('portal','lokakode','lokaujian','lokasiber','lokakelas'), enabled, granted_by, granted_at)  PK(user_id, app)
sessions        (id CHAR(36) PK, token_hash CHAR(64) UNIQUE, user_id, created_at, expires_at, last_seen_at, ip, user_agent, revoked_at NULL)
password_history(user_id, password_hash, created_at)
mfa_backup_codes(user_id, code_hash, used_at NULL)
login_attempts  (nomor_induk, ip, success, created_at)
audit_log       (id BIGINT PK, actor_id, action, target_id, app, detail JSON, ip, user_agent, created_at)
```

All times are stored in UTC. Display uses Asia/Jakarta.

`app_access.app` gained the value `lokakelas` in LokaKelas stage K1 (LokaAuth migration `2026-11-29-000001`, the value appended at the end, so no existing row changes). The migration grants nothing.

**Every account gets `lokakelas` access** — superadmin, dosen and mahasiswa (the owner's decision of 2026-11-29, `SPEC-LOKAKELAS.md` §17 point 8; applied in LokaKelas stage K2):

- Existing accounts get their row from `akses:beri lokakelas` (§13 "Access to one app for every account"), run once in stage K2 after a fresh backup and the owner's go-ahead.
- New accounts: the account import (`akun:impor`, `UserAdmin::APPS_IMPOR`) gives a row without an `apps` column `portal`, `lokakode`, `lokaujian`, `lokasiber` **and `lokakelas`**; the form for a new user has `portal`, `lokakode` and `lokakelas` ticked (`UserAdmin::APPS_FORM`; a superadmin can untick one on purpose); `akun:superadmin` gives `portal`, `lokakode` and `lokakelas`. An import row that names its apps gets exactly those, as before — a list without `lokakelas` creates an account without it.
- An account without a `lokakelas` **row** was never given the access; an access switched off on purpose keeps its row with `enabled = 0`. `infra/smoke.sh` check 31 prints both counts and a warning line when an account has no row; `akses:beri lokakelas` can be repeated and gives a row only to those.

### Read-only view for client apps

```sql
CREATE VIEW session_identity AS
SELECT s.token_hash, s.expires_at, s.last_seen_at,
       u.id AS user_id, u.nomor_induk, u.nama, u.global_role,
       u.locale, u.idle_logout, u.paste_allowed, u.must_change_password
FROM sessions s JOIN users u ON u.id = s.user_id
WHERE s.revoked_at IS NULL AND s.expires_at > UTC_TIMESTAMP() AND u.status = 'active'
  AND (u.idle_logout = 0 OR s.last_seen_at > UTC_TIMESTAMP() - INTERVAL 30 MINUTE);
```

The last condition enforces idle logout on the server: a session of a user with `idle_logout = 1` that has not been touched for 30 minutes no longer exists for any client app, even when the browser was simply closed.

MySQL user `identity_reader` has `SELECT` on `session_identity`, on `app_access`, and on a view `user_directory (id, nomor_induk, nama, global_role, status)`. Nothing else. It can never read `password_hash` or `mfa_secret_enc`, and has no write privilege.

These three grants are given by `infra/mysql-hak-reader.sh` as MySQL root, after the LokaAuth migrations; `auth_app` cannot grant. `infra/deploy.sh auth` and `infra/tes.sh` both run it.

Tables beyond the columns listed above carry a surrogate `id` where needed (`password_history`, `mfa_backup_codes`, `login_attempts`). The migration that creates the tables cannot be rolled back.

## 4. How a client app authenticates a request

Implemented once in `packages/lokandita-auth`; apps do not reimplement it.

1. Read cookie `lokandita_sid`. Absent → redirect to `AUTH_LOGIN_URL?next=<current absolute URL>`.
2. `SELECT * FROM session_identity WHERE token_hash = SHA2(cookie, 256)` through `IDENTITY_READER_DSN`. No row → redirect as above.
3. `must_change_password = 1` → redirect to `AUTH_PUBLIC_URL/ganti-password?next=…`.
4. Check `app_access` for this app with `enabled = 1`. Missing → 403 page with a link to the Portal. **The Portal itself skips this step** (since stage 11): every live session may open the Portal, which then shows only the apps that `app_access` allows. The value `portal` stays in the schema and blocks nothing.
5. If `last_seen_at` is older than 5 minutes, call `POST /internal/session/touch` (§5). A failure here is logged and does **not** fail the request.

`next` is honoured by LokaAuth only when the scheme is `https` and the host is exactly one of `ALLOWED_HOSTS`.

The five steps are `Lokandita\Auth\Filters\RequireLogin` (filter alias `masuk`). Notes:

- The session is read from MySQL on every request; nothing about it is cached in the app.
- `next` and every redirect are built from `APP_URL`, never from the client's `Host` header.
- After a successful touch the filter sends the unchanged cookie again with a fresh `Max-Age` (§2). This is the only case in which code outside LokaAuth emits `lokandita_sid`, and it is the shared package doing it.

Every app, LokaAuth included, answers these three routes; in client apps they are registered by `Lokandita\Auth\Routes::akun()`. All are `POST` with the CSRF field `csrf`:

| Route | Does | Answer |
|---|---|---|
| `/keluar` | `revoke` through §5 | redirect to `AUTH_PUBLIC_URL/keluar-selesai`, which clears the cookie and redirects to `PORTAL_URL/` (§2); if LokaAuth cannot be reached: `502` and a page saying the user is **not** logged out |
| `/sesi/perpanjang` | `touch` through §5, re-sends the cookie | `{ "sisa": <seconds> }`, or `502 {"error":"tidak_bisa_diperpanjang"}` |
| `/preferensi` | `prefs` through §5; form fields `locale`, `idle_logout` (`0`/`1`), `kembali` (local path) | redirect to `kembali` |

The CSRF token is not regenerated after use and lives 12 hours, so a page that stays open, a second tab, and the background `/sesi/perpanjang` call do not invalidate each other.

### Public routes (since stage 11, `SPEC.md` §15)

Routes that need no session. They never read the session or the identity database, and their content is the same for everybody. The only data a public page reads is the Portal's own text overrides (§15) and, on LokaKode's SEB pages, the SEB configurations with the code and name of their course (§8); the landings of LokaKode and LokaUjian read no database at all:

| App | Routes |
|---|---|
| Portal | `/`, `/tentang`, `/privasi`, `/ketentuan`, `/sitemap.xml`, `/robots.txt`; `/kontak` answers `301` to `/tentang` (the contact page became part of Tentang) |
| LokaKode | `/` (public landing), `/robots.txt`, `/seb`, `/seb/periksa`, `/seb/keluar`, `/seb/unduh/<course code>.seb` (§8) |
| LokaUjian | `/` (a short page with the way in, since stage U1), `/robots.txt` (static: disallows everything); since stage U4 `/seb`, `/seb/periksa`, `/seb/keluar` (§23) — instructions and a header check that read no database and name no exam; there is **no** public download |
| LokaKelas | `/` (a short page with the way in, since stage K1), `/robots.txt` (static: disallows everything) |
| every app | `/healthz`, `GET /bahasa/{id\|en\|ar}` |

- `GET /` in the Portal, in LokaKode, in LokaUjian and in LokaKelas looks only at whether a `lokandita_sid` cookie **is present**: with one it redirects to `/beranda` (where §4 decides whether the session is alive), without one it shows the landing page. The value of the cookie is not read.
- `GET /bahasa/{locale}?kembali=<local path>` (`Lokandita\Auth\Controllers\Bahasa`, registered by `Lokandita\Auth\Routes::publik()`; LokaAuth uses the same controller) sets `__Host-bahasa` (§2) for one year and redirects to `kembali`, which is honoured only as a path on the same host (`Akun::kembali`); otherwise `/`. An unknown locale sets nothing. For a user with a session the language of the account wins (§3 `locale`).
- Public pages are indexable, **except in LokaUjian and LokaKelas, where every page is `noindex, nofollow`**, their `/` included (`Publik::data(…, indeks: false)`: the page keeps the "Masuk" button and the language choice, and carries no canonical link and no Open Graph tags); every page behind a session carries `noindex, nofollow` and `Cache-Control: no-store`. The "Masuk" button of a public page is a link to `/beranda` of the same app.
- `GET /beranda` in the Portal (session, any role) shows name, role and one card per app in `app_access` with `enabled = 1`: an app that is built (`lokakode`, address from `LOKAKODE_URL`; since LokaUjian stage U6 `lokaujian`, address from `LOKAUJIAN_URL`) as a link to its `/beranda`, one that is not built yet (`lokasiber`) as "segera" without a link. `portal` itself is not a card.

**LokaKelas (since stage K1)** authenticates with app name `lokakelas` (filter `masuk`, account routes from `Routes::akun()`); a session without `app_access` for `lokakelas` gets `403` on every route behind a session. Its routes behind a session are in §25 (stage K2). `apps/lokakelas/tests/Policy/MatriksAksesTest.php` fails when a route registered in `Config/Routes.php` is missing from its matrix.

Client apps read names and nomor induk from `user_directory`, and app access from `app_access`, through `Lokandita\Auth\UserDirectory` (same `identity_reader` connection as the session check, `Lokandita\Auth\ReaderDb`). They do not copy this data into their own schema; a `user_id` stored by a client app is `users.id`.

## 5. Internal API (LokaAuth)

| Property | Value |
|---|---|
| Base URL from other containers | `http://auth-internal:8080` (`AUTH_INTERNAL_URL`) |
| Network | Docker network `internal` only |
| Authentication | Header `X-Service-Token: <token>`; LokaAuth holds `SERVICE_TOKEN_PORTAL`, `SERVICE_TOKEN_LOKAKODE`, `SERVICE_TOKEN_LOKAUJIAN`, `SERVICE_TOKEN_LOKAKELAS`; each client holds its own as `AUTH_SERVICE_TOKEN` |
| Content type | `application/json` both ways |
| From the internet | Edge Caddy answers `404` for `/internal/*` on every host |

Failures are **never silent**. Missing or wrong token → `401 {"error":"invalid_service_token"}` and a log line `internal.denied` with the reason and caller IP. Unknown path → `404 {"error":"unknown_internal_route"}`. Validation error → `422` with field names.

| Method and path | Body | Result |
|---|---|---|
| `POST /internal/session/touch` | `{ "sid": "<cookie value>" }` | `{ "expires_at": "…" }` |
| `POST /internal/session/revoke` | `{ "sid": "…" }` | `{ "ok": true }` — logout everywhere |
| `POST /internal/session/prefs` | `{ "sid": "…", "locale"?, "idle_logout"? }` | updated prefs |
| `GET  /internal/users/{id}` | — | `{ id, nomor_induk, nama, global_role, status }` |
| `POST /internal/users/lookup` | `{ "nomor_induk": ["…"] }` | `{ "found": [{id, nomor_induk, nama, global_role}], "missing": ["…"] }` |
| `POST /internal/password-reset` | `{ "requested_by": "<uuid>", "user_id": "<uuid>" }` | `{ "temp_password": "…" }`; sets `must_change_password`, revokes the user's sessions |

LokaKode calls `/internal/password-reset` for a student who is `AKTIF` in a class the requester may see (superadmin, the pengampu of the course, a pengajar of that class). Authorisation of *who may reset whom* is decided by the calling app before it calls; LokaAuth records `requested_by` and the calling app in the audit log. As a second barrier, `/internal/password-reset` only resets accounts whose `global_role` is `mahasiswa`; any other target gets `403 {"error":"target_not_allowed"}`. Other accounts are reset by a superadmin inside LokaAuth.

Details that callers rely on:

- `sid` must look like a cookie value (43 base64url characters), otherwise `422`. A well-formed `sid` of a session that is revoked, expired, idle-expired or unknown gives `404 {"error":"session_not_found"}` for `touch` and `prefs`. `touch` never revives a dead session.
- `revoke` answers `{ "ok": true }` also for a session that is already dead or unknown.
- `expires_at` is ISO 8601 in UTC, for example `2026-11-15T22:30:00Z`.
- `prefs` answers `{ "locale": "id|en|ar", "idle_logout": true|false }`. `idle_logout: false` for a mahasiswa gives `422` with `fields.idle_logout = "forced_on_for_mahasiswa"`.
- `GET /internal/users/{id}`: unknown id gives `404 {"error":"user_not_found"}`; `lookup` accepts at most 1000 values.
- A `422` body is `{ "error": "validation_failed", "fields": { "<name>": "<what is wrong>" } }`.
- A wrong HTTP method on a known path is answered like an unknown path.
- Written to `audit_log`: every denial (`internal.denied`), `revoke` (`logout`), `prefs` (`prefs.changed`) and `password-reset` (`password.reset`). `touch`, `users/{id}` and `lookup` are read-like and only appear in the container log.

The service token identifies the app; the audit log stores it as `app` (`portal`, `lokakode`, `lokaujian`, `lokakelas`).

LokaUjian uses only `session/touch`, `session/revoke` and `session/prefs`. It does not reset passwords: `POST /internal/password-reset` with LokaUjian's token is answered `403 {"error":"app_not_allowed"}` before the body is read, and written to `audit_log` as `internal.denied` with reason `app_not_allowed`.

LokaKelas (since stage K1) is the same: it uses only `session/touch`, `session/revoke` and `session/prefs`, and `POST /internal/password-reset` with its token is answered `403 {"error":"app_not_allowed"}` and audited.

## 6. Web ↔ judge worker

The database is the source of truth; Redis only carries job IDs.

```
lokakode.judge_jobs
  id CHAR(36) PK            kind ENUM('RUN','SUBMIT','GENERATE','VALIDATE','ANALYZE')
  priority ENUM('normal','low')
  status ENUM('QUEUED','RUNNING','DONE','FAILED')
  payload JSON              progress JSON NULL      result JSON NULL
  attempts INT DEFAULT 0    idempotency_key VARCHAR(100) UNIQUE NULL
  created_by CHAR(36)       created_at, started_at, finished_at
```

- Web inserts the row, commits, then `LPUSH` the id to `lokandita:judge:normal` or `lokandita:judge:low` (Redis DB 0). One exception: the `VALIDATE` jobs of a problem import are `RPUSH`ed to `lokandita:judge:low`, so the worker takes them after every `normal` job (students' `RUN` and `SUBMIT`) and before the pre-generation jobs already waiting on `low`.
- Worker `BRPOP`s normal before low, claims the row with a conditional update `QUEUED → RUNNING`, writes `progress` while working, then `result` and `DONE`/`FAILED`.
- Every 5 s the worker also scans for `QUEUED` rows older than 10 s that are not in Redis and re-queues them.
- `attempts` > 2 on infrastructure failure → `FAILED` with `result.error = "judge_unavailable"`.
- Web reads `judge_jobs` to answer `GET /api/executions/{id}` (polled every second by the browser). A user can read only jobs they created.

Details both sides rely on:

- Web side is `App\Libraries\Antrean::kirim()` in LokaKode. It refuses to run inside an open transaction, because the row must be committed before the id reaches Redis. If the `LPUSH` fails the row stays `QUEUED` and the worker's scan picks it up; the failure is logged as `judge.lpush_failed`. With an `idempotency_key` that already exists it returns the existing job's id and queues nothing.
- `GET /api/executions/{id}` answers `{ "id", "kind", "status", "progress", "result" }` with `Cache-Control: no-store`, never the payload. For a `SUBMIT` job that has ended it also carries `submission` (`{ id, status, verdict, passed, total, score, points, duration_ms, compile_log, tests, missing, late, late_factor, practice }`, copied from `submissions` after the web app has scored it) and `meeting` (the student's meeting score: `{ nilai, terhitung, total, target, kurang, surplus, mudahSekali, kiriman }`); the request that reads an ended `SUBMIT` is what scores it. A job of another user, a system job, an unknown id and a malformed id all get the same `404 {"error":"execution_not_found"}`; this holds for dosen and superadmin too.
- The claim also increments `attempts` and sets `started_at`. An id in Redis that has no `QUEUED` row (unknown, already claimed, pushed twice) is dropped without effect, so a job is never run twice at the same time.
- Infrastructure failure (Docker cannot run the container, or an error inside the worker): the row goes back to `QUEUED` and is re-queued by the scan; at the third failed attempt it becomes `FAILED` with `result.error = "judge_unavailable"`. A verdict (`CE`, `TLE`, …) is never an infrastructure failure and is never retried.
- **A compile that was starved of CPU is an infrastructure failure, not a `CE`.** When a compile (of a student's `RUN` or `SUBMIT`, or of a reference solution in `VALIDATE` or `GENERATE`) reaches the 10 s limit although its container used less than 8 s of CPU — measured by the container's cgroup — or was stopped from outside before it could report, the server was busy: the job is retried as above and ends, at worst, as `judge_unavailable`. `compile_error = "timeout"` is given only when the compiler itself used the time. The web app does not count a `judge_unavailable` submission as an attempt.
- Since stage 9a the worker does all five kinds. A kind it does not know answers `FAILED` with `result.error = "unsupported_kind"`.
- Worker start: rows left `RUNNING` by a previous worker go back to `QUEUED` (or to `FAILED` / `judge_unavailable` when `attempts` is already above 2) and are pushed to Redis at once. While running, the scan does the same for a row that has been `RUNNING` for more than 15 minutes and is not being worked on.
- There is exactly one worker per schema. It refuses to start — exit code 69, one log line `tidak_mulai` with the reason — when Docker, a required kernel feature (cgroup v2, memory, swap, pids and CPU limits, seccomp), the seccomp profile or a judge image with the current tag is missing. The judge images are `judge-c`, `judge-cpp`, `judge-python` and `judge-analisis` (concept analysis; it parses source and never runs it). Their tag is a hash over `judge/images/`, computed once when the worker starts. Exit code 78 means a missing environment variable.
- **Heartbeat**: Redis key `lokandita:judge:worker` (same DB as the queues), a JSON object `{ commit, pid, mulai, waktu, konkurensi, image, skema }`, written every 5 s with a lifetime of 15 s and deleted on a clean stop. `commit` is the Git commit of the working tree at worker start. A missing key means no worker is running. `infra/deploy.sh judge` and `infra/smoke.sh` read it; LokaKode reads it through `Antrean::denyut()`.
- `php spark judge:coba [--bahasa c|cpp|python]` in the `lokakode` container sends one real `RUN` as a system job through `Antrean::kirim()`, waits for the result and exits 0 only when the heartbeat exists and the output is right. With `--validasi` it sends one `VALIDATE` for a small built-in problem instead and exits 0 only when the answer is `ok` with 240 tests.

- **One other reader of the queues (since LokaUjian stage U6):** LokaUjian reads the length of the two lists `lokandita:judge:normal` and `lokandita:judge:low` (`LLEN`, through its `JUDGE_QUEUE_REDIS_URL`, §10) to warn a lecturer that the server is busy judging (§24 "Judge queue warning"). It reads nothing else of this section, never writes to this Redis DB, and decides nothing from the number. The names of the two lists are therefore part of this contract.

`progress`: `{ "state": "queued|compiling|running|done", "current": n, "total": m }`

`payload` by kind:

| Kind | Payload |
|---|---|
| `RUN` | `{ language, source, stdin?, instance_id?, flags? }` — with `instance_id` the sample tests of that instance are run; `stdin` and `instance_id` together are refused |
| `SUBMIT` | `{ language, source, instance_id, submission_id, flags? }` — the two ids are integers |
| `GENERATE` | `{ problem_version_id, user_id, meeting_problem_id, seed }` — the two ids and `seed` are integers, `user_id` a UUID |
| `VALIDATE` | `{ language, generator, reference_solution, samples_count, hidden_count, time_limit_ms, allowed_concepts[], comparison_mode }` |
| `ANALYZE` | `{ language, source, required_concepts[] }` |

`result` verdict codes: `AC`, `WA`, `CE`, `RE`, `TLE`, `MLE`, `OLE`, `CONCEPT_NOT_MET`, `OK` (a `RUN` that finished normally; nothing was compared), and for a job as a whole `FAILED`.

For `RUN` the result holds `{ verdict, compile_log, stdout, stderr, exit_code, signal, duration_ms, memory_kb }` with verdict `OK`, `RE`, `TLE`, `MLE` or `OLE`; `stdout` and `stderr` are UTF-8 text (invalid bytes replaced), each cut at 1 MB. On a compile failure it holds only `{ verdict: "CE", compile_log, compile_error }`, where `compile_error` is `compiler` (the compiler refused the source), `timeout` (the compile reached the 10 s limit while it had the CPU), `memory` or `output_too_large`.

Limits the worker applies to a payload: `language` is `c`, `cpp` or `python`; `source` at most 256 KB; `stdin` at most 1 MB. A payload outside them gives `FAILED` with `result.error = "invalid_payload"` and a `message`; it is not retried.

Time: `duration_ms` is CPU time of the program, measured inside the container; starting the container is not counted. `TLE` means the CPU time passed the limit (2 s for C and C++, 5 s for Python), or the wall-clock time passed 2 × limit + 1 s (a program that sleeps or waits).

`flags` (optional, C and C++ only) is the meeting's list of extra compiler flags. Web and worker both accept only these: `-Wall`, `-Wextra`, `-Wshadow`, `-Wpedantic`, `-O0`, `-O1`, `-O2`, `-lm`, and `-std=` followed by `c11`, `c17`, `gnu17` (C) or `c++14`, `c++17`, `c++20`, `gnu++17` (C++); at most 8 flags. Anything else gives `invalid_payload`.

Instance jobs (`RUN` with `instance_id`, and `SUBMIT`): the worker reads `problem_instances` itself and refuses, with `invalid_payload`, an instance whose `user_id` is not the job's `created_by`, or whose version's language is not `language`. The time limit and comparison mode come from the instance's `problem_versions` row, never from the payload.

For `RUN` with `instance_id` the result holds `{ verdict, compile_log, samples: [{ index, verdict, stdout, stderr, exit_code, signal, duration_ms }] }`: one entry per sample test (the first `samples_count` tests of the instance), each `AC`, `WA`, `RE`, `TLE`, `MLE` or `OLE`; the job's `verdict` is `AC` when every sample is, otherwise the first other verdict. Sample input and expected output are not in the result; the web app reads them from the instance to show them, because samples are public to their student. Hidden tests are never run by `RUN`.

For `SUBMIT` the result holds `{ verdict, compile_log, tests: [{ index, verdict, duration_ms }], passed, total, concepts, missing }` over the **hidden** tests only (`index` counts them from 0; samples are never scored). It never holds test input, expected output or program output. `verdict` is `CE` (with `compile_error`, `tests: []`, `passed: 0`), `AC`, the first failing test's verdict, or `CONCEPT_NOT_MET`. Concept analysis runs only when every hidden test passed and the version has `required_in_submission`: `concepts` is then the list of codes found and `missing` the required ones not found; a non-empty `missing` makes the verdict `CONCEPT_NOT_MET` with `passed = total`. Otherwise `concepts` is `null` and `missing` is `[]`. If the student's source cannot be analysed the verdict stays `AC`, `concepts` is `null` and `analysis_failed` is `true`: a failure of our parser is never charged to the student.

The worker does not touch `submissions`: `submission_id` is only echoed in its log. The web app copies a finished `SUBMIT` result into `submissions` and computes scores (`App\Libraries\Penilaian`), in the request that polls the job and again whenever scores are read, so a result is never lost because a browser tab was closed.

For `VALIDATE` the result holds `{ ok, reasons[], warnings[], concepts[], tests, max_cpu_ms }`. `concepts` are the codes detected in the reference solution; `ok` is true exactly when `reasons` is empty. A problem that is refused is a result (`DONE`, `ok: false`), not a failure of the job. A reason or warning is `{ code, where, message, line?, column?, concept?, construct?, verdict?, seed?, index? }`:

| `code` | `where` | Meaning |
|---|---|---|
| `reference_compile_error` | `reference_solution` | does not compile; `line`, `column` and the compiler's message |
| `concept_not_allowed` | `reference_solution` | uses `concept` outside `allowed_concepts`; `construct`, `line`, `column` |
| `analysis_failed` | `reference_solution` | the source could not be analysed |
| `generator_failed` | `generator` | exit code, signal or time limit at `seed` / `index`; `verdict`, `line` when Python names one |
| `generator_output_too_large` | `generator` | one test input above 256 KB, or all of them above 64 MB |
| `generator_output_not_utf8` | `generator` | a test input is not UTF-8 |
| `generator_not_deterministic` | `generator` | the same `seed` and `index` gave different output |
| `reference_failed` | `reference_solution` | `verdict` `RE`, `TLE`, `MLE` or `OLE` at `seed` / `index` |
| warning `generator_ignores_seed` | `generator` | all seeds gave the same inputs |
| warning `reference_empty_output` | `reference_solution` | a test has empty expected output |
| warning `reference_slow` | `reference_solution` | the slowest test used more than half of the time limit |

`line` and `column` count from 1 inside the named source. `message` is technical detail (a compiler line, the last line of stderr); the sentence shown to the user comes from the web app's language files, by `code`.

What `VALIDATE` does: compiles the reference solution; analyses it against `allowed_concepts`; runs the generator for 20 random seeds and every `INDEX` 0 … `samples_count + hidden_count − 1`; runs it twice more for the first 3 of those seeds and compares (same `SEED` and `INDEX` three times); runs the reference solution over all tests of the 20 seeds with `time_limit_ms` as the CPU limit. Everything that can be checked is checked, so one import reports all reasons at once. Payload limits: `samples_count` 2–3, `hidden_count` 10–50, `time_limit_ms` 100–10000, sources at most 256 KB.

For `GENERATE` the result holds `{ ok: true, existed, tests? }` and **never a test**: the worker writes the row in `problem_instances` itself, because a job's result can be read by whoever created the job. An instance that already exists is left untouched (`existed: true`), whatever the seed. A version that is not `APPROVED` gives `invalid_payload`. A generator or reference solution that fails for this seed gives `FAILED` with `result.error = "generation_failed"` and `result.reason = { code, where, verdict?, index? }`, without any program output.

For `ANALYZE` the result holds `{ concepts[], missing[] }`: every concept code found in `source`, and those of `required_concepts` that were not. Source that cannot be parsed gives `FAILED` with `result.error = "analysis_failed"`.

Seed (`SPEC.md` §8.2): the web app computes `HMAC_SHA256(INSTANCE_SECRET, user_id + "|" + problem_version_id)`, takes the first 8 bytes as a big-endian integer and clears the top bit, so `seed` is an integer 0 … 2^63 − 1. The generator receives it in the environment variable `SEED` as decimal text.

Generator and reference solution are the lecturer's code. All their runs for one job happen in **one** container (`SPEC.md` §8.2) under the same limits as any judge container; `/box` is emptied and every left-over process killed between two runs, and each run has its own CPU, wall-clock and output limit. Student code is never run this way: it keeps one new container per test.

The worker connects to MySQL and Redis on `127.0.0.1` (published to loopback only). Its MySQL user is `judge_worker`, whose rights are exactly these three, given by `infra/mysql-hak-judge.sh` as MySQL root after the LokaKode migrations (`infra/deploy.sh lokakode`, `infra/deploy.sh judge` and `infra/tes.sh judge` all run it):

| Table | Rights | Why |
|---|---|---|
| `judge_jobs` | `SELECT`, `UPDATE` | claim a job, write progress and result; it cannot insert or delete jobs |
| `problem_versions` | `SELECT` | generator and reference solution for `GENERATE` |
| `problem_instances` | `SELECT`, `INSERT` | store an instance; it cannot change or delete one |

It cannot read any other table or schema. A later stage that needs the worker to touch another table adds it to that script and to this section.

`created_by` is `users.id` of §3, or `NULL` for a job made by the system itself (the smoke check); such a job can be read by no user.

Judge containers carry the label `lokandita.judge=true`, plus `lokandita.judge.instans=<schema name>` (which worker made it) and `lokandita.judge.berakhir=<unix time>` (after which the reaper may remove it). The reaper removes only containers that have the first label and an expiry in the past. A starting worker removes all containers of its own instance.

### LokaKode tables next to `judge_jobs`

The `lokakode` schema is owned and migrated only by LokaKode. Since stage 6 it holds the academic structure (`SPEC.md` §5): `academic_years`, `courses`, `classes`, `class_teachers`, `enrollments`, `enrollment_moves`, and LokaKode's own append-only `audit_log`. The judge worker has no right on any of these; it gets rights only on the tables named in this section.

Since stage 8 it also holds concepts, meetings and the problem bank (`SPEC.md` §8, §9):

```
concepts             (code PK, grup, name, name_en, name_ar, languages SET('c','cpp','python'), urutan)
meetings             (id, course_id, number 1–16, title, language, enabled)            UNIQUE(course_id, number)
meeting_concepts     (meeting_id, concept_code)       concepts ADDED at that meeting
course_base_concepts (course_id, concept_code)        concepts known before meeting 1
problems             (id, meeting_id, slug)                                            UNIQUE(meeting_id, slug)
problem_versions     (id, problem_id, version, status, language, difficulty, comparison_mode, time_limit_ms,
                      samples_count 2–3, hidden_count 10–50, params JSON, translations JSON, generator,
                      reference_solution, concepts JSON, required_in_submission JSON, content_hash,
                      import_id, created_by, created_at, reviewed_by, reviewed_at, review_note)
meeting_problems     (id, meeting_id, problem_id UNIQUE, problem_version_id)   the APPROVED version in use
problem_instances    (id, user_id, meeting_problem_id, problem_version_id, seed BIGINT UNSIGNED,
                      tests LONGTEXT, created_at)                              UNIQUE(user_id, meeting_problem_id)
imports, import_items                                                          one row per file, one per problem
```

- The concepts allowed at a meeting are the course's base concepts plus the concepts of every meeting of that course with a number up to and including its own.
- `meetings` gained the rest of `SPEC.md` §6 in stage 9a (below).
- `problem_versions.status` is `PENDING_REVIEW`, `APPROVED` or `REJECTED`. `meeting_problems` gets its row at the first approval and then always points at the last approved version.
- `problem_instances.tests` is a JSON array of `{ "in": "<stdin>", "out": "<expected stdout>" }`, the samples first. It is written only by the judge worker and never leaves the server (`SPEC.md` §10).

Since stage 9a it also holds practice and scores (`SPEC.md` §6, §7, §11):

```
meetings              + target_points (default 60), min_mudah_sekali / min_mudah / min_mudah_sedang / min_sedang / min_sulit
                        (default 8 / 8 / 6 / 6 / 4), starter_template NULL, compiler_flags, autocomplete,
                        anonymize_leaderboard, practice_after_close, published_at NULL, published_by, kind 'latihan'|'ujian'
meeting_class_windows (id, meeting_id, class_id, course_id, open_at, close_at, override 'none'|'open'|'closed',
                       late_policy, late_factor, late_until NULL, post_close_visibility, scores_released_at NULL, scores_released_by NULL, updated_by, …)   UNIQUE(meeting_id, class_id)
submissions           (id, user_id, meeting_problem_id, problem_version_id, instance_id, language, source, job_id UNIQUE,
                       status 'MENUNGGU'|'DINILAI'|'GAGAL', verdict, passed, total, score, late, late_factor NULL, practice, duration_ms,
                       compile_log, tests JSON, missing_concepts JSON, created_at, judged_at)
problem_scores        (user_id, meeting_problem_id, meeting_id, difficulty, points, best_score, best_submission_id,
                       attempts, reached_at, updated_at)                                PK(user_id, meeting_problem_id)
meeting_scores        (user_id, meeting_id, total_points, counted_points, target_points, score, surplus,
                       very_easy_counted, submissions, reached_at, updated_at)          PK(user_id, meeting_id)
drafts                (user_id, meeting_problem_id, source, updated_at)                 PK(user_id, meeting_problem_id)
integrity_events      (id, user_id, kind, meeting_problem_id NULL, detail JSON, ip, user_agent, created_at)
ui_prefs              (user_id PK, panels JSON, updated_at)
```

- A meeting's problems reach students only when `published_at` is set and `enabled = 1`. Since stage 9b a student's home page and `GET /latihan/{meeting}` also show the number and title of the other practice meetings (`enabled = 1`) of their own course, with the reason they cannot be worked on yet — not published, or not opened for their class — and nothing else of them; a meeting of another course stays a `404` indistinguishable from a missing one. A window is **open** when `override = 'open'`, or `override = 'none'` and `open_at <= now < close_at`; `override = 'closed'` closes it whatever the times say. A class without a window row is closed. The class must belong to the meeting's course (composite foreign keys).
- Since stage 9b a window also has `late_until` (nullable) and a submission has `late_factor` (nullable) and `practice` (0/1). What a student may submit is decided in one place, `App\Libraries\Ruang::jenis`, when the submission is created:
  - **normal** — the window is open (`late = 0`, `practice = 0`);
  - **late** — the *scheduled* `close_at` has passed, `override = 'none'`, `late_policy = 'multiplier'`, and `late_until` is empty or still ahead: `late = 1` and `late_factor` is copied from the window at that moment; the submission's score is `points × passed / total × late_factor` (after the `CONCEPT_NOT_MET` halving). Changing the window later never changes an existing submission. `override = 'closed'` ends the late period; `override = 'open'` is an open window, not late;
  - **practice** — closed, not late, and `meetings.practice_after_close = 1`: `practice = 1`. The submission is judged and its result is shown to its student, but it is excluded from `problem_scores`, `meeting_scores`, attempt counts, the leaderboard and every analytic. Practice makes the problems visible again even when `post_close_visibility = 'hidden'`;
  - otherwise the submission is refused. A student who is not `AKTIF`, an archived academic year and an unpublished meeting never submit anything.
- `late_policy = 'reject'` stores `late_until = NULL`. A submission has `late = 1` exactly when `late_factor` is set, and is never both late and practice (check constraints).
- **Exam meetings** (`SPEC.md` §6; migration `2026-11-23-000008`): `meetings.kind` is `'latihan'` (default) or `'ujian'`; `meeting_class_windows.scores_released_at` / `scores_released_by` are `NULL` until the scores of that class are released. For `kind = 'ujian'`:
  - `App\Libraries\Ruang::jenis` gives only **normal** while the window is open — never late, never practice — and `Ruang::mode` gives `nilai` (problems hidden) whenever the window is not open; `late_policy`, `late_until`, `post_close_visibility` and `practice_after_close` are not consulted.
  - `meetings.target_points` always equals the points of the approved problems attached (`App\Libraries\Latihan::selaraskanTargetUjian`, called when the type changes, when a problem is approved, and on publishing); `App\Libraries\Penilaian` counts every problem and stores `surplus = 0`, `very_easy_counted = 0`.
  - A student may see scores of a meeting when it is a practice meeting, or when `scores_released_at` is set on the window of a class they are enrolled in. That rule is written once in SQL (`Latihan::sqlNilaiTampak`) and once in PHP (`Ruang::nilaiTampak`). While it is false: `GET /api/executions/{id}` of a `SUBMIT` answers `result: null`, no `meeting`, and `submission` reduced to `{ id, status, verdict, points, compile_log, rahasia: true }` with `passed`, `total`, `score`, `duration_ms` `null`, `tests` and `missing` empty, where `verdict` is `CE` (with the compiler log), `TERKIRIM` (judged, anything else), `FAILED` (judge failure) or `null` (still waiting); the history endpoints answer the same; no page shows a score; `GET /latihan/{meeting}/papan` is `404` for an exam always.
  - Staff routes: `POST /kelas/{class}/pertemuan/{meeting}/buka-selama` (field `menit`, 10–600; whoever may see the class) sets `open_at = now`, `close_at = now + menit`, `override = 'none'`, `late_policy = 'reject'`, `post_close_visibility = 'hidden'`, audit `jendela.dibukaSelama`; `POST /kelas/{class}/pertemuan/{meeting}/rilis` (field `rilis` `1` or `0`; superadmin and the pengampu only, a pengajar gets `403`) sets or clears the release, audit `ujian.nilaiDirilis` / `ujian.rilisDitarik`. Both answer `409` for a practice meeting. The schedule form `POST /kelas/{class}/pertemuan/{meeting}` answers `409` for an exam.
  - `POST /api/integritas` answers `404` unless the problem page itself can be opened now (window open), for every meeting type — it must not reveal that a problem id exists.
- `problem_scores` and `meeting_scores` are derived from `submissions` and are always recomputed in full for one student and one meeting; they are never adjusted incrementally. `points` is 3 / 5 / 8 / 10 / 15 by `difficulty` of the version the student's instance was made from.
- `submissions.tests` is the worker's per-test list `{ index, verdict, duration_ms }`; nothing in these tables holds test input or expected output.
- `integrity_events.kind` and what writes each kind: §17.
- The judge worker has no right on any of these tables.
- **Leaderboard** (`App\Libraries\Papan`): per meeting per class, and per meeting per course within one academic year; only `AKTIF` enrollments that have a `meeting_scores` row; order `score` desc, `surplus` desc, `reached_at` asc, `submissions` asc, equal on all four → equal rank. The ordered rows (user ids and numbers, never names) are cached in Redis DB 0 under `lokakode:papan:<meeting>:kelas:<class>:<stamp>` and `lokakode:papan:<meeting>:tahun:<year>:<stamp>` for at most 300 s; the keys of a meeting are deleted whenever a score of that meeting is recomputed. `<stamp>` is the state of the enrolments behind the board (§18, "Leaderboard cache"): since stage A2 enrolments change in LokaAuth, which cannot delete LokaKode's keys, so a change makes a new key instead. Without Redis the board is computed from MySQL.
- Analytics and exports store nothing: they are computed from `enrollments`, `meeting_scores`, `problem_scores` and `submissions` as they are now, so a class move needs no recompute.
- An instance for a student is requested with one `GENERATE` job whose `idempotency_key` is `gen:<meeting_problem_id>:<user_id>`; pre-generation uses the `low` queue, a student who opens a problem without an instance the `normal` queue.
- Two things the web app does to an existing `GENERATE` row (`App\Libraries\Antrean`): a `FAILED` one is put back to `QUEUED` in place, with `attempts = 0` and the current payload (`ulangi`); a `QUEUED` one on `low` whose student is now waiting gets `priority = 'normal'` and its id is pushed to the normal queue as well (`dahulukan`). The id may then sit in both queues; the conditional claim runs it once.

Every `user_id`, `owner_id`, `actor_id` and similar column in these tables is `users.id` of §3. An enrollment is one row per student per course per academic year; a class move changes `class_id` on that row, so anything that later points at an enrollment follows the student.

## 7. Problem import format

One JSON file per meeting.

```json
{
  "course": "DDP101",
  "meeting": 4,
  "language": "cpp",
  "problems": [
    {
      "slug": "genap-ganjil",
      "difficulty": "mudah",
      "comparison_mode": "trimmed",
      "time_limit_ms": 2000,
      "samples_count": 3,
      "hidden_count": 12,
      "required_concepts_in_submission": [],
      "params": { "batas": 1000 },
      "translations": {
        "id": { "title": "", "statement": "… sampai {{batas}} …", "input_format": "", "output_format": "", "constraints": "" },
        "en": { "title": "", "statement": "", "machine": true }, "ar": { }
      },
      "generator": "…python source…",
      "reference_solution": "…source in the meeting language…"
    }
  ]
}
```

| Field | Rule |
|---|---|
| `course` | Exact course code. Not the course name |
| `meeting` | Integer 1–16 |
| `language` | `c`, `cpp`, `python`; must equal the meeting's language |
| `slug` | `[a-z0-9-]{3,80}`, unique within the meeting |
| `difficulty` | `mudah_sekali`, `mudah`, `mudah_sedang`, `sedang`, `sulit` |
| `comparison_mode` | `exact`, `trimmed`, `token`, `float`; default `trimmed` |
| `time_limit_ms` | Integer 100–10000; default 2000 for `c` and `cpp`, 5000 for `python` |
| `samples_count` | Integer 2–3 |
| `hidden_count` | Integer 10–50 |
| `required_concepts_in_submission` | Array of concept codes valid for the meeting's language; default `[]` |
| `params` | Optional object, name `[a-z_][a-z0-9_]*` → text or number. `{{name}}` in any translated text is replaced by the value, the same for every student; a `{{name}}` without a value in `params` is refused |
| `translations.id` | Required: `title` (at most 190 characters) and `statement` non-empty; `input_format`, `output_format`, `constraints` text, may be empty. Texts are Markdown; raw HTML is shown as text, never executed |
| `translations.en`, `.ar` | Optional. `{}` or absent means not translated. `"machine": true` marks a machine translation (badge until the pengampu clears it) |
| `reference_solution` | Source in the meeting's language, at most 256 KB |
| `generator` | Python; reads env `SEED` (int) and `INDEX` (0 … samples+hidden−1); prints one input; deterministic |

A file whose top level is a one-element array wrapping this object is accepted and unwrapped.

Rules of an import (`SPEC.md` §8.3):

- At most 8 MB and 200 problems per file. Unknown keys are refused, at the top level and inside a problem: a misspelt key must not be silently ignored.
- A mistake above the problems (not JSON, wrong `course`, `meeting` or `language`, unknown key) refuses the whole file; nothing is validated or stored. A mistake inside one problem refuses that problem only.
- Every problem that passes this check is sent to the judge as one `VALIDATE` job (§6) with the meeting's allowed concepts, and is stored only when the judge answers `ok`. It is stored as a new `problem_versions` row with status `PENDING_REVIEW`. These jobs have priority `low` and enter at the front of that queue (§6): an import waits while students are being judged.
- Idempotent by `slug` within the meeting: a problem whose content equals the latest stored version (any status) is reported "unchanged" and creates nothing; changed content creates the next version. The meeting keeps using its approved version until the new one is approved.
- The report names, per problem: accepted, rejected or unchanged; for each reason the part (`generator`, reference solution, or the field), line and column inside that source, and the line of that key in the JSON file.
- Ways in: `php spark soal:impor [file] --oleh <nomor induk of an active superadmin>` (without a file argument it reads the file from standard input; exit code 0 only when the file is accepted and no problem is rejected), the web upload at `POST /impor` (superadmin only, field `berkas`, `.json`), and the edit form of one problem (superadmin and the pengampu), which sends that one problem through the same check and validation. `php spark soal:ekspor <course> <meeting>` prints the latest version of every problem of a meeting in this format; importing that output changes nothing.
- Approval is the web action *Setujui soal ini* (superadmin and the pengampu) or `php spark soal:setujui <course> <meeting> --oleh <nomor induk> [--slug a,b]`, which approves the latest version of every problem of that meeting that is `PENDING_REVIEW`, as that active superadmin or as the pengampu of the course. Both go through `App\Libraries\Soal\Tinjau::setujui`; the command's audit rows carry `lewat: cli`.
- An import is finished by the request that next looks at it (`GET /impor/{id}`, or the CLI's own loop); there is no background process on the web side. Until then nothing reaches students, because a new version always awaits review.
- Every import writes one row to LokaKode's `audit_log`: `soal.impor` (or `soal.impor.ditolak`, `soal.disunting`) with the actor, file name, source and the counts.

## 8. Safe Exam Browser verification

There is **one implementation**, in `packages/lokandita-auth` (namespace `Lokandita\Auth\Seb`), used by every app that requires SEB. What an app supplies is listed under "Shared package and what each app supplies" below. Everything else in this section is the same for every such app.

**LokaKode uses all of it.** **LokaUjian (since stage U4) uses the verification only** — the two header formulas, the settings and `.seb` file builder, the Config Key, the encryption, the lease and the heartbeat — because its configurations belong to an exam, not to a course (the owner's decision of 2026-11-27). Which configuration counts, the tables, the panel, the download and the routes of LokaUjian are §23; the paragraphs below that speak of courses ("Configuration and keys", "Routes", the `Sumber` table) describe LokaKode.

Applies to requests of a user whose global role is `mahasiswa`, after §4 has identified the user: filter `seb` (`Lokandita\Auth\Filters\WajibSeb`) always follows filter `masuk`. Staff are never checked. The User-Agent is never read.

For each such request, with `url` = `APP_URL` origin + the raw path and query of the request line (no fragment; the client's `Host` header is not trusted):

```
X-SafeExamBrowser-ConfigKeyHash  ==  hex( SHA256( url + config_key ) )
X-SafeExamBrowser-RequestHash    ==  hex( SHA256( url + browser_exam_key ) )   for any registered key of the course
```

Both must match **for the same configuration**. The configurations that count for a student are the current ones of the courses in which the student has an `AKTIF` enrollment in the active academic year; a student none of whose courses has a configuration is refused.

`config_key` is computed by the server from the generated configuration exactly as defined by the SEB developer documentation; the `.seb` file is the same configuration, so the two cannot drift. Configurations are stored encrypted with `SEB_ENCRYPTION_KEY`.

### Configuration and keys

```
seb_configs    (id, course_id, version, config_enc MEDIUMBLOB, config_key CHAR(64), created_by, created_at, retired_at NULL)
               UNIQUE(course_id, version); at most one row per course with retired_at IS NULL — the current one
seb_exam_keys  (id, seb_config_id, exam_key CHAR(64), created_by, created_at)      UNIQUE(seb_config_id, exam_key)
```

- One settings array (`Lokandita\Auth\Seb\Setelan::bangun`) is written twice by `Lokandita\Auth\Seb\Plist`: as the XML plist of the file, and as the "SEB-JSON" whose SHA-256 is the Config Key. `config_enc` is that XML, encrypted (libsodium secretbox, key = SHA-256 of `SEB_ENCRYPTION_KEY`, stored as nonce + ciphertext).
- SEB-JSON follows SEB for Windows 3.10.2 (`Json.cs`): keys sorted without regard to case (lower case first on a tie), no whitespace, no escaping, binary data as quoted Base64, `originatorVersion` left out. The generated settings hold only booleans, integers, ASCII strings, one data value, arrays and dictionaries.
- The **Browser Exam Key cannot be computed by the server**: since SEB 3.4 it comes from the client's own integrity module. The pengampu reads it from the SEB Configuration Tool of the client version in use and registers it (lower-case hex, 64 characters, at most 20 per configuration). Keys belong to one configuration row.
- **Rotation** retires the current row and inserts the next `version` with a new `examKeySalt`; the old file and every key registered for it stop matching at once.
- The quit password (12–200 characters) is never stored; the configuration holds its SHA-256 as `hashedQuitPassword`.
- The App Signature Key of SEB 3.5+ is **not** checked: it is exchanged only with SEB Server.

Settings written (key names of SEB for Windows 3.10.2): `startURL` = `APP_URL/beranda`; `quitURL` = `APP_URL/seb/keluar` with `quitURLConfirm`; `allowQuit`, `hashedQuitPassword`; `sendBrowserExamKey` (switches on both headers), `examKeySalt`; `createNewDesktop` = true, `killExplorerShell` = false; `monitorProcesses` = true, `permittedProcesses` = empty, `prohibitedProcesses` (other browsers, remote-control tools, screen recorders, screen-sharing and chat applications; each `os` = 1, `active`, `strongKill`; no system process); `allowVirtualMachine`, `enablePrintScreen`, `allowScreenCapture`, `allowScreenSharing` = false; `allowedDisplaysMaxNumber` = 1; `URLFilterEnable` with one allow rule per origin of `APP_URL`, `AUTH_PUBLIC_URL` and `PORTAL_URL` (exact host, `https://.<host>`); `allowDeveloperConsole`, `allowDownloads`, `allowUploads`, `allowSpellCheck`, `allowPDFReaderToolbar`, `allowApplicationLog` = false; `clipboardPolicy` = 2 (isolated); cookies cleared at start and end. The allowed-URL list is never taken from a form.

The `.seb` file is `gzip( "plnd" + gzip( plist XML ) )`: not password-protected, so a double click opens it. Its download name is `<app name>-<course code>.seb` (`LokaKode-DDP101.seb`).

### Lease, heartbeat and refusal

- A request that passes sets the Redis key `<app>:seb:sewa:<user id>:<SHA-256 of the session cookie>` for 30 s, in the app's own Redis DB (`<app>` is `LOKANDITA_APP`; for LokaKode `lokakode:seb:sewa:…`, DB 0), and the page loads `/js/seb.js`, which sends `POST /api/seb/denyut` every 25 s. The heartbeat is an ordinary checked request; it answers `{ "ok": true, "sewa": 30 }`.
- A request that fails is answered `403`: for a path under `/api/` as `{ "error": "seb_wajib", "message": … }`, otherwise as a page that names the reason (`tanpa_header`, `tanpa_konfigurasi`, `kunci_konfigurasi`, `kunci_peramban`) and links to `/seb`. On a refused heartbeat the page reloads itself and so shows that page: a lost or invalid header ends the session in that app within 30 s.
- Nothing is revoked in LokaAuth: the student's session stays alive, and the app simply answers `403` until the headers match again. In LokaKode, drafts and accepted submissions are untouched.
- Integrity events (`integrity_events.kind`): `seb_terminated` when the refused request still held a lease (it was inside a valid SEB a moment ago; always recorded, lease deleted), otherwise `seb_rejected` (at most one per user per minute; Redis key `<app>:laju:seb:<user id>`). `detail` is `{ alasan, jalur }`. The row is written by the app (`Sumber::catatPeristiwa`) into its own `integrity_events`.
- Without Redis the check itself still works; only the lease, and with it the difference between the two kinds, is lost (`seb.sewa_gagal` in the log).

### `SEB_ENFORCEMENT`

`enabled` or `disabled`; any other value stops the container at start. With `disabled` the filter checks nothing and every page of a mahasiswa carries the red banner "MODE UJI: penegakan SEB dinonaktifkan" (`Lokandita\Auth\Sisipan`, drawn by the shared layout); the container logs that state at start. Configurations, keys, the download and `/seb/periksa` work in both modes.

### Routes

| Route | Who | Does |
|---|---|---|
| `GET /seb` | public | instructions; lists the courses that have a configuration; states the supported client (SEB 3.10.x, Windows x64) |
| `GET /seb/unduh/<course code>.seb` | public | the current file of that course; `404` when there is none |
| `GET /seb/periksa` | public, `noindex` | whether each header arrived and, per configured course, whether it matches; never shows a key |
| `GET /seb/keluar` | public | the `quitURL`: SEB closes when it is opened; an ordinary browser gets a short explanation |
| `GET /mata-kuliah/{id}/seb` | superadmin, pengampu of the course | the panel |
| `POST /mata-kuliah/{id}/seb` | same | field `sandi_keluar`: create, or rotate |
| `POST /mata-kuliah/{id}/seb/kunci` | same | field `kunci`: Browser Exam Keys, one per line, replacing the list |
| `POST /api/seb/denyut` | mahasiswa | heartbeat |

Filter `seb` is on every route a mahasiswa can open **except** `GET /data-saya` and `POST /data-saya/unduh` (§14): the right to one's own data does not depend on SEB, and the SEB configuration forbids downloads. The account routes of §4 (`/keluar`, `/sesi/perpanjang`, `/preferensi`) are not checked either, so logging out always works.

Audit (the app's own `audit_log`, through `Sumber::catatAudit`, in the transaction of the change): `seb.dibuat`, `seb.dirotasi` (`{ versi }`), `seb.kunci` (`{ versi, jumlah }`) — never a key or a password.

### Shared package and what each app supplies

In `packages/lokandita-auth` (moved out of LokaKode in LokaUjian stage U0, behaviour unchanged):

| Part | Does |
|---|---|
| `Lokandita\Auth\Seb\Seb` | `diberlakukan()`, `asal()`, `url()`, `kandidat($userId)`, `semuaAktif()`, `periksa($request, $kandidat)`, `perpanjangSewa()`, `akhiriSewa()`; the configuration store `aktif()`, `buat()`, `daftarkanKunci()`, `kunciTerdaftar()`, `berkas()`; constants for headers, lease, heartbeat, minimum quit password |
| `Seb\Setelan`, `Seb\Plist`, `Seb\Brankas` | the settings array; XML plist, SEB-JSON and Config Key; encryption with `SEB_ENCRYPTION_KEY` |
| `Filters\WajibSeb` | the filter; the app gives it the alias `seb` |
| `Controllers\Seb`, `Controllers\SebKelola`, `Routes::seb()` | every route of the table above, with the same paths and filters in every app |
| views `seb_*`, language file `Seb` (`id`, `en`, `ar`; `{0}` is the app's name), `js/seb.js`, `js/seb-periksa.js` | pages, texts, heartbeat script. The image build copies `js/` to `public/js/` of every app |

Supplied by the app:

- `app/Config/Seb.php` with `public string $sumber`: the class that implements `Lokandita\Auth\Seb\Sumber`. The package never reads a course, class or enrollment itself.

| Method of `Sumber` | Returns or does |
|---|---|
| `matkulMahasiswa(string $userId): list<int>` | course ids whose configuration counts for this student: `AKTIF` enrollment in the active academic year |
| `matkul(list<int> $ids): list<{id, code, name}>` | code and name of courses, **ordered by code by the database** |
| `matkulDariKode(string $kode): ?{id, code, name}` | the course of a code, for the download |
| `matkulUntukPanel(Identity $siapa, int $id): ?{id, code, name, boleh_kelola}` | `null` = does not exist or outside what this user may see (`404`); `boleh_kelola` false = visible but not its manager (`403`); true = superadmin or the pengampu |
| `navigasi(Identity $siapa): string` | the app's navigation HTML for the panel page |
| `redis(): \Redis` | the app's Redis connection, for the lease and the rate limit |
| `catatPeristiwa(string $userId, string $jenis, array $detail, RequestInterface $request): void` | writes `seb_rejected` / `seb_terminated` with IP and user agent |
| `catatAudit(string $aksi, int $matkulId, array $detail): void` | writes the audit rows above |

- Tables `seb_configs` and `seb_exam_keys` in the app's own schema, created by the app's own migration and read by the package through the app's default connection. A configuration belongs to one app: `startURL`, `quitURL` and the URL filter come from that app's `APP_URL`.
- `SEB_ENCRYPTION_KEY` and `SEB_ENFORCEMENT`, one value per app in its own `.env`.
- Language file `SebApl` with the three sentences that differ per app: `tersimpan` (refusal page: what stays saved), `selesai` (last step of the instructions), `putus` (what happens when SEB closes or the connection drops).
- Which routes carry filter `seb`.

LokaKode's implementation is `App\Libraries\SumberSeb`, which reads LokaKode's own tables.

## 9. Docker networks and names

| Network | Members | Purpose |
|---|---|---|
| `edge` | caddy, auth, lokakode, portal, lokaujian, lokakelas | Public HTTP from Caddy to apps |
| `internal` | auth (alias `auth-internal`), lokakode, portal, lokaujian, lokakelas | App-to-LokaAuth calls |
| `data` | auth, lokakode, portal, lokaujian, lokaujian-jadwal, lokakelas, mysql, redis | Database and cache |

- Container names: `caddy`, `mysql`, `redis`, `auth`, `lokakode`, `portal`, `lokaujian`, `lokaujian-jadwal`, `lokakelas`. LokaKelas has no scheduler and no worker.
- Every app container serves HTTP on port **8080**. No app publishes a port to the host.
- `lokaujian-jadwal` (since stage U3) is the scheduler of §21: the image `lokandita/lokaujian:aktif`, the same `.env` as `lokaujian`, on `data` only, no HTTP, no volume.
- Caddy reaches apps by container name on `edge`. Apps reach LokaAuth **only** by `auth-internal` on `internal`.
- MySQL `3306` and Redis `6379` are published on `127.0.0.1` only, for the worker and for CLI use.
- MySQL runs with `max_connections = 500` (`infra/compose.yml`; since LokaUjian stage U6). The default of 151 is not enough: every app container has up to 150 Apache workers and one request of a client app holds up to three connections (its own schema, `identity_reader`, and for LokaUjian and LokaKelas `roster_reader`). The roster move of stage A1 added no connection: LokaKode reads the roster on the connection of its own schema. `infra/smoke.sh` fails when the running server allows fewer than 500.
- Named volumes (Compose project `lokandita`): `lokandita_mysql_data`, `lokandita_redis_data`, `lokandita_caddy_data`, `lokandita_caddy_config`, `lokandita_portal_media` (the Portal's uploaded hero photos, §16), and `lokandita_lokaujian_media` (Compose name `lokaujian_media`; LokaUjian's question pictures, §20, mounted at `/srv/media` in `lokaujian` only), and `lokandita_lokakelas_berkas` (LokaKelas's files, "File volume" below).
- LokaAuth must not decide trust from the caller's IP or subnet.
- The `internal` network is created with `internal: true`: it has no route out of the host.
- Compose project name is `lokandita`; the file is `infra/compose.yml`. App images are `lokandita/<app>:<commit>`, and the one in use also carries the tag `aktif`.

### File volume (LokaKelas, since stage K1)

| Item | Value |
|---|---|
| Volume | `lokandita_lokakelas_berkas` (Compose name `lokakelas_berkas`) |
| Mounted at | `/srv/berkas` in `lokakelas` — deliberately not `/srv/media`, which Apache's shared configuration serves under `/media/`. No Apache configuration names `/srv/berkas`; the directory exists only in LokaKelas's image, owned by `www-data`, mode 750 |
| Mounted in | **`lokakelas` only** |
| Must NOT mount it | `auth`, `lokakode`, `portal`, `lokaujian`, `lokaujian-jadwal`, `caddy`, `mysql`, `redis`, every test container (of any app, LokaKelas included), and **every judge container** (label `lokandita.judge=true`) |
| Judge worker | a process on the host, user `deploy`. It passes exactly one mount to a judge container, the job directory read-only at `/src` (§6), and cannot read the volume's directory under `/var/lib/docker` (root, mode 710) |
| Name of a file | `<first two characters of the key>/<key>`; the key is 32 random hexadecimal characters, never derived from an upload; no extension |
| Content | written once, never changed or deleted; mode 440. A file being written sits in `/srv/berkas/.sementara/` and gets its name only when complete (`link()`, which cannot overwrite) |
| Way in and out | only `App\Libraries\Berkas\Penyimpanan` in LokaKelas. No file is answered as a static file: `/berkas/…`, `/media/…` and `/srv/berkas/…` of `lokakelas` answer `403` or `404` |
| Test file | key `00000000000000000000000000000000`, 65 bytes of fixed text, no person's data. `php spark berkas:uji` creates it once and afterwards only verifies it; `infra/deploy.sh lokakelas` runs it. It exists so that every backup and every restore test verifies at least one real file (§11). It is never removed |
| Tests | test containers have no volume; their `/srv/berkas` is the image's own directory |

**A known limit, accepted by the owner on 2026-11-29:** the backup of these files (§11) lies in `BACKUP_DIR`, owned by `deploy` like every database dump and every `.env` — the user the judge worker runs as. Judge *containers* cannot see it; the worker *process* could read it, as it could already read the dumps. Changing that needs root on the host and is outside this stage.

Proven by `infra/smoke.sh` check 26 (the mounts of every existing container), `infra/tes-infra.sh` A5, and `judge/tests/test_kotak_jahat.py` (a real hostile program inside a judge container, and the container's mounts read from Docker while it runs).

### Edge (Caddy)

- Public hosts are derived from `DOMAIN`: `DOMAIN` → `portal`, `www.DOMAIN` → 301 to `DOMAIN`, `auth.DOMAIN` → `auth`, `lokakode.DOMAIN` → `lokakode`, `lokaujian.DOMAIN` → `lokaujian`, `lokakelas.DOMAIN` → `lokakelas`.
- `/internal` and `/internal/*` are answered `404` by Caddy on all six hosts before anything else, whether the host is open or in maintenance.
- A host is in **maintenance** unless the file `infra/caddy/bendera/<app>.buka` exists (`infra/pemeliharaan.sh <auth|lokakode|portal|lokaujian|lokakelas> on|off`, `status`). The flag is server state and is git-ignored. A fresh checkout is therefore fully in maintenance. `lokakelas` stays in maintenance until the owner opens it; no script opens it.
- Maintenance answers every path with `503`, `Retry-After: 3600` and the static page in `infra/caddy/situs/`; its assets live under `/_pemeliharaan/`.
- **Gate pass of LokaKelas (since stage K2, until the host opens in K7).** While `lokakelas` is in maintenance, a browser that carries the pass cookie is forwarded to the app, so that the owner can run a stage gate without opening the host to every account. The secret is the content of `infra/caddy/bendera/lokakelas.gerbang` — 64 hexadecimal characters, mode 600, server state like the flags, git-ignored, **not an environment variable** (Caddy reads the file on each request, so nothing is restarted). `infra/pemeliharaan.sh lokakelas gerbang` creates it once and prints the command that shows the link, never the secret; `infra/pemeliharaan.sh lokakelas gerbang-cabut` removes it, which ends every pass at once. `GET https://lokakelas.DOMAIN/_gerbang/<secret>` answers `303` to `/` and sets `__Host-gerbang=<secret>` (`Secure`, `HttpOnly`, `SameSite=Lax`, 12 hours); a request whose `__Host-gerbang` cookie equals the secret is forwarded. Without the file, with a file that does not hold 64 characters, with another cookie value or another secret in the link, the answer is the maintenance `503`. The pass only passes the edge: the app still demands a session and `lokakelas` access (§4). Only the site block of `lokakelas` has it; the block shared by the other hosts is unchanged. `/internal` stays `404` with or without a pass.
- **Request body limit, `lokakelas` only (since LokaKelas K3; §10 "Upload limits").** The site block of `lokakelas` refuses a request whose declared `Content-Length` is above **134,217,728 bytes (128 MB)** with `413` before reading its body, and cuts a body without a declared length at the same size (`request_body max_size 128MB`). The answer is the static page `infra/caddy/situs/413.html` — Indonesian, English and Arabic on one page, because the edge does not know the user's language — with the headers of the maintenance page and `Cache-Control: no-store`. A request body that is **not `multipart/form-data`** (JSON, urlencoded, raw, or no `Content-Type`) is limited to **2,097,152 bytes (2 MB)** in the same two ways (`413` on a larger declared length; `request_body max_size 2MB` otherwise): PHP holds such a body in memory as a whole, and a 100 MB one exhausts `memory_limit` and ends in an empty `500`. File uploads are always multipart, which PHP writes to temporary files; the largest form without a file is far below 2 MB. This limit exists at the edge only — a request made to the container from inside the Docker network is not covered. The limits apply in maintenance too. `/_pemeliharaan/*` of that host is always answered by Caddy (the style sheet of the 413 page), also once the host is open. The block shared by the other hosts is unchanged: Caddy sets no limit there, and upload limits are PHP's and the app's.
- Caddy sets `Strict-Transport-Security` on every response. All other security headers are set by Caddy only on the maintenance page; on an open host they are the app's job (`SPEC.md` §16).

## 10. Environment variables

One `.env` per component, in the component's own directory, git-ignored, mode 600. The same file is used at build time and at run time. A committed `.env.example` lists every key. `infra/cek-env.sh` fails when `.env` lacks a key present in `.env.example`.

Each app validates its required variables at start and exits naming the missing one.

| Variable | auth | lokakode | portal | lokaujian | lokakelas | judge |
|---|---|---|---|---|---|---|
| `APP_URL` | ✔ | ✔ | ✔ | ✔ | ✔ | |
| `CONTACT_EMAIL` | ✔ | ✔ | ✔ | ✔ | ✔ | |
| `COOKIE_DOMAIN` (`.lokandita.com`) | ✔ | ✔ | ✔ | ✔ | ✔ | |
| `ALLOWED_HOSTS` (comma list; holds the host of every app) | ✔ | | | | | |
| `PORTAL_URL` | ✔ | ✔ | ✔ | ✔ | ✔ | |
| `LOKAKODE_URL` (address of LokaKode for links from the Portal) | | | ✔ | | | |
| `LOKAUJIAN_URL` (address of LokaUjian for links from the Portal; since LokaUjian stage U6) | | | ✔ | | | |
| `DB_DSN` (own schema) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| `IDENTITY_READER_DSN` | | ✔ | ✔ | ✔ | ✔ | |
| `ROSTER_READER_DSN` (§18) | | | | ✔ | ✔ | |
| `ROSTER_SCHEMA` (§18; `roster`) | ✔ (since A2) | | | | | |
| `REDIS_URL` | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| `JUDGE_QUEUE_REDIS_URL` (the Redis DB that holds the judge queues, §6; read-only use) | | | | ✔ (since U6) | | |
| `AUTH_PUBLIC_URL`, `AUTH_LOGIN_URL` | | ✔ | ✔ | ✔ | ✔ | |
| `AUTH_INTERNAL_URL` (`http://auth-internal:8080`) | | ✔ | ✔ | ✔ | ✔ | |
| `AUTH_SERVICE_TOKEN` | | ✔ | ✔ | ✔ | ✔ | |
| `SERVICE_TOKEN_PORTAL`, `SERVICE_TOKEN_LOKAKODE`, `SERVICE_TOKEN_LOKAUJIAN`, `SERVICE_TOKEN_LOKAKELAS` (since LokaKelas K1) | ✔ | | | | | |
| `MFA_ENCRYPTION_KEY` | ✔ | | | | | |
| `INSTANCE_SECRET` | | ✔ | | | | |
| `SEB_ENCRYPTION_KEY` | | ✔ | | ✔ (since U4) | | |
| `SEB_ENFORCEMENT` | | ✔ | | ✔ (since U3) | | |
| `JUDGE_CONCURRENCY` | | | | | | ✔ |

LokaUjian has `SEB_ENFORCEMENT` since stage U3 and its own `SEB_ENCRYPTION_KEY` since U4 (§23): a secret of LokaUjian alone, different from LokaKode's, which must not change while configurations exist and is included in every backup. `lokaujian-jadwal` uses `apps/lokaujian/.env`, the same file as `lokaujian`; its entrypoint runs the same check of required variables and exits with code 78 when one is missing.

`infra/.env` (Caddy, MySQL, Redis, backup):

| Variable | Used for |
|---|---|
| `DOMAIN` | Public host names (§9) |
| `CONTACT_EMAIL` | Shown on the maintenance page |
| `ACME_EMAIL`, `ACME_CA` | Let's Encrypt account address and directory URL |
| `MYSQL_ROOT_PASSWORD` | MySQL root; used only by `infra/` scripts through `docker exec` |
| `DB_PASSWORD_AUTH`, `DB_PASSWORD_LOKAKODE`, `DB_PASSWORD_PORTAL`, `DB_PASSWORD_LOKAUJIAN`, `DB_PASSWORD_LOKAKELAS`, `DB_PASSWORD_IDENTITY_READER`, `DB_PASSWORD_JUDGE`, `DB_PASSWORD_ROSTER_READER` | Passwords of the MySQL users below; each must equal the password inside the matching DSN |
| `REDIS_PASSWORD` | Redis `requirepass`; must equal the password inside every `REDIS_URL` |
| `BACKUP_DIR`, `BACKUP_RETENTION_DAYS` | `infra/backup.sh` |

Formats:

- `DB_DSN`, `IDENTITY_READER_DSN`, `ROSTER_READER_DSN`: `MySQLi://<user>:<password>@mysql:3306/<schema>`. Apps parse it with `Lokandita\Auth\Dsn`, never through CI4's own DSN parser.
- `REDIS_URL`: `redis://:<password>@redis:6379/<db>`. Redis DB `0` = lokakode (and the judge queue, §6), `1` = auth, `2` = portal, `3` = lokaujian, `4` = lokakelas, `15` = tests (§12).
- `JUDGE_QUEUE_REDIS_URL` (LokaUjian only): the same form, with the DB of the judge queues — `0` in production. `infra/tes.sh` rewrites it to DB `15` like `REDIS_URL` and refuses anything else, so a test never reads the production queue.
- Secrets are lowercase hex (`openssl rand -hex 32`), so they are safe inside a URL without escaping.

MySQL schemas and users, created by `infra/mysql-init.sh` (idempotent, never touches tables):

| User | Rights |
|---|---|
| `auth_app` | all on `identity`, `identity_test`, and on the core schema `roster`, `roster_test` (§18) |
| `lokakode_app` | all on `lokakode`, `lokakode_test`; on the six roster tables in `roster` the table rights of §18, from `infra/mysql-pindah-roster.sh` |
| `portal_app` | all on `portal`, `portal_test` |
| `lokaujian_app` | all on `lokaujian`, `lokaujian_test`; nothing on any other schema |
| `lokakelas_app` (since LokaKelas K1) | all on `lokakelas`, `lokakelas_test`; nothing on any other schema — it cannot read or write the roster, the identity schema or another app's schema |
| `identity_reader` | none from `mysql-init.sh`; `SELECT` on the three objects of §3 from `infra/mysql-hak-reader.sh` |
| `judge_worker` | none from `mysql-init.sh`; `SELECT, UPDATE` on `judge_jobs` from `infra/mysql-hak-judge.sh` (§6) |
| `roster_reader` | none from `mysql-init.sh`; `SELECT` on the five views of §18 in `roster` from `infra/mysql-hak-roster.sh` |

Rules:

- **`.env.example` is the list of required variables.** The container entrypoint reads the app's `.env.example` and refuses to start, naming the variable, when any key in it is missing or empty in the environment. Adding a key to `.env.example` therefore adds it to startup validation.
- The `.env` file reaches the container through `env_file` in Compose; it is never copied into an image.
- In `.env.example`, `{{NAME}}` marks a secret. `infra/buat-env.sh` creates all `.env` files once on a new server and refuses to run if any exists. `infra/cek-env.sh` also fails on an empty value, a leftover `{{…}}`, a quoted value, or a file mode other than 600.
- `LOKANDITA_APP` and `LOKANDITA_COMMIT` are baked into the image by `infra/deploy.sh`. They are not `.env` variables.
- `judge/.env` holds `DB_DSN` (user `judge_worker`), `REDIS_URL` (DB `0`) and `JUDGE_CONCURRENCY` (1–32). The worker runs on the host, so both addresses use `127.0.0.1` instead of the container names. The worker reads `judge/.env.example` as its list of required variables and refuses to start, naming the variable, when one is missing or empty.

`SEB_ENFORCEMENT` is `enabled` or `disabled` (§8); `packages/lokandita-auth/bin/cek-env.php` refuses any other value at container start and logs which of the two is in force. `SEB_ENCRYPTION_KEY` must not change while configurations exist: a stored configuration could no longer be opened and every course would need a rotation.

`INSTANCE_SECRET` must never change once students have instances. It and `SEB_ENCRYPTION_KEY` are included in every backup.

`ROSTER_SCHEMA` (LokaAuth only, since stage A2) is the name of the roster schema, `roster`. LokaAuth reaches the roster on the connection of `DB_DSN` (user `auth_app`), with this name in front of every roster table; it accepts only `roster` and, in tests, `roster_test` (`infra/tes.sh` rewrites it and refuses anything else).

LokaKelas (since stage K1) has no variable of its own beyond those every client app has. `LOKAKELAS_URL` (Portal) does not exist yet: it comes when the Portal's card becomes a link (K7), as `LOKAUJIAN_URL` did. There is **no variable for the storage path or the upload limits**: both are fixed by this contract.

### Upload limits

| Kind | Limit per file | Checked by |
|---|---|---|
| Materi (LokaKelas, since K3); announcement attachment (from K5) | **50 MB = 52,428,800 bytes** | the app (`App\Libraries\Berkas\Unggah::MAKS_MATERI`), with a sentence in the user's language that names the limit and says to share the file as a *Tautan* materi instead; `413` |
| Kiriman, feedback file (LokaKelas, since K4) | **20 MB = 20,971,520 bytes** per file, at most 5 files per kiriman (the tugas sets 1–5), one feedback file per mark | the app (`App\Libraries\Berkas\Unggah::MAKS_KIRIMAN`, `terimaBanyak`), with a sentence in the user's language that names the file and the limit and says to put the file in cloud storage and send its link instead; `413`. **Every file of a kiriman is checked before any is stored**: one refused file refuses the whole kiriman and nothing is written. `/js/unggah.js` checks size and count in the browser first (convenience only). The layers above 64 MB answer as for materi; the static sentence of `App\Filters\BatasUnggah` and of the edge still names 50 MB, the larger of the two limits |
| PHP in `lokakelas` | `upload_max_filesize = 64M`, `post_max_size = 128M` | `conf.d/zz-lokakelas-unggah.ini`, written by `infra/docker/app.Dockerfile` only when `APP=lokakelas`; above the app's limits on purpose, so that a slightly larger file gets the app's message instead of being dropped by PHP |
| PHP in `auth`, `lokakode`, `portal`, `lokaujian` | `24M` / `25M`, unchanged | `conf.d/lokandita.ini`; the image build fails when another app's image has other values or a `/srv/berkas` directory |
| Caddy, host `lokakelas` (since K3) | 128 MB per request | §9 "Edge": `413` with a static page in three languages. The outermost and loosest layer on purpose: it stops uploads far above anything the app accepts, and leaves everything up to PHP's `post_max_size` to the inner layers, whose message is better |
| Caddy, host `lokakelas`, body that is not `multipart/form-data` (since K3) | 2 MB per request | §9 "Edge": `413` with the same static page. No form of the app sends such a body; the limit keeps a large non-file body away from PHP's memory |
| Caddy, other hosts | no request body limit | |

`infra/smoke.sh` check 28 reads the PHP values from every running container; check 34 asks the edge.

**Who answers an upload that is too big (LokaKelas, since K3)** — the same sentence at every layer, and nothing is written:

| Size of the file / request | Stopped by | Answer |
|---|---|---|
| file above 50 MB, chosen in the form | `/js/unggah.js` in the browser, before anything is sent | the sentence under the file field; the form cannot be submitted. A convenience only — every layer below still checks |
| file above 50 MB up to 64 MB | the app, after the upload arrived | `413`, the form again with the sentence |
| file above 64 MB (`upload_max_filesize`) | PHP marks the file `UPLOAD_ERR_INI_SIZE`; the form fields survive | the app answers as above |
| request above 128 MB that reaches PHP (`post_max_size`) | PHP drops **all** form fields, the CSRF token included | `App\Filters\BatasUnggah`, a global filter that runs **before** the CSRF filter: `413`, the sentence in all three languages (the user's language is not known before the login filter). Without it the user would get a bare `403` from the CSRF filter |
| request above 128 MB | Caddy | `413`, static page in three languages |

**Measured in K3 (2026-12-01)** on the LokaKelas image, Apache with `mod_php`, `max_input_time = 60`: an 18 MB upload throttled to 200 KB/s took 92 seconds, all 18,874,575 bytes were read and the application was started afterwards — **a slow upload is not cut at 60 seconds**, so `max_input_time` and `max_execution_time` are left at PHP's defaults. Measured without Caddy in front.

`ROSTER_READER_DSN` is `MySQLi://roster_reader:<password>@mysql:3306/roster` — the schema that holds the roster views (until stage A1 it was `lokakode`). The schema name appears nowhere in a reader's code, which connects through `Lokandita\Auth\RosterDb` and names only the views. Every reader app carries the same variable with the same value.

Values are written without quotes.

## 11. Deploy and verification

- `infra/deploy.sh <auth|lokakode|portal|lokaujian|lokakelas>` builds the image tagged with the current Git commit, runs the app's migrations from that image (and for `auth` the reader grants of §3), starts it, and fails unless the running container reports that commit at `GET /healthz` (`{ "app": "...", "commit": "..." }`).
- `infra/deploy.sh lokaujian` also recreates `lokaujian-jadwal` from the new image and fails unless the scheduler's heartbeat (§21) carries the deployed commit **and was written by the new container** (`nama` begins with its host name) — a heartbeat outlives its writer by up to 60 seconds, so on a redeploy of the same commit the commit alone proves nothing. It waits up to 90 seconds, because a new scheduler watches an old heartbeat for up to 25 seconds before taking over.
- `infra/deploy.sh lokakelas` (since LokaKelas K1) also fails unless `/srv/berkas` of the new container is the volume `lokandita_lokakelas_berkas` and `php spark berkas:uji` finds the test file intact (§9 "File volume"). Its schema is created empty by `infra/mysql-init.sh`; since stage K2 its migrations run like every app's (§25).
- `infra/deploy.sh infra` starts MySQL, Redis and Caddy, runs `infra/mysql-init.sh`, and reloads the Caddyfile.
- `infra/deploy.sh lokakode` runs `infra/mysql-hak-judge.sh` after LokaKode's migrations, because `judge_jobs` lives in LokaKode's schema, and `infra/mysql-pindah-roster.sh pasang lokakode` (§18), which puts the old-name views, the contract views and their grants in place again. It never moves tables: with the roster tables still in `lokakode` (a new server) it fails and names the command. The `roster` schema and `roster_reader` must exist first (`infra/deploy.sh infra`).
- `deploy.sh` refuses to run when the working tree has uncommitted or untracked changes, runs `infra/cek-env.sh` first, and warns when the commit is not on `origin`.
- `/healthz` is served by every app container on port 8080 with `Cache-Control: no-store`. `deploy.sh` reads it from inside the container, so it works while the host is in maintenance.
- `infra/smoke.sh` checks, with real requests:
  1. each public host answers over HTTPS;
  2. `/internal/anything` returns 404 from the internet on every host;
  3. from inside `lokakode`, `portal` and `lokaujian`, `POST auth-internal:8080/internal/session/touch` with the app's token and a bogus `sid` returns **422 or 404-with-JSON, not 401** — proving network, name and token are right;
  4. the same call with a wrong token returns 401;
  5. `identity_reader` can select from `session_identity` and cannot select from `users`, asked through `IDENTITY_READER_DSN` of `lokakode` and of `lokaujian`;
  6. the judge worker is running and a trivial `RUN` job completes.
  7. the judge validates a small built-in problem: one `VALIDATE` job through LokaKode (`php spark judge:coba --validasi`) answers `ok` after 240 tests; nothing is stored in the problem bank.
  8. public pages and the way in (stage 11), asked directly at the app container from another app container, with the `X-Forwarded-Proto: https` header Caddy sends, so that it also works while a host is in maintenance: `GET /` of `portal` and of `lokakode` without a cookie answers `200` with an indexable page; `GET /beranda` of both without a cookie redirects to `AUTH_LOGIN_URL` with `next` equal to that app's own `/beranda`; `GET /privasi` of `portal` answers `200`.
  9. the Portal's hero photo (stage 11c, §16), asked the same way: the first AVIF file named by the landing page answers `200 image/avif`, and `/media/hero/smoke.php` answers `403`.
  10. Safe Exam Browser (stage 10a, §8), asked the same way: `GET /seb` of `lokakode` answers `200` and names the state of enforcement that the running container has; `GET /seb/periksa` answers `200` and reports no SEB header; `SEB_ENFORCEMENT` in the running container equals the value in `apps/lokakode/.env`. `disabled` passes, with a warning line that says students are not required to use SEB.
  11. integrity and communication (stage 10b, §17): the `lokakode` schema has the tables `notifications`, `clarifications` and `announcements`; asked as in check 8, `GET /notifikasi`, `/pengumuman`, `/kelas/1/integritas`, `/kelas/1/klarifikasi` and `/kelas/1/pengumuman` of `lokakode` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address (the route exists in the running code); `GET /ketentuan` of `portal` in Indonesian holds the sentence on unusual typing — it fails when a text override (§15) of that page lacks the sentence. Since LokaUjian stage U6 also: `GET /privasi` of `portal` in Indonesian names LokaUjian and says that exam answers are not deleted automatically (`SPEC-LOKAUJIAN.md` §13).
  12. brand (§16 "Brand files"), asked as in check 8: `auth`, `portal`, `lokakode`, `lokaujian` and (since LokaKelas K1) `lokakelas` each answer `200` for `/favicon.ico`, `/merek/icon-{16,32,180,192,512}.png`, `/merek/logo-{terang,gelap}.webp` and a `/merek/site.webmanifest` that is JSON with a name and two icons; `GET /` of `portal` carries the six app cards in the order of §16, and — since LokaUjian stage U6 — the card of `lokaujian` is a link to the host of LokaUjian; no public page of `portal` and not the landing of `lokakode` contains "LokaAuth" — it fails when a text override (§15) brings the name back.
  13. roster views (§18), through `ROSTER_READER_DSN` from inside `lokaujian`: the user is `roster_reader`; `SELECT COUNT(*)` works on each of the five views; `SELECT` on `enrollments` and on `submissions` and `INSERT` into `roster_classes` are each refused with error 1142; the count of each view equals the count of its table, asked through `lokakode` by the table's old name. Only counts are printed.
  14. the way into LokaUjian (stage U1, §19), asked as in check 8 from inside `portal`: `GET /` of `lokaujian` without a cookie answers `200` with `noindex, nofollow` and a link to `/beranda`; `GET /beranda`, `/mata-kuliah`, `/mata-kuliah/1` and `/kelas/1` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address.
  15. question pictures of LokaUjian (stage U2, §20), asked as in check 8 from inside `portal`: `GET /media/soal/smoke.png` and `/media/soal/smoke.php` of `lokaujian` answer `403`; `GET /gambar/<32 zeros>`, `/mata-kuliah/1/bank` and `/mata-kuliah/1/ujian` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address; `/srv/media` of the running `lokaujian` container is the volume `lokandita_lokaujian_media`.
  16. the scheduler of LokaUjian (stage U3, §21): the heartbeat `lokaujian:jadwal` exists, carries the current `HEAD`, was written by the running `lokaujian-jadwal` container, and its `waktu` is younger than 60 seconds; the container is running.
  18. routes of LokaUjian (stages U3 and U5, §22, §24), asked as in check 8 from inside `portal`: `GET /mata-kuliah/1/ujian/1/sunting`, `/sesi/1`, `/sesi/1/pratinjau`, `/ujian-saya/1`, `/ujian-saya/1/kerjakan` and `/api/sesi/1/keadaan` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address; the `lokaujian` schema has the seven tables of §22. Since stage U5 also `GET /sesi/1/langsung`, `/mata-kuliah/1/ujian/1/koreksi`, `/ujian-saya/1/tinjau`, `/audit` and `/data-saya`, and the schema has `time_grants`, `attempts.score`, `attempts.reopen_until` and `sessions.release_level` (§24). 
  17. Safe Exam Browser of LokaUjian (stage U4, §23), asked as in check 8: `GET /seb` answers `200`, names the state of enforcement that the running container has and holds no link to a `.seb` file; `GET /seb/periksa` answers `200` and reports no SEB header; `GET /seb/unduh/UJI.seb` answers `404` (no public download); `GET /mata-kuliah/1/ujian/1/seb`, `/sesi/1/peristiwa`, `/ujian-saya/1/seb` and `/ujian/1/masuk` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address; the schema has `seb_configs` and `seb_exam_keys`; `SEB_ENCRYPTION_KEY` in the running container is 64 hexadecimal characters (never printed); `SEB_ENFORCEMENT` in the container equals `apps/lokaujian/.env`, and `disabled` passes with a warning line that says students are not required to use SEB.
  19. MySQL allows at least 500 connections (§9; since LokaUjian stage U6).
  20. the roster in the core (stage A1, §18), asked as MySQL root: the six roster tables are the only tables of `roster`; in `lokakode` the six old names are `SQL SECURITY INVOKER` views and there is no other view; the five contract views in `roster` have definer `auth_app`; six foreign keys of `lokakode` point into `roster`; the table privileges in `roster` are exactly `lokakode_app`'s `SELECT` on the six tables (stage A2) and `roster_reader`'s `SELECT` on the five views; `roster_reader` has no privilege in any other schema; only `auth_app` has schema-wide rights on `roster`; `ROSTER_READER_DSN` in the running `lokaujian` and `lokaujian-jadwal` containers names the schema `roster`.
  21. the roster screens of Akun Lokandita (stage A2, §18), asked at the public address of LokaAuth: `GET /admin/roster`, `/admin/tahun-ajaran`, `/admin/tahun-ajaran/baru`, `/admin/mata-kuliah`, `/admin/mata-kuliah/1` and `/admin/kelas/1` without a cookie each redirect to `/login` with `next` equal to that address; `ROSTER_SCHEMA` in the running `auth` container is `roster`. From inside the `lokakode` container, with its own `DB_DSN`: the six roster tables can be read and eight write statements (each with `WHERE 1 = 0`, by the old names and directly) are refused with 1142 or 1356. `spark list` shows `data:pengajar` and `data:pendaftaran` in `auth` and not in `lokakode`. Every roster row of `lokakode.audit_log` has its copy in `identity.audit_log` (`infra/mysql-salin-audit-roster.sh hitung`).
  22. LokaKelas behind its maintenance page (stage K1, §9): `lokakelas.DOMAIN/beranda` answers `503` unless the owner has opened the host, in which case the check says so; the container runs on `data`, `edge` and `internal`. Checks 0, 1 and 2 cover LokaKelas through `infra/lib.sh` (commit, HTTPS, `/internal` → `404`).
  23. from inside `lokakelas`: `POST auth-internal:8080/internal/session/touch` with its token and a bogus `sid` answers 422 or 404-with-JSON, with a wrong token 401; `POST /internal/password-reset` answers `403 {"error":"app_not_allowed"}` (§5).
  24. through `IDENTITY_READER_DSN` of `lokakelas`: `session_identity` can be read, `users` cannot. Through its `ROSTER_READER_DSN`: the user is `roster_reader`, the schema is `roster`, each of the five views can be counted, and `SELECT` on `enrollments` and an `INSERT`, `UPDATE` and `DELETE` on the views (each with `WHERE 1 = 0`) are refused with 1142 or 1143. The schema `lokakelas` holds no table or view named like the roster: the roster is not copied. Only counts are printed.
  25. the way into LokaKelas (§4), asked as in check 8 from inside `portal`: `GET /` without a cookie answers `200` with `noindex, nofollow` and a link to `/beranda`; `GET /beranda` redirects to `AUTH_LOGIN_URL` with `next` equal to that address; `/robots.txt` disallows everything.
  26. **the file volume** (§9 "File volume"): `/srv/berkas` of the running `lokakelas` container is the volume `lokandita_lokakelas_berkas`; **no other existing container, running or stopped, has that volume or its host directory among its mounts**; no container with the label `lokandita.judge=true` has any mount of it; user `deploy` cannot read the volume's directory on the host; `php spark berkas:uji` reports the test file intact; `GET /berkas/anything`, `/media/anything` and four addresses that name the test file answer `403` or `404` and never the file's content.
  27. the schema `lokakelas` exists; `lokakelas_app` has schema rights on `lokakelas` and `lokakelas_test` only, no table, column or global right; asked from inside `lokakelas` with its `DB_DSN`, one table each of `roster` (a table and a view), `identity`, `lokakode`, `lokaujian` and `portal` is refused with 1142.
  28. upload limits (§10): `upload_max_filesize` and `post_max_size` are `64M` / `128M` in the running `lokakelas` container and still `24M` / `25M` in `auth`, `lokakode`, `portal` and `lokaujian`, none of which has a `/srv/berkas` directory.
  29. free disk space, printed in GB: a warning line below 30 GB, a failure below 15 GB (`SPEC-LOKAKELAS.md` §14).
  30. LokaKelas stage K2 (§25): the schema `lokakelas` has the tables `jadwal_pertemuan`, `log_audit`, `matkul_tahun` and `pertemuan`; asked as in check 8 from inside `portal`, `GET /kelas/1`, `/mata-kuliah/1/1`, `/mata-kuliah/1/1/salin` and `/audit` without a cookie each redirect to `AUTH_LOGIN_URL` with `next` equal to that address.
  31. `lokakelas` access (§3), counts only: accounts, rows switched on, rows switched off, accounts without a row. It passes with a warning line when an account has no row.
  32. the gate pass of LokaKelas (§9 "Edge"). Without the pass file: a request with a pass cookie of 64 zeros gets `503`. With it: the file has mode 600 and 64 hexadecimal characters; `GET /beranda` at the public address with the right cookie is forwarded (`302` to the login page), with a wrong cookie `503`, and a link with a wrong secret `503`. The secret is read by `curl` from standard input and is never printed. With the host open, a pass file that still exists is a failure.
  33. LokaKelas stage K3 (§26): the schema `lokakelas` has the tables `akses_materi`, `dokumen`, `materi` and `materi_versi`, and `dokumen` has the columns `kunci`, `byte`, `sha256`; asked as in check 8 from inside `portal`, `GET /kelas/1/materi/1`, `/kelas/1/materi/1/berkas`, `/kelas/1/materi/1/buka`, `/kelas/1/materi/1/versi/1/berkas`, `/mata-kuliah/1/1/materi/baru`, `/mata-kuliah/1/1/materi/1/berkas` and `/data-saya` without a cookie each redirect to `AUTH_LOGIN_URL` with an empty body; `/dokumen/1`, `/materi/1/berkas` and `/berkas/1` are `404` (no route takes a dokumen); every row of `dokumen` has its file in the volume with the recorded size — counts only, and with no row the check says that it proved nothing yet.
  34. the upload limit at the edge (§9, §10): a `POST` to `lokakelas.DOMAIN` with `Content-Length: 134217729` and no body answers `413` with the page in three languages; a small `POST` is not `413`; `/_pemeliharaan/gaya.css` answers `200`; a non-multipart `POST` with `Content-Length: 2097153` answers `413`, a non-multipart chunked `POST` of 3 MB (really sent, with the gate pass cookie when a pass exists, because in maintenance Caddy answers without reading the body) answers `413`, and a multipart `POST` of 3 MB is not `413`.
- `smoke.sh` additionally checks (as check 0) that every app container reports the current `HEAD` at `/healthz`.
- In check 1 a host in maintenance must answer `503`, an open host `2xx`/`3xx`, and `www` a `301` to the apex; the certificate must validate.
- Checks 3–5 become active in stage 5, check 6 in stage 7 and check 7 in stage 8, by a switch at the top of `smoke.sh`. Until then each prints `BELUM AKTIF`, is counted separately, and is not reported as passed.
- `infra/tes-infra.sh` tests §9, §10 and the deploy verification against the running containers.
- `infra/backup.sh` dumps the schemas `identity`, `roster`, `lokakode`, `portal`, `lokaujian` and (since LokaKelas K1) `lokakelas` — `roster` before `lokakode`, whose views and foreign keys point into it — and every `.env`, `apps/lokakelas/.env` included; `infra/uji-restore.sh` compares the tables and views of the six schemas with the live database (`docs/RESTORE.md`). Since stage A1 it also prints the rows of the six roster tables in the restored database next to the live one, and fails unless the old-name views of `lokakode` are readable there with the same counts, the six foreign keys from `lokakode` into `roster` came back, and `enrollments` and `enrollment_moves` hold no more rows than live. `roster` and `lokakode` are restored together, never one without the other. The two picture volumes are written next to the dump: `media.tar.gz` (§16) and `media-lokaujian.tar.gz` (§20). Since LokaUjian stage U6 `uji-restore.sh` also prints the number of rows of LokaUjian's tables in the restored database next to the live one, fails when a table whose rows are never deleted (`attempts`, `answers`, `integrity_events`, `images`, `audit_log`) holds more rows in the backup than live, and — when no attempt is in progress and the numbers of attempts and answers are equal — fails unless `CHECKSUM TABLE` of `answers` and `attempts` is the same in both: every answer comes back exactly.
- **Backup coverage of LokaKelas's files (since stage K1; `infra/lib-berkas.sh`).** The files are not written as an archive into every backup — about 14 GB a semester, fourteen times over, does not fit the disk (`SPEC-LOKAKELAS.md` §14). A file is written once under a random name and never changes, so:
  - `BACKUP_DIR/berkas-lokakelas/<2 hex>/<32 hex>` is the **store**: each file once, for ever, mode 400, the directory 700. `BACKUP_DIR/berkas-lokakelas/INDEKS` holds one line `<sha256> TAB <bytes> TAB <name>` per stored file and is only appended to.
  - Each backup folder holds `berkas-lokakelas.daftar`: the `INDEKS` line of every file that was in the volume when that backup was made, listed in `SHA256SUMS`. **A backup is its folder plus the store**; the list and the store together give back exactly the files of that moment. The dump is taken first and files are never deleted, so every file a `dokumen` row of the dump names is in the list.
  - A run copies only files that are not in `INDEKS` yet, read through `docker exec lokakelas tar` (the volume is mounted nowhere else and its host directory is not touched). The SHA-256 is computed on both sides and must agree before a file is recorded.
  - A backup **fails** when the volume holds anything that is not a regular file named by a key in its own two-character directory (files in `.sementara/` are being written and are skipped), or when a file already recorded has another size.
  - The 14-day retention removes old backup folders — dumps and lists — and never a file of the store.
  - **No copy leaves the server automatically** (the owner's decision of 2026-11-29, replacing the earlier "a copy off the server"): the owner downloads backups by hand from time to time. Every run of `infra/backup.sh` says so, and names the two things to download: the backup folder and the store. Until that is done, data and backups share one disk.
  - Measured on 2026-11-29: copying out of a container runs at about 10 MB/s (512 MB in 54 s), so a first 14 GB takes about 25 minutes and a 2 GB deadline night about 3.5 minutes; hashing runs at about 1 GB/s. Disk cost is once the size of the files.
- `infra/uji-restore.sh` for LokaKelas: it restores the `lokakelas` schema with the others; refuses a list line whose name is not a key; checks **every file of the list against the store by size and SHA-256**; requires the test file (§9) in the list, copies it out of the store and compares it with the fixed content and with the live volume; requires every file of the list to exist in the live volume with the same content; and, once the tables exist, checks every row of the restored `dokumen` table (columns `kunci`, `byte`, `sha256`, §26) against its line in the list — **since K3: every uploaded materi is in the backup with the size and SHA-256 the application recorded when it accepted the file** (`periksa_baris_dokumen` in `infra/lib-berkas.sh`) — then really restores the files of the five newest `dokumen` rows out of the store into a temporary directory and compares each with its row (`pulihkan_dokumen`), requires every materi of kind `BERKAS` in the restored database to have a version with its dokumen, and fails when a table whose rows are never deleted (`kiriman`, `presensi`, `dokumen`, `materi`, `materi_versi`, `akses_materi`, `pengumuman`, `pengumuman_lampiran`, `pengumuman_baca`, `set_kelompok`, `kelompok`, `anggota_kelompok`, `tugas_anggota`, `nilai_kelompok`, `log_audit`) holds more rows in the backup than live. With no `dokumen` row it says that the row check proved nothing yet. A backup made before K1 has no list and is refused; a backup made before K3 has no `dokumen` table and is refused too.
- `infra/tes-cadangan-berkas.sh` tests the mechanism with real files on a temporary Docker volume and a temporary store, never the production ones: first, unchanged and incremental runs; an old backup still giving back exactly its own files; a restored copy equal byte for byte; and the cases that must fail — one changed byte, a changed size, a missing file, a list without the test file, a foreign name, a symbolic link, a file changed after it was backed up. Since K3 also the `dokumen` rows: rows whose files are all in the backup pass and their files come back out of the store byte for byte; a row whose file is not in that backup (uploaded after it), a row without any file, a row with another SHA-256 or another size, and a row whose name is not a key must each fail.
- `infra/sidik-tetap.sh` (since LokaKelas stage K2) prints a fingerprint of what a LokaKelas stage must not change, to be taken before and after a deploy and compared with `diff`: the files inside the running images of `lokakode`, `lokaujian` and `portal` (without `writable/`), the MySQL grants of every app user except `lokakelas_app`, the shape of the schemas `lokakode`, `lokaujian`, `portal` and `roster` (columns, indexes, keys, views), the content of the six roster tables, and the rows of `app_access` of every app other than `lokakelas`. It only reads and prints hashes, grants and counts. It does not cover the content of LokaKode's and LokaUjian's tables, which changes whenever students work.
- A stage is not finished until `smoke.sh` passes after deploy.

## 12. Tests

- `infra/tes.sh <auth|lokakode|portal|lokaujian|lokakelas>` is the only way to run PHPUnit. It builds `lokandita/<app>:tes`, recreates the `*_test` schemas from nothing, runs the LokaAuth migrations on `identity_test`, and refuses any schema whose name does not end in `_test`.
- A second LokaAuth named `auth-tes` runs for the duration of the tests on `identity_test` and Redis DB `15`. Its alias on the `internal` network is `auth-internal-tes`; client apps under test use `AUTH_INTERNAL_URL=http://auth-internal-tes:8080`. When a client app is tested it is also served as `<app>-tes`.
- Tests talk to these containers over real HTTP (`Lokandita\Auth\Testing\Http`) and to MySQL directly. Nothing is mocked.
- Redis DB `15` is reserved for tests and is flushed at the start of every run.
- For `lokakode`, `infra/tes.sh` serves the same image twice: `lokakode-tes` with `SEB_ENFORCEMENT=disabled` (`APP_TES_URL`; the test client is not SEB) and `lokakode-seb-tes` with `enabled` (`APP_SEB_TES_URL`), where `tests/Seb/SebTest.php` sends headers it computes itself by the formula of §8. The value in the production `.env` plays no part. No test can show that a real SEB client sends the same headers; that is the owner's gate.
- For `lokakode`, `infra/tes.sh` also starts a headless Chromium (`peramban-tes`, image pinned by digest) and a second Caddy (`caddy-tes`) that serves `https://lokakode.lokandita.com` with Caddy's internal certificate and forwards to `lokakode-tes`, as the production edge does. The browser sits only on the Docker network `tes-peramban`; `lokakode.lokandita.com` is mapped to `caddy-tes` and every other host name is made unresolvable, so a browser test cannot reach a production site. PHPUnit drives it over the Chrome DevTools Protocol (`Lokandita\Auth\Testing\Peramban` in the shared package, address in `PERAMBAN_TES_URL`); the tests in `tests/Peramban/` fail, not skip, when it is missing.
- For `portal`, `infra/tes.sh` also serves `lokakode-tes` on `lokakode_test` (the stage 11 gate needs three real apps; `LOKAKODE_TES_URL`) and starts the same browser with three host names mapped — `lokandita.com` → `portal-tes`, `lokakode.lokandita.com` → `lokakode-tes`, `auth.lokandita.com` → `auth-tes` — and every other name unresolvable. `apps/portal/tests/Peramban/ArabPublikTest.php` measures there that every public page of the three apps in Arabic is the mirror of its Indonesian version. `PembukaTest.php` measures the two landing pages in Indonesian and Arabic, light and dark, at 1280 and 390 pixels: the hero image loads as AVIF or WebP from the same origin, text never lies over it, no layout shift, WCAG AA contrast, and one size and stroke width for every icon.
- The header of the shared layout is one row at every width (owner's rule of 2026-11-27). `Lokandita\Auth\Testing\Kepala` measures it in the browser — every visible item crosses one horizontal line, no two items touch, no text wraps, nothing leaves the screen — at 360, 390, 412, 768, 1024 and 1440 pixels. `apps/portal/tests/Peramban/KepalaTest.php` applies it to the Portal's landing and `/tentang` and to LokaKode's landing in Indonesian, English and Arabic, light and dark, and to the Portal after login; it also drives the menu button that holds the links and languages below 768 pixels (open, Escape, second click, click outside, widening, a link; focus; `aria-expanded`; the panel on the end side, left in Arabic). `apps/lokaujian/tests/Peramban/KepalaDepanTest.php` does the same for LokaUjian's landing. Fonts of a real phone are not the test browser's; the owner's gate in DevTools and on a phone stays.
- With `TANGKAPAN=<host directory>` set, `infra/tes.sh` mounts that directory into the test container (`TANGKAPAN_DIR`) and the browser tests that take screenshots write them there; without it nothing is written.
- For `lokaujian`, `infra/tes.sh` also builds LokaKode's image and recreates `lokakode_test` and `roster_test` in the layout of §18 (LokaKode's migrations, then `infra/mysql-pindah-roster.sh pindah lokakode_test`); LokaKode itself is not served. The same is done whenever `lokakode_test` is recreated — for `lokakode`, `portal` and `judge` too. `ROSTER_READER_DSN` of the app under test points at `roster_test`. Roster rows are written by the test code of every client app, and of the judge (`TES_ROSTER_DSN`), through `TES_ROSTER_TULIS_DSN` — since stage A2 user `auth_app` on `roster_test`, the only user that may write the roster — which the app under test does not use. LokaKode's suite gets `TES_ROSTER_READER_DSN` (`roster_reader` on `roster_test`) for `ViewRosterTest`. `apps/lokaujian/tests/RosterTest.php` proves that `roster_reader` reads the five views and nothing else, cannot write, and that `lokaujian_app` cannot touch the roster schema. Since stage U1 the shared client test (`packages/lokandita-auth/tests`) runs in LokaUjian's suite as it does in LokaKode's and the Portal's; its users get access to the app under test in addition to `portal` and `lokakode`.
- Since stage A2, for `auth`, `infra/tes.sh` recreates `lokakode_test` and `roster_test` in the same way, because LokaAuth's roster screens are tested on the production layout; `ROSTER_SCHEMA` of `auth-tes` is rewritten to `roster_test` and anything else is refused. The test that a class with LokaKode data cannot be deleted writes one real LokaKode row as `lokakode_app` (`TES_LOKAKODE_DSN`). Roster rows of tests are prepared with `Lokandita\Auth\Testing\RosterFixtures` in the shared package.
- Since stage U3, for `lokaujian`, `infra/tes.sh` also serves the same image a second time as `lokaujian-seb-tes` with `SEB_ENFORCEMENT=enabled` (`APP_SEB_TES_URL`; `lokaujian-tes` has `disabled`), starts the headless Chromium of the paragraph above with `lokaujian.lokandita.com` mapped to `lokaujian-tes` and every other name unresolvable, and runs `php spark ujian:jadwal --sekali` once against the test schema before PHPUnit. `apps/lokaujian/tests/Peramban/HalamanUjianTest.php` covers autosave, the countdown, resume after the browser is closed, working without a connection (network switched off through the DevTools Protocol), every paste path, copy and cut, takeover by a second page, the stop at the deadline, review and submit, and the waiting page; these tests fail, not skip, when the browser is missing. Tests that depend on time move the stored timestamps of the test schema (when an attempt started, when a session ends); the application under test keeps reading MySQL's clock. `tests/Jadwal/JadwalTest.php` runs the scheduler as a real process against Redis DB `15`. Since stage U4 `tests/Seb/SebUjianTest.php` runs against `lokaujian-seb-tes` and sends SEB headers it computes itself by the formula of §8, for the address of every request; no test can show that a real SEB client sends the same headers — that is the owner's gate. Since stage U6 `tests/Kendali/AntreanJudgeTest.php` fills the two judge queues in Redis DB `15` and reads the warning from the session page and the live view. Since stage U5 `tests/Kendali/KendaliTest.php` (live view, extra time and reopening, proven through the real save endpoint), `tests/Hasil/NilaiRilisTest.php` (scoring, correction with full rescore, release per class, the review inside SEB with computed headers), `tests/Hasil/CsvTest.php` (both files and the event file read back byte by byte and through a CSV parser: BOM, CRLF, both separators, Arabic text, line breaks inside an answer, formula cells, every answer present) and `tests/Hasil/AuditDataSayaTest.php` join, and `tests/Peramban/TampilanLangsungTest.php` drives the live view in the headless browser. No test can show that Excel displays the files correctly — that is the owner's gate.
- **Load test of LokaUjian (stage U6, `SPEC-LOKAUJIAN.md` §14):** `infra/uji-beban.sh <students> [minutes] [--restart]` is the only way to run it; `infra/tes.sh lokaujian` does not (PHPUnit suite `Beban`, outside the default suite `App`). It shares `infra/lib-tes.sh` with `infra/tes.sh`: the same test image, the same refusal of any schema not ending in `_test` and any Redis DB other than `15`, invented accounts only.
  - **What is loaded:** `auth-tes` and `lokaujian-seb-tes` (enforcement on), behind a test Caddy (`caddy-beban`, plain HTTP), with a real scheduler on the test schema (`jadwal-beban`). `apps/lokaujian/tests/Beban/BebanTest.php` builds one exam of 40 questions (10 true/false, 20 multiple choice, 6 short, 4 long, one picture, both shuffles on) for one class of N students.
  - **What a simulated student does** (`Tests\Support\Beban\Murid`, a port of `/js/ujian.js` and `/js/seb.js`): logs in through LokaAuth's real form within the first minute, opens the exam's start address, waits on the waiting page, starts when the lecturer presses *Mulai*, then asks the state every 10 seconds, sends the SEB heartbeat every 25 seconds, saves a choice at once and text 2 seconds after typing stops and at least every 10 seconds, one save per question at a time with a rising counter, and repeats a save that got no answer, a `5xx` or a `429`. One in ten submits by themselves, one in twenty is silent for 75 seconds, one in twenty reopens the page. The SEB headers are computed by the formula of §8. A simulated lecturer asks the live view every 5 seconds, gives three students extra time and downloads a CSV while the session runs.
  - **The gate — no lost answer:** every save the server answered `200 ok` is compared with `answers` (`answers.counter` not below the confirmed counter, and the stored value exactly the value sent with that counter), a reopened page must show counters not below the confirmed ones, the long CSV must hold N × 40 rows with the stored text answers, and the scheduler must mark and score every attempt within 60 seconds of the end. Response times, status codes and machine figures (MySQL connections, Apache workers, CPU, memory) are reported, not asserted.
  - **Production is on the same machine.** The script refuses to start when the last 15 minutes hold a LokaKode submission, an unfinished judge job or a production LokaUjian attempt in progress; it checks again every 30 seconds and stops the run at the first LokaKode submission or judge job; the load generator is limited to one CPU core. It must not run together with `infra/tes.sh`.
  - Not proven by it: a real browser, a real SEB client, TLS, and the campus network.
- **LokaKelas (since stage K1):** `infra/tes.sh lokakelas` builds `lokakelas_test` (empty: no migration yet) and, as for LokaUjian, `lokakode_test` and `roster_test` in the production layout, and serves `auth-tes` and `lokakelas-tes`; LokaKode itself is not served. The shared client test runs in its suite. `apps/lokakelas/tests/RosterTest.php` proves that `roster_reader` reads the five views and nothing else, cannot write, and that `lokakelas_app` cannot touch the roster schema; `tests/KerangkaTest.php` holds the public routes, the three languages and that no address answers a file of the volume; `tests/Berkas/PenyimpananTest.php` writes real files to the test container's own `/srv/berkas` (it fails if that directory is a mount) and proves key, layout, mode, write-once and the test file; `tests/Policy/MatriksAksesTest.php` holds every route, every role, and an account without `lokakelas` access. Since stage K2 `infra/tes.sh lokakelas` runs LokaKelas's migrations on `lokakelas_test` and starts the headless Chromium with `lokakelas.lokandita.com` mapped to `lokakelas-tes` and every other name unresolvable. `tests/Policy/MatriksAksesTest.php` tries every route as superadmin, as the pengampu, as a mahasiswa of the class, with an account without `lokakelas` access and without a session, and proves that a refusal changes no row. **The cross-class cases are in `tests/Policy/LingkupKelasTest.php`**: a pengajar with another class's id and another course's id on every route that carries one, a pengampu on another course, a dosen without any class, a student on a class they are not enrolled in (another class of the same course, another course, an archived class, a class of an archived year), a student who withdrew, a move that takes effect on the next request, and the same `404` body for "not yours" and "does not exist". `tests/Struktur/PertemuanJadwalTest.php` holds the 16 pertemuan, the schedule per class (stored in UTC, shown in WIB), the read-only years and classes, the audit rows, and that the roster is neither written nor copied. `tests/Struktur/SalinTest.php` proves the copy with several academic years in `roster_test` — **the only proof of the copy until the production roster has a second year**. `tests/Peramban/HalamanTest.php` measures every page in Indonesian, Arabic and English, light and dark, at 1280, 768, 390 and 360 pixels (direction, nothing leaves the screen, the header in one row, no script error, no CSP violation) and that the student's pages need no sideways scrolling at 360 pixels; it fails, not skips, when the browser is missing. `tests/Bahasa/KunciBahasaTest.php` holds that the three languages have the same keys. No test can show that the Arabic text reads well — that is the owner's gate. **Since stage K3** (§26), with real files sent over real HTTP to `lokakelas-tes` and stored in that container's own `/srv/berkas`: `tests/Materi/BerkasTest.php` — every accepted type stored and answered with its type, `nosniff`, `private, no-store` and `attachment` for everything except PDF and pictures, the bytes equal to the recorded SHA-256; the type decided from content (a PDF named `.html` or `.exe`; an executable, HTML, SVG, GIF, an old Office file, a macro file, a truncated picture and an empty file refused without a row); a JPEG with EXIF text and an appended tail coming back without either; 49 MB accepted, 51 MB and 65 MB refused in Indonesian, English and Arabic, a 130 MB request answered by the filter before CSRF; no address answering a file outside its materi; the upload rate limit. `tests/Materi/MateriTest.php` — a draft, a scheduled and an archived materi never reaching a student by list, page, file or link, and a scheduled one appearing when only the stored time is moved (no request in between, no audit row); every status change audited; versions; links (19 refused forms, among them `javascript:`, `data:`, `http:` and credentials); Markdown with script; the access trail; who may change what at course and class level; own-data export. `tests/Policy/LingkupKelasTest.php` holds the cross-class case for **every** materi, file and version route: a pengajar, a mahasiswa and an outside dosen with ids of another class and another course, through their own class's address and through the owner's, get the same `404` as for an id that does not exist (a mahasiswa on a staff-only route `403`), with no `Location`, no `Content-Disposition`, no leaked title or content, and no row changed — the access trail and the audit log included. `tests/Policy/MatriksAksesTest.php` holds every new route. `tests/Struktur/SalinTest.php` proves the copy of course-level materi. `tests/Peramban/HalamanTest.php` measures the materi pages like the others, and in the browser: a script inside a materi text does not run and violates no CSP, links open in a new tab with `noopener noreferrer`, no anchor on a student's class page leaves the host, and `/js/unggah.js` refuses a 51 MB file before sending. **Not provable by a test:** that a PDF opens in the PDF viewer of a real browser, and what a browser shows when the edge answers `413` in the middle of an upload — the owner's gate. **Since K4:** `tests/Tugas/TugasTest.php` (opening per class, the acceptance rule before and after the deadline with both late policies, extensions, versions and two simultaneous hand-ins, the 21 MB refusal with nothing written, the type list of the tugas, marks hidden until release, what is locked after the first kiriman) puts deadlines in the past by writing `tugas_kelas` directly — the app itself only ever asks MySQL's clock; `tests/Tugas/EksporTugasTest.php` reads the bytes of the CSV and opens the ZIP with a real ZIP reader; `tests/Policy/LingkupKelasTest.php` tries every tugas route with ids of another class and, for a shared course-level tugas, the student of another class through the own class; `tests/Struktur/SalinTest.php` covers the copy of tugas; `tests/Peramban/HalamanTest.php` measures the tugas pages and, on a 360 px screen, the student's. **Not provable by a test:** that Excel opens the CSV with the right columns, and that an archive program on Windows shows the ZIP's names correctly — the owner's gate.
- `infra/tes.sh judge` is the only way to run the worker's tests (pytest, on the host, in `judge/.venv`). It recreates `lokakode_test` through the LokaKode migrations, gives `judge_worker` its grant there, and runs the tests against real MySQL, Redis DB `15` and real Docker. The tests refuse any schema not ending in `_test` and any Redis DB other than `15`, fail when Docker is unavailable, and fail when a test is skipped. Since LokaKelas K1 the isolation tests include the file volume (§9): a real hostile program inside a judge container looks for LokaKelas's files by the mount path, by the volume's host path, in the mount table and by walking the file system, and finds nothing, while the test reads from Docker that the running container's only mounts are the job directory (read-only) and the `/box` tmpfs; the worker's argument list holds exactly one `--volume`; and the worker's user cannot read the volume's directory on the host.

## 13. Production data (`SPEC.md` §17)

Everything in this section is a `spark` command that previews by default and writes only with `--jalankan`, acts as `--oleh <nomor induk of an active superadmin>`, can be repeated without changing anything the second time, and writes the same audit rows as the web action it replaces, marked `lewat`.

### Curriculum seed

`docker exec lokakode php spark benih:kurikulum --oleh <nomor induk> [--jalankan]` applies `apps/lokakode/app/Data/benih.json` (`App\Libraries\BenihKurikulum`): for each of the three courses its 16 meetings (title, language, used-for-practice switch, concepts added) and base concepts. The file holds no personal data.

- **Courses and classes are roster rows and are not created by this command since stage A2.** A course or class of the seed that does not exist is reported as `KURANG` (counted with `BEDA`), to be created in Akun Lokandita; the meetings of a missing course are skipped.

- A meeting that does not exist is created. What exists and differs is reported as `BEDA` and left alone: pengampu or name of a course, language or practice switch of a meeting, a non-empty concept list, an archived class of the same name.
- Two things are changed on existing rows: a meeting's title is set to the seed's, and an **empty** concept list (of a meeting, or the base concepts of a course) is filled from the seed.
- It fails, writing nothing, when the pengampu is not an active dosen, when there is no active academic year, or when the seed names a concept that is not in the catalogue or not valid for the course's language.
- Nothing is published and no class window is created. Audit rows carry `lewat: benih`.

### Access to one app for every account (`akses:beri`, LokaAuth, since LokaKelas stage K2)

`docker exec auth php spark akses:beri <app> --oleh <nomor induk>` previews; with `--jalankan` it writes, in **one transaction**:

```sql
INSERT INTO app_access (user_id, app, enabled, granted_by, granted_at)
SELECT u.id, ?, 1, ?, ?
FROM users u
WHERE NOT EXISTS (SELECT 1 FROM app_access a WHERE a.user_id = u.id AND a.app = ?)
```

(the app, the id of the superadmin named by `--oleh`, the time in UTC, the app) and one `access.granted` audit row per account that got a row, with `detail = {"app": …, "lewat": "cli"}`. It touches no existing row — an access switched off on purpose (`enabled = 0`) stays off — no row of another app and nothing in `users`. Before and after it prints, as counts only: accounts, rows of `app_access` in total and per app, a checksum over the rows of every other app (which must not change), and the rows of `audit_log`. It fails and writes nothing when the number of rows written differs from the number of accounts counted. A second run writes 0 rows. On production it is run after a fresh `infra/backup.sh` and with the owner's word for that run.

### Student accounts

`docker exec -i [-e SANDI_AWAL] auth php spark akun:impor --oleh <nomor induk> [--jalankan] [--format csv|xlsx] [--apps a,b] [--nama <file name>] < file`

- The file comes in on standard input, so `/srv/lokandita-data/` is never mounted into a container. Columns as on `/admin/impor` (`SPEC.md` §4.1): `nomor_induk`, `nama`, `global_role` required; `email`, `apps` optional; comma or semicolon; at most 2000 rows. Classification and creation are `Importer::analyse` and `Importer::run`, the same code as the web page.
- Only `mahasiswa` rows are created. `dosen` rows are skipped and counted; a `superadmin` row is a bad row. A row with an empty `apps` gets `--apps` (default: `portal`, `lokakode`, `lokaujian`, `lokasiber` — not `lokakelas`, §3).
- The shared initial password is read from the environment variable `SANDI_AWAL` (passed by name with `docker exec -e SANDI_AWAL`, never as an argument), must pass the password policy, and is never printed or audited. Every account is created with `must_change_password = 1`.
- Any bad row refuses the whole write, so that the number of accounts can equal the file. An account that already exists is left untouched, password included.
- Output holds counts, line numbers and reason codes only — no name and no nomor induk. Audit: `user.created` per account (`via: import`) and one `user.imported` with the counts and `lewat: cli`.

### Deadline for the initial password

`docker exec auth php spark akun:batas-sandi-awal --oleh <nomor induk> --sampai <YYYY-MM-DD> [--jalankan]`

- Sets `users.initial_password_expires_at` (UTC, nullable; not part of the views for client apps) to the end of that date in Asia/Jakarta, for every active mahasiswa who must still change the password and has had no other password since the account was created (exactly one row in `password_history`). It can be repeated with another date. A date already past is refused.
- At login (`LoginGuard`), a correct password of an account with `must_change_password = 1` whose deadline has passed is refused with reason `initial_password_expired`: the same screen text as a wrong password, audit `login.failed` with that reason, no increase of `failed_attempts`. A session that already exists is not ended.
- Any new password — the user's own change, a reset from LokaAuth or from a client app (`POST /internal/password-reset`) — sets the column back to `NULL`. A reset is the only way back in after the deadline.
- Output holds counts and the deadline only. Audit: one `password.initial_deadline` with `until`, `accounts`, `changed` and `lewat: cli`.

### Source files in `/srv/lokandita-data/`

CSV with a header line, comma or semicolon, UTF-8 (a BOM and CRLF line ends are accepted). They are piped into a command on standard input and never mounted into a container, copied into the repository or printed.

| File | Columns | Read by |
|---|---|---|
| `import-mahasiswa.csv` | `nomor_induk, nama, global_role, mata_kuliah, kelas` — one row per student, which is both the account and the enrollment | `akun:impor` (LokaAuth), `data:pendaftaran`, `data:cocokkan mahasiswa` (LokaKode) |
| `import-dosen.csv` | `nomor_induk, nama, global_role` | `data:cocokkan dosen`; the accounts themselves are created on the LokaAuth page |
| `penugasan-pengajar.csv` | `mata_kuliah, kelas, nip_pengajar` | `data:pengajar`, `data:cocokkan pengajar` |

`mata_kuliah` is the course code, `kelas` the class name; together they name a class of the **active** academic year that is not archived.

### Teaching assignments and enrollments (LokaAuth, `App\Libraries\RosterBerkas`)

Until stage A1 these two commands were LokaKode's. Since stage A2 they run in the `auth` container, because only LokaAuth writes the roster; their audit rows go to `identity.audit_log` with `app = 'roster'` (§18).


- `docker exec -i auth php spark data:pengajar --oleh <nomor induk> [--jalankan] < penugasan-pengajar.csv` assigns each `nip_pengajar` (an active dosen) to its class; an assignment that exists is left alone. Audit: `pengajar.ditugaskan` with `lewat: cli`.
- `docker exec -i auth php spark data:pendaftaran --oleh <nomor induk> [--jalankan] < import-mahasiswa.csv` enrolls through `RosterDaftar::golongkan` and `RosterDaftar::jalankan`, the code behind the class page: a new student is enrolled, one who withdrew from that course is re-activated in the class of the file (the same enrollment row, with a row in `enrollment_moves`), one already `AKTIF` in that class is left alone. Audit: `pendaftaran.dibuat` / `pendaftaran.diaktifkan` with `lewat: cli`.
- For both, **one bad row refuses the whole write**: an unknown class, an unknown account, an account of the wrong role, a student `AKTIF` in another class of the same course or `LULUS` there, the same person twice. Bad rows are named by line number and reason code.
- A student whose account is not `active`, or lacks access to one of the roster reader apps (`lokakode`, `lokaujian`), is enrolled and counted under `PERHATIAN`, as on the web page.

### Count check — the gate of stage 12

`docker exec -i lokakode php spark data:cocokkan <mahasiswa|dosen|pengajar> < file` (LokaKode, `App\Libraries\DataAwal`) only reads, and exits 0 only when everything is `COCOK`:

- `mahasiswa`: every row is an active mahasiswa account with `lokakode` access; the number of distinct nomor induk equals the number of active mahasiswa in LokaAuth; for each class the file's students are exactly its `AKTIF` enrollments (same number, same people); the number of rows equals all `AKTIF` enrollments of the active year.
- `dosen`: every row is an active dosen account; the number of rows equals the number of active dosen in LokaAuth.
- `pengajar`: for each class the pengajar in the file are exactly its `class_teachers`; the number of rows equals all assignments in non-archived classes of the active year; the classes named equal the non-archived classes of the active year.

So a leftover test class, account or enrollment makes the check fail until it is archived, disabled or withdrawn.

Output of all these commands holds counts, class names, line numbers and reason codes only — no name and no nomor induk.

The same holds for the terminal's stderr: an audit row written from a `spark` command is not mirrored as a structured log line (`Audit::log` in LokaAuth, `Audit::catat` in LokaKode), because there stderr is the operator's terminal, not the container log. From the web the mirror line is still written to the container log, and in LokaAuth it never carries `nomor_induk`, `nama`, `name` or `email` from the audit detail (`Audit::untukLog`); a person appears in a log line by id only. The audit row in the database keeps the full detail.

## 14. Export of a user's own data (`SPEC.md` §16)

Each app exports only what it stores itself; there is no internal API for it and no app reads another app's tables for it. LokaAuth, LokaKode and — since stage U5 — LokaUjian each answer:

| Route | Does |
|---|---|
| `GET /data-saya` | session; a page that says what the file holds, with the download button |
| `POST /data-saya/unduh` | session, CSRF field `csrf`; answers the file |

The Portal's `GET /data-saya` (session) only links to those pages: LokaAuth's always, LokaKode's when the user has `lokakode` access, and — since LokaUjian stage U6 — LokaUjian's when the user has `lokaujian` access.

- The file is JSON, `Content-Disposition: attachment; filename="lokandita-<app>-data-saya.json"`, `Cache-Control: no-store`.
- Every query is bound to `user_id` of the session. No route takes an id, so nobody — a superadmin included — can export somebody else's data this way.
- At most one download per user per 60 seconds per app (Redis key `ekspor:<user id>` in the app's own Redis DB); sooner → `429` and a page that says so. When Redis cannot be reached the download is allowed and the failure is logged.
- Every download writes `data.diekspor` to that app's `audit_log` (actor and target are the user).
- Lists are newest first and hold at most 5000 rows each; a list that was cut is named in `terpotong`.

Common top level: `{ "aplikasi": "auth|lokakode|lokaujian", "dibuat": "<ISO 8601 UTC>", "pengguna": "<users.id>", "terpotong": ["<list name>"], … }`. Times are UTC.

| App | Keys |
|---|---|
| LokaAuth | `akun` (`id, nomor_induk, nama, email, global_role, status, locale, idle_logout, paste_allowed, mfa_enabled, must_change_password, created_at, last_login_at`), `akses_aplikasi[]` (`app, enabled, granted_at`), `sesi[]` (`created_at, last_seen_at, expires_at, revoked_at, ip, user_agent`), `percobaan_masuk[]` (`created_at, ip, success`, by the user's nomor induk), `riwayat[]` (`created_at, action, app, sebagai` = `pelaku` or `sasaran`; rows of `audit_log` where the user is actor or target) |
| LokaKode | `pendaftaran[]` (`mata_kuliah, kelas, tahun_ajaran, status`), `mengajar[]` (`mata_kuliah, kelas, tahun_ajaran`), `mengampu[]` (`mata_kuliah`), `nilai_pertemuan[]`, `nilai_soal[]`, `kiriman[]` (with the user's own `source`, verdict and score), `draf[]`, `peristiwa_integritas[]` (`created_at, kind`), `preferensi_tampilan`; since stage 10b (§17) `notifikasi[]` (`created_at, kind, read_at`), `klarifikasi[]` (the user's own questions: `created_at, soal, pertanyaan, jawaban, answered_at, terbit_ke_kelas`), `jawaban_klarifikasi[]` (answers the user wrote as staff: `answered_at, soal, jawaban, terbit_ke_kelas` — never the question, which is another person's) and `pengumuman[]` (announcements the user wrote: `created_at, kelas, judul, isi, withdrawn_at`) |
| LokaUjian | `pengerjaan[]` (`ujian` = title, `mata_kuliah` = course code, `kelas`, `mulai`, `kumpul`, `cara_kumpul`, `tambahan_menit`, `buka_ulang_menit`, and `nilai_objektif`, `poin_objektif` **only when the results of that class are released** and the attempt is scored), `jawaban[]` (`ujian`, `nomor` as the user saw it, `tipe`, `jawaban` = the user's own text, `benar`/`salah`, or the letter of the chosen option in the order the user saw, `disimpan`), `peristiwa_integritas[]` (`created_at`, `kind`), and for staff `sesi_dijalankan[]` (`waktu`, `tindakan` = the audit action, `ujian` = title; the user's own audit rows on sessions) and `ujian_dibuat[]` (`judul`, `created_at`) |

**LokaKelas (since stage K3)** answers the same two routes behind filter `masuk`; its rate-limit key lives in Redis DB `4` and the audit row is `data.diekspor` in `lokakelas.log_audit`. Keys: `materi_dibuka[]` (`judul, jenis, mata_kuliah` = course code, `kelas`, `pertama_dibuka, terakhir_dibuka` — the user's own access trail), and for staff `materi_dibuat[]` (`judul, jenis, mata_kuliah, kelas, status, dibuat`), `berkas_diunggah[]` (`nama, tipe, byte, mata_kuliah, kelas, diunggah` — never the content of a file) and `tindakan[]` (`waktu, aksi`; the user's own rows of the audit log, without `sebelum` and `sesudah`). **Since K4** also `kiriman[]` (every version the user handed in: `tugas` = title, `mata_kuliah`, `kelas`, `versi`, `dikirim`, `terlambat`, `teks`, `tautan`, `berkas[]` with `nama, tipe, byte` — never the content of a file), `nilai[]` (`tugas, mata_kuliah, kelas, skor, skor_maks, umpan_balik, dinilai` — **only marks released for the class in which the mark was given**; the condition is in the query), `perpanjangan[]` (`tugas, mata_kuliah, kelas, tenggat, alasan, diberikan` — extensions the user received) and for staff `tugas_dibuat[]` (`judul, mata_kuliah, kelas, status, dibuat`). **Since K4b** also `kelompok[]` (`set, kelompok, mata_kuliah, kelas, masuk, keluar` — the user's own membership history, `keluar` `null` while a member; never another member's name), and each `nilai[]` entry carries `disesuaikan` and `alasan_penyesuaian`; `kiriman[]` stays what the user sent themselves — a group's version sent by another member is in that member's export. **Since K5** also `pengumuman_dibaca[]` (`judul, mata_kuliah, kelas, dibaca` — announcements the user opened as a mahasiswa, with the time of the first opening) and for staff `pengumuman_dibuat[]` (`judul, isi, mata_kuliah, kelas, sasaran` = `mata_kuliah`, `kelas` or `pertemuan`, `pertemuan` = its number or `null`, `status, dibuat, terbit`). Never: who else read an announcement. Never: an unreleased mark or its feedback, and who gave a mark or an extension. **The Portal's `/data-saya` does not link to it yet** (the owner's decision with K3's plan): the host is in maintenance and a link would lead to a `503`; the link comes when the host opens (K7). Until then the page is reached from LokaKelas's own navigation. **Since K6** also `presensi[]` and for staff `lembar_presensi_dibuka[]` (§30).

LokaUjian's routes are behind filter `masuk` only, never behind `seb`; its rate-limit key lives in Redis DB `3`. Never in LokaUjian's export: question text, options, keys, pictures, points per question, the minutes or reasons a lecturer wrote, and any row of another person. The Portal's `/data-saya` links to it since stage U6.

For an exam meeting (§6) LokaKode names a problem `soal-<meeting problem id>` instead of its slug in every list; while the scores of the user's class are not released, `nilai_pertemuan[]` and `nilai_soal[]` leave that meeting out and its `kiriman[]` rows carry `verdict`, `passed`, `total`, `score` and `duration_ms` as `null` (the user's own `source` stays).

Never in any export: `password_hash`, `password_history`, `mfa_secret_enc`, backup codes, `token_hash` or any session value, the `detail` of an audit row, `problem_instances.tests` or anything else of hidden tests, generators and reference solutions, and any row that belongs to another person.

## 15. Portal text overrides (stage 11b)

The wording of the Portal's public pages can be changed by a superadmin without a deploy. The language files (`apps/portal/app/Language/{id,en,ar}/Portal.php`) stay the defaults and stay in Git; an override replaces the text of **one page in one language**.

```
portal.teks       (halaman VARCHAR(20), bahasa ENUM('id','en','ar'), isi MEDIUMTEXT, updated_by CHAR(36), updated_at DATETIME)   PK(halaman, bahasa)
portal.audit_log  (id BIGINT PK, actor_id CHAR(36), action VARCHAR(60), halaman, bahasa, sebelum MEDIUMTEXT NULL, sesudah MEDIUMTEXT NULL, ip, user_agent, created_at)
```

- `halaman` is one of `depan`, `aplikasi` (one description per app of `Config\Aplikasi`, six since 2026-11-22 — see §16 "App list"; also shown on `/beranda`), `tentang`, `privasi`, `ketentuan`. Until 2026-11-21 there was a sixth, `kontak`; its contents are now the last sections of `tentang`, and `/kontak` answers `301` to `/tentang`.
- `isi`, `sebelum` and `sesudah` hold JSON as text (a MySQL `JSON` column would reorder the keys, and their order is the order on the page).
- `isi` has exactly the shape of that page's array in the language file: the same keys, the same number of sections (`bagian`); only the texts and the number of paragraphs (`pembuka`, `isi`, `cara`) and bullets (`butir`) may differ. `App\Libraries\Teks::dariForm` builds it from the form and refuses anything else, so a stored row can always be rendered by the same view as the default.
- Reading (`App\Libraries\Teks::ambil`): the row when there is one **and it still has the shape of the default** (same keys, same number of sections), else the language file; a row of another shape is left in the table, not shown, and logged as `teks.bentuk_usang`. When the `portal` database cannot be reached the language file is used and `teks.db_unavailable` is logged — a public page never fails because of this table.
- Every text is escaped when shown. HTML typed into the editor appears as text. `{email}` is replaced by `CONTACT_EMAIL` on the text pages, as in the defaults.
- "Terakhir diperbarui" on `privasi` and `ketentuan` is the day (Asia/Jakarta) the override of that language was saved; without an override it is the date in the language file.
- Routes, all behind `masuk:superadmin` (any other role 403, no session → login), `POST` with the CSRF field `csrf`:

| Route | Does |
|---|---|
| `GET /admin/teks` | the five pages × three languages: default or changed, by whom and when, and whether a translation is older than the Indonesian text; and the way to the hero photo (§16) |
| `GET /admin/teks/{halaman}/{bahasa}` | the form |
| `POST /admin/teks/{halaman}/{bahasa}` | field `aksi` = `pratinjau` (shows the page as it would look, saves nothing) or `simpan` (live at once) |
| `POST /admin/teks/{halaman}/{bahasa}/bawaan` | deletes the override: back to the language file |
| `GET /admin/teks/riwayat` | the last 200 rows of the Portal's `audit_log` with the text before and after; the photo actions of §16 are in the same list |

- `simpan` and `bawaan` write `teks.diubah` / `teks.dikembalikan` to `portal.audit_log` in the same transaction, with the whole text before and after. The table is append-only: no route changes or deletes a row. An unchanged save writes nothing.

## 16. Portal hero photo (stage 11c)

The photo next to the heading of the Portal's landing page. The default is part of the image; a superadmin can upload another one, preview it and publish it, inside the editor of §15. Nothing here adds an environment variable.

### What is served

A photo is always served as **twelve generated files**: AVIF, WebP and JPEG at 480, 768, 1200 and 1600 pixels wide, made by `App\Libraries\Gambar` (GD) from decoded pixels, so they carry no metadata (EXIF, GPS, comments, colour profile) and nothing that was appended to the upload. The uploaded file itself is never stored and never served. The landing page uses them in one `<picture>` with `width` and `height` written out; the box is always 4:3 (`object-fit: cover`).

| Photo | Files | Address |
|---|---|---|
| Default (`docs/branding/foto/hero-portal.jpg`, the only file of `docs/` in the Docker build context) | made **at image build** by `infra/docker/foto-bawaan.php` with the same `Gambar` code, into `public/merek/hero/hero-<width>.<ext>` plus `hero.json` (`{ lebar, tinggi }`) and `public/merek/og-image.jpg` (1200 × 630 crop, the Portal's Open Graph image) | `/merek/hero/hero-<width>.<ext>?v=<commit>` |
| Uploaded | `/srv/media/hero/<kunci>-<width>.<ext>` in the volume; `kunci` is 32 hex characters from `random_bytes(16)`, never derived from the upload | `/media/hero/<kunci>-<width>.<ext>` |

### Volume and static serving

- Docker volume **`lokandita_portal_media`** (Compose name `portal_media`), mounted at **`/srv/media`** in the `portal` container only. It survives deploys. `auth` and `lokakode` have the directory in their image but no volume and no use for it.
- Apache in the app container serves `/media/` from `/srv/media` (`infra/docker/apache-app.conf`): PHP engine off, `SetHandler default-handler`, no `.htaccess`, no index, and **only** names matching `<32 hex>-<digits>.(avif|webp|jpg)` are answered; everything else is `403`. Responses carry `X-Content-Type-Options: nosniff` and `Cache-Control: public, max-age=31536000, immutable` (a name is never reused). The directory is outside the document root, so CodeIgniter never sees these requests and they carry no cookie and no CSP header.
- The CSP is unchanged: images are same-origin (`img-src 'self' data:`).
- `infra/backup.sh` writes the volume as `media.tar.gz` (read through `docker exec portal tar`) next to `db.sql.gz`, after the dump; `infra/uji-restore.sh` unpacks it into a temporary directory and checks it against the restored `portal.foto` and against the live volume (`docs/RESTORE.md`).
- Test containers (`portal-tes`) have no volume: their `/srv/media` is the image's own directory and disappears with the container.

### Tables (`portal` schema)

```
portal.foto         (id INT PK, kunci CHAR(32) UNIQUE, nama_asli VARCHAR(255), jenis 'jpeg'|'png'|'webp', lebar, tinggi,
                     alt_id, alt_en, alt_ar VARCHAR(300), sumber VARCHAR(200), lisensi VARCHAR(200), berhak TINYINT(1),
                     uploaded_by CHAR(36), uploaded_at DATETIME, published_at DATETIME NULL)
portal.foto_tayang  (slot VARCHAR(20) PK, foto_id INT NULL → foto.id, updated_by CHAR(36), updated_at DATETIME)
```

- `foto` is append-only: no route changes or deletes a row or a file, so every earlier photo can be published again. `nama_asli` is the browser's file name kept as text only (control characters and slashes removed); it never names a file. `lebar` × `tinggi` is the size of the largest generated file. `published_at` is the first time the photo went live.
- `foto_tayang` has at most the row `slot = 'hero'`. No row, or `foto_id` NULL, means the default photo.
- Reading (`App\Libraries\Foto::tayang`): the published photo; the **default** when nothing is published, when the `portal` database cannot be reached (`foto.db_unavailable` is logged) or when a file of the published photo is missing from the volume (`foto.berkas_hilang`). The landing page never fails because of the photo.
- Alt text comes from `alt_<language>` of the published photo, for the default from `Portal.foto.altBawaan` in the language files. The footer of the landing page shows `Foto: <sumber>` (`Lokandita.kreditFoto`), escaped; for the default `Josh Sorenson / Pexels`.

### Upload rules (`Gambar::periksa`, all checked before the image is decoded)

| Rule | Value | Error code |
|---|---|---|
| Size | at most 10 MB (PHP itself accepts 24 MB, so that a slightly larger file gets this message instead of being dropped) | `terlalu_besar` |
| Type | JPEG, PNG or WebP, decided from the content: `finfo` and the image header must agree. Extension and the browser's MIME type are ignored. GIF, SVG and anything else are refused | `bukan_gambar` |
| Pixels | width × height from the header at most 30,000,000 | `terlalu_banyak_piksel` |
| Smallest | at least 1600 × 900 after EXIF orientation is applied | `terlalu_kecil` |
| Decodable | GD must open it; a truncated JPEG is refused (`gd.jpeg_ignore_warning = 0`) | `tidak_terbaca` |

Required with every upload: `alt_id`, `alt_en`, `alt_ar` (at most 300 characters each), `sumber` and `lisensi` (at most 200), and `berhak = 1` (the tick box "Saya berhak memakai foto ini"). The request raises its own memory limit to 512 MB.

### Routes

In the route group of §15: behind `masuk:superadmin` (any other role `403`, no session → login), every `POST` with the CSRF field `csrf`.

| Route | Does |
|---|---|
| `GET /admin/teks/foto` | the upload form and every photo ever uploaded, with the one that is live |
| `POST /admin/teks/foto` | multipart, file field `foto` plus the required fields: checks, generates the twelve files, stores the photo as **not published**, redirects to its preview. An error answers `422` with the form and the reason |
| `GET /admin/teks/foto/{id}` | preview: the real landing partial (`publik/_depan`) with this photo, in Indonesian and in Arabic, and the publish button |
| `POST /admin/teks/foto/{id}/tayang` | publishes that photo — a new one, or an earlier one again |
| `POST /admin/teks/foto/bawaan` | back to the default photo |

- Written to `portal.audit_log` (§15) in the same transaction, with `halaman = 'foto'`, `bahasa` NULL and the photo's description (id, original file name, size, source, licence, alt texts) in `sebelum` / `sesudah`: `foto.diunggah`, `foto.ditayangkan` (first time live), `foto.dipulihkan` (an earlier photo live again), `foto.bawaan`. Publishing the photo that is already live writes nothing.
- A photo that is uploaded but not published is not referenced by any public page, but its files answer to anyone who knows the random name.

### Brand files (2026-11-22)

The brand family and its names: `docs/branding/LOKANDITA-BRAND.md`. **"LokaAuth" is not a name users see any more**: interface text says "Akun Lokandita" (`en` "Lokandita account", `ar` "حساب Lokandita"), the identity site's title and manifest say "Akun Lokandita", and new TOTP enrolments carry the issuer "Lokandita". Internal identifiers keep their names: directories, hosts, environment variables, service tokens, `"aplikasi": "auth"` and the file name in §14, log lines, and the operator's `spark` output.

Originals are `docs/branding/baru/Lokandita-Brand-Family-Variation-1/brands/<Brand>/` and are never served. What is served is derived from them by **`infra/buat-merek.sh`** (PHP/GD in the app image, no network) and committed under `apps/<app>/public/`; `infra/buat-merek.sh --periksa` fails when the committed files are not what the originals produce. `auth` and `portal` carry the Lokandita brand, `lokakode` its own.

| File (every app) | What |
|---|---|
| `/favicon.ico` | ICO holding the original 16, 32 and 48 px PNGs, light variant |
| `/merek/icon-16.png`, `icon-32.png`, `icon-192.png`, `icon-512.png` | originals, byte for byte (512 is the "logo only" file) |
| `/merek/icon-16-gelap.png`, `icon-32-gelap.png` | dark variant, linked with `media="(prefers-color-scheme: dark)"` |
| `/merek/icon-180.png` | the 180 px original on opaque `#f4f7fb` (iOS paints transparency black) |
| `/merek/site.webmanifest` | `application/manifest+json`: `name`, `short_name`, icons 192 and 512 |
| `/merek/logo-{terang,gelap}.{webp,png}`, `logo.json` | header logo: "name right" original with the transparent margin trimmed, 80 px high (shown at 40); `logo.json` = `{ lebar, tinggi }` as shown |

| File (one app) | What |
|---|---|
| `auth`, `lokakode`: `/merek/og-image.png` (not `lokaujian`: none of its pages is indexable or meant to be shared) | 1200 × 630, the light logo centred on `#f4f7fb`. **The Portal's Open Graph image stays the photo crop `/merek/og-image.jpg` above** (the owner's decision) |
| `lokakode`: `/merek/pembuka-{terang,gelap}.{webp,png}` | hero of the landing: "name below" original at 704 px |
| `portal`: `/merek/aplikasi/<kode>-{terang,gelap}.{webp,png}` | app-card icons, 112 px (shown at 56), one set per brand folder that has a "logo only" file; `<kode>` is the brand name in lower case |

The shared layout (`tata_letak.php`) writes the icon links, the manifest link, `theme-color` and the header logo; a `<picture>` chooses the dark files under `prefers-color-scheme: dark`. No original is recoloured. The CSP is unchanged (`default-src 'self'` covers the manifest, `img-src 'self'` the images).

### App list

The apps the Portal shows are data: `apps/portal/app/Config/Aplikasi.php`, one entry per app in display order — `nama`, `status` (`aktif` = a link to the address in the environment variable named by `alamat`; `segera` = not a link, badge "Segera"), `ikon` (file name under `/merek/aplikasi/`, or `null`). The one-line description is `Portal.aplikasi.<kode>` in the three language files and can be overridden as page `aplikasi` (§15). Adding an app is one entry plus one line per language; no view changes. An entry without an icon, or whose icon file is missing, is drawn with a neutral ring of the same size.

Order since 2026-11-22: `lokakode`, `lokaujian`, `lokakelas`, `lokasiber`, `lokaretas`, `lokadata`. `lokakode` is `aktif`; `lokaujian` is `aktif` since LokaUjian stage U6 (`alamat = LOKAUJIAN_URL`); the other four are `segera`. `/beranda` (§4) still shows only the apps `app_access` allows; `lokaretas` and `lokadata` are not values of `app_access.app`. `lokakelas` is one since LokaKelas stage K1 (§3) and stays `segera` here until K7, when it becomes `aktif` with `alamat = LOKAKELAS_URL`.

### Icons

Icons on the public pages (other than the app cards, which use the brand icons above) are Lucide SVG files in `packages/lokandita-auth/ikon/` (`docs/branding/LISENSI.md`), written inline by `Lokandita\Auth\Ikon::svg()`: `aria-hidden="true"` unless a label is given, class `ikon-arah` for icons that are mirrored under `dir="rtl"`. The footer of every page of the three apps uses them.

## 17. Integrity events and communication (stage 10b, `SPEC.md` §13.2, §14)

All of this is LokaKode's own: no other component reads these tables, and the judge worker has no right on them. Nothing here adds an environment variable.

**Code similarity (`SPEC.md` §13.2) is not built** — the owner's decision of 2026-11-22. There is no table, job kind or route for it.

Staff routes below are open to whoever may see the class (`App\Policy\Akses::lihatKelas`, in the query): superadmin, the pengampu of the course, a pengajar of that class. Another pengajar or pengampu gets `404`, a mahasiswa `403`. Student routes are behind `masuk:mahasiswa` and `seb` (§8). Every `POST` carries the CSRF field `csrf`.

### Integrity events

`integrity_events.kind` is one of:

| `kind` | Written by | `detail` |
|---|---|---|
| `paste_blocked` | `POST /api/integritas` (stage 9a) | `{ jalur }` — `paste`, `keyboard`, `shift_insert`, `middle_click`, `drop` |
| `typing_anomaly` | `POST /api/integritas` with `jenis=ketik` | `{ karakter, ms, cps, sebab }` |
| `seb_rejected`, `seb_terminated` | filter `seb` (§8) | `{ alasan, jalur }` |

`POST /api/integritas` (mahasiswa): fields `mp` (a problem the student may open) and either `jalur` (as before; `jenis` absent or `tempel`) or `jenis=ketik` with `karakter` (integer, characters added in one burst), `ms` (integer ≥ 0, length of the burst) and `sebab` (`ketik` or `undo`). The server stores a `typing_anomaly` only when **`karakter` ≥ 300 and `karakter` × 1000 ≥ 150 × `ms`** (`SPEC.md` §13.2: ≥ 300 characters at ≥ 150 characters per second), otherwise `422`; `cps` is computed by the server (for `ms` = 0 it equals `karakter`). A user with `paste_allowed` gets `{ "ok": true }` and nothing is stored. At most one event per user per second, as before. The measurement itself is the browser's (`public/js/soal.js`): a burst is what was added during the last two seconds; when it crosses both thresholds the page waits 0.4 s for the rest of the same burst and reports it once, with `ms` the time between its first and last insertion; Reset to the starter template and restoring the draft are not counted; undo and redo are counted with `sebab = undo`.

| Route | Does |
|---|---|
| `GET /kelas/{id}/integritas` | events of the students enrolled in that class (`AKTIF` or `LULUS`) on problems of that course, and their events without a problem (SEB), from the moment of the enrollment on; newest first, 100 per page (`halaman`). Filters: `jenis`, `mahasiswa` (user id), `pertemuan` (meeting id), `dari`, `sampai` (dates, Asia/Jakarta) |
| `GET /kelas/{id}/integritas/ekspor/{csv\|xlsx}` | the same rows under the same filters, at most 20,000; columns time (Asia/Jakarta), nomor induk, name, kind, meeting, problem, detail, IP address, user agent. Writes `integritas.diekspor` (`{ format, baris }`) to `audit_log` |

An event follows its student: after a class move it is listed in the new class.

### Notifications

```
notifications (id, user_id, kind, ref VARCHAR(80), data JSON, created_at, read_at NULL)      UNIQUE(user_id, kind, ref)
```

| `kind` | For | Created | `ref` | `data` |
|---|---|---|---|---|
| `pertemuan_dibuka` | a student `AKTIF` in the class | lazily, see below, while the class window of a published practice meeting is open (§6) | `<window id>:<open_at>`, or `<window id>:manual` when it is open by `override = 'open'` | `{ pertemuan, nomor, judul, matkul, tutup }` |
| `tutup_24jam` | same | lazily, while that window is open with `override = 'none'` and `close_at` is at most 24 hours ahead — but only for a window that is longer than 24 hours from `open_at` to `close_at`; a shorter one has its close time in `pertemuan_dibuka` already | `<window id>:<close_at>` | same |
| `sandi_direset` | the student whose password was reset | by `POST /kelas/{id}/reset-sandi` after LokaAuth answered `200` (§5) | id of the `sandi.direset` row in `audit_log` | `{ oleh: <user id>, kelas }` |

- There is no background process on the web side. `App\Libraries\Notifikasi::segarkan` runs whenever LokaKode renders a page for a mahasiswa (`BaseController::halaman`), at most once per 60 s per user (Redis key `lokakode:laju:notif:<user id>`; without Redis it runs every time), and always on `GET /notifikasi`; it inserts the missing rows with `INSERT IGNORE`. So a notification appears at the first page load after its moment, never without a page load, and never twice. A window whose times change notifies again, because the time is part of `ref`.
- A reset done inside LokaAuth by a superadmin is **not** notified: LokaKode does not learn of it.
- `created_at` is the moment the row was written, not the moment the window opened.

| Route | Does |
|---|---|
| `GET /notifikasi` | mahasiswa: own notifications, newest first, at most 100 |
| `POST /notifikasi/baca` | mahasiswa: sets `read_at` on all own unread rows; redirects to `/notifikasi` |

The number of unread rows is shown in LokaKode's own navigation (`app/Views/_nav.php`) on the student's home, meeting, leaderboard, notification and announcement pages, read when the page is rendered; the problem page has no navigation bar. The shared account menu (§4) is unchanged.

### Clarifications

```
clarifications (id, meeting_problem_id, class_id, user_id, question, created_at,
                answer NULL, answered_by NULL, answered_at NULL, visibility 'private'|'class', published_at NULL)
```

- `class_id` is the class in which the asker was `AKTIF` when asking. `visibility = 'class'` exactly when `published_at` is set, and only with an answer (check constraints).
- A student sees: own questions with their answers; and questions with `visibility = 'class'` of the class in which the student is `AKTIF` **now**, with the asker's name (the owner's decision). A private answer is seen by the asker and by staff only.
- Texts are plain text, shown escaped; question and answer 1–2,000 characters each. No notification is sent.

| Route | Does |
|---|---|
| `GET /api/soal/{mp}/klarifikasi` | mahasiswa, a problem the student may open: `{ "daftar": [{ id, pertanyaan, waktu, milikSaya, penanya, jawaban, dijawab, kelas }] }` — `penanya` is a name, `kelas` true when published to the class, `jawaban` `null` while unanswered |
| `POST /api/soal/{mp}/klarifikasi` | field `pertanyaan`; at most one per user per 60 s (`429`); answers `{ "ok": true, "id" }` |
| `GET /kelas/{id}/klarifikasi` | staff: the questions of that class, unanswered first; filter `pertemuan` |
| `POST /kelas/{id}/klarifikasi/{kid}/jawab` | staff: fields `jawaban` and `tampil` (`pribadi` or `kelas`); answers, or changes the answer or its visibility. Audit `klarifikasi.dijawab` (first answer or changed text) and `klarifikasi.diterbitkan` / `klarifikasi.ditarik` (visibility changed) |

### Announcements

```
announcements (id, class_id, author_id, title VARCHAR(150), body, created_at, withdrawn_at NULL, withdrawn_by NULL)
```

- For one class. Plain text, shown escaped with line breaks kept; title 1–150 characters, body 1–5,000. No edit and no delete: *Tarik* sets `withdrawn_at`, after which students no longer see it. A class that has an announcement or a clarification cannot be deleted.
- A student sees the announcements that are not withdrawn of the classes in which the student is `AKTIF` or `LULUS`.

| Route | Does |
|---|---|
| `GET /kelas/{id}/pengumuman` | staff: all announcements of the class, withdrawn ones marked, and the form |
| `POST /kelas/{id}/pengumuman` | staff: fields `judul`, `isi`. Audit `pengumuman.dibuat` |
| `POST /kelas/{id}/pengumuman/{aid}/tarik` | staff: withdraws it. Audit `pengumuman.ditarik`. Withdrawing one that is already withdrawn changes nothing and writes no audit row; an id that is not an announcement of that class gets `404` |
| `GET /pengumuman` | mahasiswa: own classes' announcements, newest first, at most 100; the newest three are also on `/beranda` |

In an archived academic year a dosen can read these pages but not answer, post or withdraw (`403`), like every other change to a class.

## 18. Academic roster (Lokandita core)

The academic structure of `SPEC.md` §5 — academic years, courses, classes, teacher assignments, enrollments — is **platform data** since stage A1 (2026-11-28): it lives in the core schema `roster`, owned by `auth_app`, and every app reads it. Since stage A2 (2026-11-28) it is managed in **Akun Lokandita** (LokaAuth), by a superadmin only — see "Management screens" below — and **only LokaAuth writes it**. LokaKode's management screens are gone; LokaKode reads the roster like every other app.

### Where things are

| Schema | Object | What it is |
|---|---|---|
| `roster` | `academic_years`, `courses`, `classes`, `class_teachers`, `enrollments`, `enrollment_moves` | the six roster tables, moved out of `lokakode` by one `RENAME TABLE` with ids, `AUTO_INCREMENT` values, indexes and constraints unchanged |
| `roster` | `roster_academic_years`, `roster_courses`, `roster_classes`, `roster_class_teachers`, `roster_enrollments` | **the contract**: five read-only views for reader apps |
| `lokakode` | views `academic_years`, `courses`, `classes`, `class_teachers`, `enrollments`, `enrollment_moves` | the old names, each a plain view of all columns of its table (`SQL SECURITY INVOKER`), so that LokaKode's queries, which join the roster with its own tables, read it under the old names |

Meetings, problems, class windows, submissions, scores and LokaKode's `audit_log` stay in `lokakode`. Six foreign keys of LokaKode's tables point across schemas — `meeting_class_windows`, `clarifications`, `announcements` → `roster.classes`; `meetings`, `seb_configs`, `course_base_concepts` → `roster.courses` — so the database still refuses to delete a class or course that LokaKode data depends on, whoever deletes it. Because of them and of the views, `roster` and `lokakode` are backed up and restored together (§11).

`enrollment_moves` (the history of class moves) is a roster table but not part of the contract.

### The contract views

**The views are the contract; the tables behind them are not.** A reader app queries these five views and nothing else of the roster (`SPEC-LOKAUJIAN.md` §4). They are `SQL SECURITY DEFINER` with definer `auth_app`:

```sql
CREATE VIEW roster_academic_years AS
SELECT id, label, starts_on, ends_on, status FROM academic_years;

CREATE VIEW roster_courses AS
SELECT id, code, name, owner_id FROM courses;

CREATE VIEW roster_classes AS
SELECT id, course_id, academic_year_id, name, archived_at FROM classes;

CREATE VIEW roster_class_teachers AS
SELECT class_id, user_id FROM class_teachers;

CREATE VIEW roster_enrollments AS
SELECT id, user_id, course_id, academic_year_id, class_id, status, graduated_on FROM enrollments;
```

| View | Column | Type | Meaning |
|---|---|---|---|
| `roster_academic_years` | `id` | BIGINT UNSIGNED | |
| | `label` | VARCHAR(40) | unique |
| | `starts_on`, `ends_on` | DATE | |
| | `status` | `'active'` \| `'archived'` | at most one row is `active` |
| `roster_courses` | `id` | BIGINT UNSIGNED | |
| | `code` | VARCHAR(20) | unique |
| | `name` | VARCHAR(190) | |
| | `owner_id` | CHAR(36) | the pengampu; `users.id` of §3 |
| `roster_classes` | `id` | BIGINT UNSIGNED | |
| | `course_id`, `academic_year_id` | BIGINT UNSIGNED | |
| | `name` | VARCHAR(60) | unique within course and year |
| | `archived_at` | DATETIME NULL, UTC | `NULL` = in use |
| `roster_class_teachers` | `class_id` | BIGINT UNSIGNED | |
| | `user_id` | CHAR(36) | a pengajar of that class; `users.id` |
| `roster_enrollments` | `id` | BIGINT UNSIGNED | |
| | `user_id` | CHAR(36) | `users.id` |
| | `course_id`, `academic_year_id`, `class_id` | BIGINT UNSIGNED | the class always belongs to that course and year |
| | `status` | `'AKTIF'` \| `'LULUS'` \| `'MENGUNDURKAN_DIRI'` \| `'DIPINDAHKAN'` | |
| | `graduated_on` | DATE NULL | |

What a reader may rely on:

- Ids are never reused and never change — they did not change when the tables moved (stage A1).
- One enrollment per student per course per academic year; a class move changes `class_id` on that row.
- A row can disappear only where a delete is allowed: a class without enrollments, a teacher assignment. A reader keeps working when an id it stored no longer appears.
- Capacity, creation times, who created or assigned, and the history of class moves are **not** part of the contract and cannot be read through the views.

### Who may do what

| MySQL user | On the `roster` schema |
|---|---|
| `auth_app` | everything (owner). **The only writer**: LokaAuth's roster screens and its `data:pengajar` / `data:pendaftaran` commands (§13) |
| `lokakode_app` | `SELECT` on the six tables, used through the old-name views in its own schema. No `INSERT`, `UPDATE`, `DELETE` (MySQL answers 1142, or 1356 through an old-name view), no DDL, nothing on the contract views |
| `roster_reader` | `SELECT` on the five contract views. Nothing on any table, no write privilege, nothing in any other schema |
| every other user | nothing |

- **A reader app** (LokaUjian, and since stage K1 LokaKelas) connects with `ROSTER_READER_DSN` (§10), a connection separate from its own schema's: `Lokandita\Auth\RosterDb` in the shared package. **Adding a reader app needs no new view and no new grant:** it gets the same `ROSTER_READER_DSN`.
- A reader stores `class_id`, `course_id`, `academic_year_id` as plain BIGINT UNSIGNED and `user_id` as CHAR(36), without foreign keys, and never joins its own schema with the roster: it first reads the ids it may see, then binds its own queries to them.
- **LokaKode is not a reader app in that sense.** Its queries join the roster with its own tables, so it reads the roster on the connection of its own schema, through the old-name views, with the read-only table rights above.
- What cannot go through an old-name view: a foreign key (hence the six cross-schema keys above) and DDL (`ALTER TABLE`, `TRUNCATE`). A change to the shape of a roster table is not a LokaKode migration; it is LokaAuth's.

### Management screens (Akun Lokandita, stage A2)

All under `https://auth.lokandita.com/admin/`, behind the filter `sesi:superadmin`: a pengampu, a pengajar and a mahasiswa get 403 on every one of them, for their own class as for any other (`apps/auth/tests/Roster/HakRosterTest.php`, which also fails when a roster route exists that it does not list). The rules of each action are those of `SPEC.md` §5.

| Route | What |
|---|---|
| `GET roster` | overview: active year, classes, active students, classes without a pengajar |
| `GET` `POST tahun-ajaran`, `GET` `POST tahun-ajaran/{id}`, `POST tahun-ajaran/{id}/aktifkan` | list and create, edit, activate (archives the active one) |
| `GET` `POST tahun-ajaran/baru`, `POST tahun-ajaran/baru/jalankan` | new-year tool: form, summary, run |
| `GET mata-kuliah`, `GET mata-kuliah/baru`, `POST mata-kuliah`, `GET mata-kuliah/{id}`, `GET mata-kuliah/{id}/ubah`, `POST mata-kuliah/{id}` | courses: list, create, page with its classes per year, edit |
| `POST mata-kuliah/{id}/kelas` | create a class (field `tahun`, default the active year) |
| `GET kelas/{id}`, `GET kelas/{id}/ubah`, `POST kelas/{id}`, `POST kelas/{id}/arsip`, `POST kelas/{id}/hapus` | class page, edit, archive or reopen, delete when empty |
| `POST kelas/{id}/pengajar`, `POST kelas/{id}/pengajar/hapus` | assign a pengajar by nomor induk, remove one |
| `POST kelas/{id}/daftar`, `POST kelas/{id}/daftar/jalankan` | enrolment: preview (typed numbers and/or CSV, 1 MB, 2,000 numbers), run |
| `POST kelas/{id}/mundur`, `pindah`, `lulus`, `batal-lulus` | withdraw, move within course and year, graduate, undo graduation |

- An enrolment id sent by the browser counts only if that enrolment is in the class of the URL; a move is accepted only to another, not archived class of the same course and year.
- **A class is deleted only when it has no enrolment and no move history**; the refusal states both counts. LokaAuth cannot see what other apps hold for a class. LokaKode's data is protected by the six cross-schema foreign keys: MySQL refuses the delete (1451) and the page says that LokaKode data depends on the class, without a count. **A reader app has no foreign key**, so nothing stops the delete of an empty class that a reader has stored something for; the reader must keep working, as "What a reader may rely on" says.
- Every roster transaction throws on a failed statement (`App\Libraries\Roster::mulai`): CodeIgniter otherwise rolls back silently and the page would report success.

**Audit.** A roster change and its audit row are written in one transaction, on one connection: the row goes to `identity.audit_log` (§3) with `app = 'roster'` and the action names LokaKode used (`tahun.*`, `matkul.*`, `kelas.*`, `pengajar.*`, `pendaftaran.*`). `target_id` is the user id when the target is a person, otherwise the id of the roster row; `detail` carries what LokaKode's row carried plus `target_tipe`, `course_id` and `class_id`. The page is `/admin/audit` with the filter `app = roster`. The page sorts by time, newest first.

**One history.** Roster rows that LokaKode wrote before the move stay in `lokakode.audit_log` and were **copied** to `identity.audit_log` by `infra/mysql-salin-audit-roster.sh <hitung|salin> [lokakode|lokakode_test]` (MySQL root; `salin` on production demands `SETUJU=produksi`). A copy keeps time, actor, target, IP and user agent, has `app = 'roster'`, and its `detail` gains `target_tipe`, `course_id`, `class_id`, `asal: "lokakode"` and `asal_id` (the id of the original row). The script only inserts, skips a row that already has its copy (so it can be repeated), and fails unless every roster row has a copy and the original table is unchanged. Copied are the actions `tahun.*`, `kelas.*`, `pengajar.*`, `pendaftaran.*`, `matkul.dibuat` and `matkul.diubah`; `matkul.konsepDasar` is curriculum and stays LokaKode's.

**What is left in LokaKode.** `GET /mata-kuliah`, `/mata-kuliah/{id}` and `/kelas/{id}` are read pages (the class page keeps the password reset of `SPEC.md` §3); a superadmin sees a link to the same page in Akun Lokandita, a dosen a sentence saying who manages it. The old management addresses (`/tahun-ajaran…`, `/mata-kuliah/baru`, `/mata-kuliah/{id}/ubah`, `/kelas/{id}/ubah`, and every `POST` that changed the roster) are behind `masuk:superadmin` and handled by `App\Controllers\Dipindahkan`, which reads and writes nothing: `GET` answers 303 to `{AUTH_PUBLIC_URL}/admin/<same path>`, `POST` answers 303 to the parent page there (`/admin/kelas/{id}`, `/admin/mata-kuliah/{id}`, `/admin/tahun-ajaran`) and the posted fields are dropped. A dosen, the pengampu included, gets 403 (`apps/lokakode/tests/Akademik/RosterHanyaBacaTest.php`).

**Leaderboard cache.** LokaAuth cannot discard LokaKode's cached leaderboards (§6 Redis keys `lokakode:papan:*`), so the cache key carries a stamp of the enrolments it was computed from — row count, `AKTIF` count and the latest `updated_at` of the class or of the academic year. Every roster write of LokaAuth sets `updated_at`; a move, withdrawal or graduation therefore shows on the next request.

### How it is put in place

`infra/mysql-pindah-roster.sh <status|pindah|pasang|balik> [lokakode|lokakode_test]`, as MySQL root, because no app user has rights on both schemas:

- `pindah` — moves the six tables from `lokakode` to `roster` (one atomic `RENAME TABLE`; the foreign keys follow), then does `pasang`. On the production schema it demands `SETUJU=produksi`: a backup first, LokaKode and LokaUjian in maintenance (`docs/RESTORE.md`).
- `pasang` — drops the five contract views that LokaKode's migration `000009` creates in `lokakode`, creates the six old-name views and the five contract views, and sets the grants above — since stage A2 it grants `lokakode_app` `SELECT` only and revokes the `INSERT`, `UPDATE`, `DELETE` of stage A1 (`infra/mysql-hak-roster.sh [roster|roster_test]` for `roster_reader`). Safe to repeat; run by `infra/deploy.sh lokakode` (§11). It fails unless every contract view can actually be read.
- `balik` — the way back to the layout before A1.

The tables are still **created** by LokaKode's migration `000001` in LokaKode's schema; a new server and every test run reach this layout by LokaKode's migrations followed by `pindah`. `infra/tes.sh` builds `lokakode_test` and `roster_test` that way each time (`skema_lokakode_tes`), so tests run on the production layout; tests of every app write their roster rows as `auth_app` on `roster_test` (`TES_ROSTER_TULIS_DSN`, §12).

`apps/lokakode/tests/Schema/ViewRosterTest.php` holds, against real MySQL: the columns and types above, read as `roster_reader`; that the old names are views of all columns; that `lokakode_app` reads all six tables and is refused every `INSERT`, `UPDATE` and `DELETE` on each of them, by the old name and directly; and that it can neither read the contract views nor change the shape of a roster table. `infra/smoke.sh` checks 13, 20 and 21 hold the same for production.

**LokaKelas is the second reader app (since stage K1).** It carries the same `ROSTER_READER_DSN` as LokaUjian, reads the five views with the columns above and nothing else of the roster, never writes it and never copies it: no new view, no new grant, and no table of `lokakelas` holds roster rows. `apps/lokakelas/tests/RosterTest.php` and `infra/smoke.sh` check 24 prove it. Since stage K2 the list of reader apps that Akun Lokandita shows next to an enrolment (`App\Libraries\Roster::PEMBACA`) names LokaKelas: a student of a class who lacks `lokakelas` access is marked on the class page and in the enrolment preview, as for LokaKode and LokaUjian.

## 19. LokaUjian — access and scope (stage U1, `SPEC-LOKAUJIAN.md` §3, §4)

LokaUjian's own; no other component calls these routes. They are recorded here so that the tests against real containers have something to hold on to. Everything below is read from the roster views (§18) and from `user_directory` (§3); LokaUjian's own tables come with stage U2 (§20). Nothing here adds an environment variable.

Authentication is §4 with app name `lokaujian` (filter `masuk`, account routes from `Routes::akun()`), so a user without `app_access` for `lokaujian` gets `403` on every route below, whatever their classes.

Scoped roles are derived on **every request** from the views and are cached nowhere:

| Scoped role | Derived from |
|---|---|
| Pengampu of a course | `roster_courses.owner_id` |
| Pengajar of a class | `roster_class_teachers` |
| Mahasiswa of a class | `roster_enrollments.status = 'AKTIF'`, and the class has `archived_at IS NULL`, and its academic year is `active` |

The rules live once, in `App\Policy\Akses`, as SQL conditions that `App\Libraries\Roster` puts into every roster query; no function fetches a course or a class by id alone.

- **Sees a class:** superadmin; the pengampu of its course; a pengajar of that class.
- **Sees a course:** superadmin; its pengampu; a dosen who is pengajar of at least one of its classes — who then sees its code, name, pengampu and only their own classes.
- A dosen outside that scope gets `404` with the page *Halaman tidak ditemukan*; the answer for an id that does not exist is the same page, and the container logs `access.denied` with reason `outside_scope_or_missing`. A mahasiswa on a staff route gets `403` from the filter.

| Route | Who | Does |
|---|---|---|
| `GET /` | public (§4) | short page with "Masuk"; with a `lokandita_sid` cookie it redirects to `/beranda` |
| `GET /beranda` | any session; **not** behind filter `seb` (`SPEC-LOKAUJIAN.md` §9.1) | staff: the classes they see in the active academic year, with the number of `AKTIF` students and the pengajar. Mahasiswa: the list of their exams — empty until U3 — and the classes in which they are mahasiswa by the rule above |
| `GET /mata-kuliah` | superadmin, dosen | the courses they see |
| `GET /mata-kuliah/{id}` | same, in scope | the course and those of its classes in the active academic year that they see; for whoever manages the course (§20) also the way to its question bank and exams |
| `GET /kelas/{id}` | same, in scope | course, academic year, pengampu, pengajar, and the `AKTIF` students (nomor induk, name) ordered by nomor induk |

- Lists hold the active academic year only. `GET /kelas/{id}` also opens a class of an archived year that is in scope, marked as archived; an archived class is listed for its staff with a mark and is never a class of a mahasiswa.
- Names and nomor induk come from `user_directory` at the moment of the request; an id without a row there is shown as "Akun Lokandita tidak ditemukan".
- Every page is `noindex, nofollow`; pages behind a session carry `Cache-Control: no-store`.
- `apps/lokaujian/tests/Policy/MatriksAksesTest.php` fails when a route registered in `Config/Routes.php` is missing from its matrix; `LingkupKelasTest.php` holds the cross-class cases.

## 20. LokaUjian — question bank, pictures and exam file (stage U2, `SPEC-LOKAUJIAN.md` §5, §5.4, §6.3)

LokaUjian's own; no other component reads these tables or calls these routes. Recorded here so that the tests against real containers have something to hold on to. Nothing here adds an environment variable.

### Who manages a course

**Superadmin, and the pengampu of the course** (`roster_courses.owner_id`). Nobody else reads or writes its bank, pictures or exams.

LokaUjian never joins its schema with the roster (§18). `App\Policy\Akses::idMatkulDiampu()` reads the ids of the courses the user manages from the roster views, once per request and never kept beyond it; `Akses::diKelola()` turns them into the condition `course_id IN (…)`, and **every** query of `App\Libraries\Bank`, `Ujian` and `Media` carries that condition together with the course id of the route. No function fetches a question, group, picture or exam by its id alone.

- Every route below except `/gambar/…` has the course id in its path: `/mata-kuliah/{m}/…`, behind `masuk:superadmin,dosen`. A course outside what the user sees → `404` (*Halaman tidak ditemukan*, as §19). A dosen who sees the course as pengajar but does not manage it → `403`. A mahasiswa → `403` from the filter.
- A question, group or exam id that belongs to another course, in whichever course's path it is requested, → `404`, the same answer as for an id that does not exist.
- In an archived academic year nothing changes here: the bank belongs to the course, not to a year.

### Tables (`lokaujian` schema)

```
audit_log        (id BIGINT PK, actor_id, action, target_tipe, target_id, course_id, class_id, detail JSON, ip, user_agent, created_at)
images           (id, course_id, kunci CHAR(32) UNIQUE, jenis 'png'|'jpeg', lebar, tinggi, byte, sha256 CHAR(64),
                  uploaded_by, uploaded_at)                                                   UNIQUE(course_id, sha256)
question_groups  (id, course_id, text, image_id NULL → images, image_alt NULL, content_hash CHAR(64), archived_at NULL,
                  created_by, created_at, updated_by, updated_at)
questions        (id, course_id, group_id NULL → question_groups, position NULL, type, text, points DECIMAL(5,2),
                  answer TINYINT NULL, image_id NULL → images, image_alt NULL, content_hash CHAR(64), archived_at NULL,
                  created_by, created_at, updated_by, updated_at)                              UNIQUE(group_id, position)
question_options (id, question_id → questions, position, text VARCHAR(1000), correct, image_id NULL → images, image_alt NULL)
                                                                                              UNIQUE(question_id, position)
exams            (id, course_id, title, kind 'ujian'|'kuis', instructions, mode 'per_mahasiswa'|'dikendalikan_dosen',
                  duration_minutes NULL, shuffle_questions, shuffle_options, status 'draf'|'terbit'|'arsip',
                  created_by, created_at, updated_at)
exam_items       (id, exam_id → exams, position, question_id NULL → questions, group_id NULL → question_groups)
                                                                                              UNIQUE(exam_id, position)
```

- `course_id` is the roster's id and every `*_by` / `actor_id` is `users.id` of §3: no foreign key leaves the schema.
- `questions.type` is `benar_salah`, `pilihan_ganda`, `isian` or `uraian` and never changes after creation. `answer` is set exactly for `benar_salah`. `points` is 0.25–100 in steps of 0.25. A question with `group_id` is a member of that group at `position` (1–20, no gaps); it is never listed, archived or put into an exam on its own.
- A `pilihan_ganda` has 2–6 options and exactly one with `correct = 1`. **An option may carry a picture, and its text may then be empty** (the owner's decision of 2026-11-25, overruling `SPEC-LOKAUJIAN.md` §17 point 10). A question and a group carry at most one picture each; a group needs a text or a picture.
- **The alternative text belongs to the use, not to the file**: `image_alt` sits next to `image_id` and is required whenever `image_id` is set (1–300 characters). `images` holds one row per stored file per course; the same file may be used with different alternative texts.
- `content_hash` is the SHA-256 of the content in a fixed form — for a question: type, text, points, answer, picture (SHA-256 of the file and its alternative text), and the options with their order, key and pictures; for a group: text, picture, and the hashes of its questions in order. It is recomputed on every save and is how an import recognises content that is already in the bank.
- `exam_items` holds exactly one of `question_id` (a question outside a group) or `group_id` per row. An exam item refers to the bank: a `draf` follows later edits in the bank. Publishing copies the content into the frozen tables of §22; the `exam_items` rows stay, so a question that a published exam was made from still counts as used.
- A question or group that any exam uses — a draft included — cannot be deleted, only archived (`archived_at`): hidden from the bank list, kept for its exams. One that no exam uses can be deleted for good; its picture file stays.
- `audit_log` is append-only: `App\Libraries\Audit` only inserts, in the transaction of the change, and no route changes or deletes a row. The actor of a row written from a `spark` command is the person named by `--oleh`, and its `detail` carries `lewat: cli`.

| `action` | When | `detail` |
|---|---|---|
| `ujian.dibuat` | a draft made from ticked bank items | `{ judul, butir, soal }` |
| `ujian.diimpor` | a file accepted | `{ judul, butir, soal, berkas, soal_baru, gambar, gambar_baru }` |
| `ujian.impor.ditolak` | a file refused (`target_tipe = berkas`) | `{ berkas, alasan, di, kesalahan }` — code and JSON path of the first mistake, and how many there were; never content of the file |
| `ujian.diekspor` | a file handed out | `{ berkas, soal, byte }` |
| `ujian.dihapus` | a draft deleted | `{ judul, soal }` |
| `soal.dihapus`, `kelompok.dihapus` | a permanent delete from the bank | `{ tipe, kelompok }` / `{ soal }` |

Creating, editing and archiving in the bank are not audited (`SPEC-LOKAUJIAN.md` §13 does not list them); the rows carry `created_by` / `updated_by`.

### Routes

All under `/mata-kuliah/{m}`, for whoever manages course `m`. Every `POST` carries the CSRF field `csrf`; forms with a file are `multipart/form-data`.

| Route | Does |
|---|---|
| `GET /bank` | the bank: questions outside a group and groups, oldest first, with type, points, first words and the exams that use each. Query: `q` (words in a question's or group's text), `tipe` (one of the four types, or `kelompok`), `arsip=1` (the archived ones instead) |
| `GET /bank/soal/baru?tipe=<type>[&kelompok=<id>]`, `POST /bank/soal` | form and creation of one question; with `kelompok` it becomes the last question of that group (at most 20, else `422`) |
| `GET /bank/soal/{id}` | preview of a question as a student sees it, marked *Pratinjau*, then — outside that partial — its key and the actions. A group member redirects to its group |
| `GET /bank/soal/{id}/sunting`, `POST /bank/soal/{id}` | form and save. The type cannot be changed |
| `POST /bank/soal/{id}/arsip` | field `arsip` `1` or `0`; `404` for a group member |
| `POST /bank/soal/{id}/hapus` | permanent delete; refused (redirect with `pesan=dipakai`, nothing changed) when an exam uses it or its group |
| `POST /bank/soal/{id}/geser` | group members only: field `arah` `naik` or `turun`, one step |
| `GET /bank/kelompok/baru`, `POST /bank/kelompok`, `GET /bank/kelompok/{id}`, `GET /bank/kelompok/{id}/sunting`, `POST /bank/kelompok/{id}`, `POST /bank/kelompok/{id}/arsip`, `POST /bank/kelompok/{id}/hapus` | the same for a group's shared part; the group page previews the whole group and lists its questions with keys. Deleting a group deletes its questions |
| `GET /ujian` | the exams of the course that are not archived (`?arsip=1`: the archived ones instead) with number of questions, total points and the split between automatically scored and lecturer-marked points; and the import form |
| `POST /ujian` | fields `judul`, `jenis` (`ujian`/`kuis`), `butir[]` (`s<question id>` or `k<group id>`): a new `draf` holding those bank items in the order sent, with mode `dikendalikan_dosen`, no duration and no shuffling. Refused, with nothing stored, for no item, an item that is not a question outside a group or a group of this course, an empty group, or more than 200 questions |
| `GET /ujian/{id}` | preview of the whole exam with the student's partial; no key on the page. Since U3 also its state, its sessions and the actions of §22 |
| `GET /ujian/{id}/ekspor`, `POST /ujian/{id}/ekspor` | the page that says the file contains every key; the file (below) |
| `POST /ujian/impor` | file field `berkas`: import (below). Accepted → redirect to the new exam; refused → `422` with every mistake |
| `POST /ujian/{id}/hapus` | deletes an exam of any status that has **no attempt**, with its sessions; its questions stay in the bank. With an attempt: redirect with `pesan=ada_pengerjaan`, nothing changed |

Form fields of a question: `type`, `text`, `points` (a comma is accepted as decimal sign), `answer` (`benar`/`salah`), `gambar` (file), `alt`, `hapus_gambar`; for `pilihan_ganda` six rows `opsi_teks[0…5]`, `opsi_gambar_0…5` (files), `opsi_alt[…]`, `opsi_hapus_gambar[…]` and `benar` (the row that is correct). A row with neither text nor picture is not an option. A mistake answers `422` with the form, everything typed, and one sentence per mistake; nothing is stored. Forms and import go through the same rules (`App\Libraries\Aturan`).

Preview uses the view partials `_soal` and `_kelompok`, which the student's exam page of stage U3 will use; they hold no key and no hint of correctness. A preview creates and records nothing. Text is Markdown (`league/commonmark`, raw HTML escaped, unsafe links removed) inside `dir="auto"`.

### Pictures

- **Volume** `lokandita_lokaujian_media` at `/srv/media` in `lokaujian` only (§9); files are `/srv/media/soal/<kunci>.png` or `.jpg`, `kunci` = 32 hex characters from `random_bytes(16)`. A file is never changed or deleted.
- **Upload checks** (`App\Libraries\Gambar::periksa`, before the image is decoded): at most 5 MB (`terlalu_besar`); JPEG, PNG or WebP decided from the content, `finfo` and the image header agreeing — extension and browser MIME type are ignored (`bukan_gambar`); at most 30,000,000 pixels (`terlalu_banyak_piksel`). There is no minimum size.
- **The upload is never stored.** `Gambar::tulis` decodes it (a truncated file is refused, `tidak_terbaca`) and writes one new file from the pixels: PNG for a PNG upload (transparency kept), JPEG quality 85 otherwise (transparency on white), EXIF orientation applied, longest side at most 2000 px. A result above 5 MB is refused (`hasil_terlalu_besar`). The new file carries no metadata and nothing that was appended to the upload.
- A result whose SHA-256 equals a stored picture of the same course is not stored twice; the existing row is used.
- **Pictures are not static files.** Apache's `/media/` (§16) answers only names of the form `<32 hex>-<digits>.(avif|webp|jpg)`; a question picture is `<32 hex>.png|jpg`, so `/media/soal/…` is `403` for every name, with or without a session.
- **`GET /gambar/<kunci>`** (filter `masuk`, any role) is the only way out: the app reads the row with `Akses::diKelola()` in the query and answers the file with its `Content-Type`, `Cache-Control: private, no-store` and `X-Content-Type-Options: nosniff`. Besides whoever manages the course, since stage U3 the picture is answered to a staff member who may run a session (§22) of a published or archived exam whose frozen copy contains it, and to a mahasiswa **only while that student has an attempt in progress** on such an exam, or — since stage U5 — an attempt in a class whose results are released at level `nilai_dan_kunci` (the review, §24). A `kunci` of another course, an unknown `kunci` and every other request get the same `404`. A row whose file is missing is `404` with the log line `gambar.berkas_hilang`.
- `infra/backup.sh` writes the volume as `media-lokaujian.tar.gz` (through `docker exec lokaujian tar`) after the dump; `infra/uji-restore.sh` unpacks it into a temporary directory, refuses any file not named `soal/<32 hex>.png|jpg`, checks every row of the restored `lokaujian.images` against its file (size and SHA-256), and compares the archive with the live volume (`docs/RESTORE.md`).
- Test containers have no volume: their `/srv/media` is the image's own directory. A `spark` command run by a test writes pictures inside the test-runner container, not inside `lokaujian-tes`.

### Exam file format

One JSON file per exam, UTF-8 (a BOM is accepted). Used by `POST /ujian/impor`, `POST /ujian/{id}/ekspor` and by `php spark ujian:impor` / `ujian:ekspor`. `apps/lokaujian/contoh/ujian-contoh.json` is a file with every type of content.

```json
{
  "format": "lokaujian-ujian/1",
  "course": "DDP101",
  "title": "Kuis 1 — Percabangan",
  "kind": "kuis",
  "instructions": "Kerjakan semua soal.",
  "settings": {
    "mode": "per_mahasiswa",
    "duration_minutes": 30,
    "shuffle_questions": true,
    "shuffle_options": true
  },
  "items": [
    { "type": "benar_salah", "text": "…", "points": 1, "answer": true },
    { "type": "pilihan_ganda", "text": "…", "points": 2,
      "options": [ { "text": "…" }, { "text": "…", "correct": true }, { "text": "", "image": "g2" } ],
      "image": "g1" },
    { "type": "isian", "text": "…", "points": 2 },
    { "type": "uraian", "text": "…", "points": 10 },
    { "type": "kelompok", "text": "…bacaan…",
      "questions": [
        { "type": "pilihan_ganda", "text": "…", "points": 1,
          "options": [ { "text": "…", "correct": true }, { "text": "…" } ] },
        { "type": "isian", "text": "…", "points": 1 }
      ],
      "image": "g3" }
  ],
  "images": {
    "g1": { "type": "png",  "alt": "Diagram alir", "sha256": "…", "data": "<base64>" },
    "g2": { "type": "png",  "alt": "Belah ketupat", "sha256": "…", "data": "<base64>" },
    "g3": { "type": "jpeg", "alt": "Denah",        "sha256": "…", "data": "<base64>" }
  }
}
```

| Field | Rule |
|---|---|
| `format` | Exactly `lokaujian-ujian/1` |
| `course` | Exact course code, case included; the importing user must be superadmin or its pengampu. On the web it must be the course of the page |
| `title` | 1–190 characters, one line |
| `kind` | `ujian` or `kuis`; default `ujian` |
| `instructions` | Markdown, at most 5,000 characters; may be empty or absent |
| `settings.mode` | `per_mahasiswa` or `dikendalikan_dosen` |
| `settings.duration_minutes` | Integer 5–600; required for `per_mahasiswa`, optional or `null` for `dikendalikan_dosen` |
| `settings.shuffle_questions`, `settings.shuffle_options` | Boolean; default `false` |
| `items` | 1–200 questions in all, counting those inside groups. Order in the file is the exam order |
| `type` | `benar_salah`, `pilihan_ganda`, `isian`, `uraian`, or `kelompok` (top level only; a group cannot hold a group) |
| `text` | Markdown, 1–10,000 characters for a question; for a group at most 20,000, and it may be empty or absent when the group has an `image`. Raw HTML is shown as text |
| `points` | Number 0.25–100 in steps of 0.25; default 1. Not allowed on a `kelompok` |
| `answer` | `benar_salah` only, required: `true` or `false` |
| `options` | `pilihan_ganda` only, required: 2–6 objects `{ "text"?, "correct"?, "image"? }`; `text` at most 1,000 characters, and it may be empty or absent only when the option has an `image`; **exactly one** has `"correct": true` |
| `questions` | `kelompok` only: 1–20 questions of the four types |
| `image` | Optional on a question, on a group and on an option: a key of `images` |
| `images.<key>` | Key `[a-z0-9_-]{1,40}`; `type` `png` or `jpeg`, which must be what the content is; `alt` 1–300 characters — the alternative text of the uses that name this key; `data` Base64 of the file; `sha256` lower-case hex of the decoded bytes. At most 40 entries. Every entry must be used by an item. The same file may appear under two keys with different `alt` |

Rules:

- At most 24 MB. Types are checked strictly (a number in quotes is not a number). Unknown keys are refused at every level; a key that does not belong to the type (`options` on an `isian`, `answer` on a `pilihan_ganda`, `points` on a `kelompok`) is refused; a key written twice in one object is refused. **Any mistake refuses the whole file and nothing is stored** — no question, picture row, picture file or exam. All mistakes found are reported together (at most 50), each with its JSON path, its line in the file, and a sentence that says what to change (`items[2].options (baris 14): tepat satu opsi harus ditandai sebagai jawaban benar; sekarang 2`), in the language of the user.
- Text is stored with `\n` line ends and without leading or trailing white space; forms store it the same way.
- An import creates one new exam in `draf`, as the importing user. A question outside a group whose content hash equals one already in that course's bank — archived ones included, which stay archived — is reused; so is a group whose shared part and questions all equal a stored group. Anything else is added to the bank.
- A picture whose `sha256` equals a stored picture of that course is reused as it is. Any other picture goes through the upload checks above and is written anew from its pixels; its `sha256` in later exports is that of the stored file.
- The export of a `terbit` or `arsip` exam writes its frozen copy (§22), not the bank.
- The export writes the stored files and is a pure function of the exam's content: two-space indentation, one newline at the end, `/` and non-ASCII characters unescaped, keys in this order — top level as in the table; `settings`: `mode`, `duration_minutes` (always written, `null` when there is none), `shuffle_questions`, `shuffle_options`; an item: `type`, `text`, `points`, `answer`, `options`, `questions`, `image`; an option: `text` (always written), `correct` (only when `true`), `image`; a picture: `type`, `alt`, `sha256`, `data`. Pictures are named `g1`, `g2`, … in the order of first use (a group's picture before those of its questions, a question's before those of its options). **Exporting, importing that file into the same course and exporting again gives a byte-identical file.**
- The file never holds classes, sessions, schedules, students, answers or ids of the database.
- The export contains the keys: `Content-Type: application/json; charset=utf-8`, `Cache-Control: no-store`, `Content-Disposition: attachment; filename="lokaujian-<course code>-<exam id>.json"`.
- `docker exec -i lokaujian php spark ujian:impor [file] --oleh <nomor induk> [--nama <file name>]` reads standard input without a file argument and exits 0 only when the file is accepted; a refusal prints every mistake with path and line. `php spark ujian:ekspor <exam id> --oleh <nomor induk>` prints the file to standard output and everything else to standard error. `--oleh` must be an active superadmin, or an active dosen with `lokaujian` access who is the pengampu of the course; an exam of a course that person does not manage is answered like one that does not exist.

## 21. LokaUjian scheduler (stage U3, `SPEC-LOKAUJIAN.md` §7.5)

`lokaujian-jadwal` (§9) runs `php spark ujian:jadwal` from the app image: one loop, one pass every 10 seconds, each pass idempotent. It has no state of its own; MySQL is the source of truth, and **nothing a student may or may not do depends on it having run**: whether an attempt may be answered is derived from the time on every read and every write (§22 "The time rule").

- **What a pass does:** one statement that marks every attempt whose deadline passed more than 10 seconds ago (the grace of §22) as submitted — `submitted_at` = the deadline itself, `submit_how` = `diakhiri_dosen` when the session was ended by the lecturer and the attempt has no extra time, else `waktu_habis`. The state of a session (open, closed, running, finished) is not stored anywhere and is derived from its times, so a pass has nothing to do for it. Since stage U5 the same pass then **scores** every submitted attempt that has no score yet (`App\Libraries\Nilai`, §24); an attempt reopened for a student (§24) is marked `waktu_habis` when its reopening ends.
- The lecturer's session page and its live view, the CSV downloads, the release of results and the student's review run the same pass before they read, so their numbers are right while the scheduler is down.
- **Heartbeat:** Redis key `lokaujian:jadwal` (DB `3`), JSON `{ commit, pid, nama, mulai, waktu, lintasan }` — `nama` = `<host name>:<pid>`, `mulai` and `waktu` in UTC as `YYYY-MM-DDTHH:MM:SSZ`, `lintasan` = passes since the start — written after every pass with a lifetime of 60 s. A missing key means no scheduler is running. `infra/deploy.sh lokaujian`, `infra/smoke.sh` (check 16), `infra/tes-infra.sh` and the lecturer's session page read it.
- **Exactly one scheduler per schema.** A scheduler that finds the heartbeat of another process watches it for up to 25 seconds: when it advances, the newcomer exits with one log line; when it stands still (the container that wrote it is gone), the newcomer takes over. The process handles no signal: stopped, it dies at once, and its key expires by itself. (The draft said "deleted on a clean stop"; the image has no `pcntl`, and a key that only ever expires needs none.)
- It connects as `lokaujian_app` through `DB_DSN`; it makes no HTTP call and no call to LokaAuth.
- `php spark ujian:jadwal --sekali` runs one pass and exits (tests; no heartbeat). `--periksa` runs nothing and exits 0 when the heartbeat of this container exists (the container's health check).
- Exit code 78 means a missing environment variable, as for the judge worker.

## 22. LokaUjian — publishing, sessions and attempts (stage U3, `SPEC-LOKAUJIAN.md` §6, §7, §8, §9.2)

LokaUjian's own; no other component reads these tables or calls these routes. Recorded here so that the tests against real containers have something to hold on to.

### Who may do what

- **Manage** (edit a draft, publish, withdraw, archive, delete, give an exam to a class, change a schedule, delete a session): whoever manages the course (§20).
- **Run a session** (see its page, open, close, start, set the end, end, preview the exam): whoever **sees the class** (§19) — superadmin, the pengampu of its course, a pengajar of that class. `App\Policy\Akses::idKelasDilihat()` reads those class ids from the roster once per request and `Akses::diJalankan()` turns them into `class_id IN (…)`; every query of `App\Libraries\Sesi` carries it. A session outside that scope is `404`, the same answer as for an id that does not exist. Schedule and delete answer `404` to a pengajar.
- **Mahasiswa:** a student finds a session only when its class is one of theirs by the rule of §19 (`Akses::diKelasSaya()`), or when their own attempt already belongs to it — a student who leaves the class after starting keeps the attempt. **No address carries an attempt id**: student routes carry the session id, and the attempt is looked up from (exam of that session, logged-in user). A session of another class is `404`, identical to one that does not exist. Staff on a student route get `403` from the filter.

### Tables (`lokaujian` schema, migration `2026-11-25-000002`)

```
exams            + published_at NULL, published_by NULL
exam_groups      (id, exam_id → exams, text, image_id NULL → images, image_alt NULL, source_group_id NULL)
exam_questions   (id, exam_id → exams, position, exam_group_id NULL → exam_groups, type, text, points, answer NULL,
                  image_id NULL → images, image_alt NULL, source_question_id NULL)            UNIQUE(exam_id, position)
exam_options     (id, exam_question_id → exam_questions, position, text, correct, image_id NULL → images, image_alt NULL)
                                                                                              UNIQUE(exam_question_id, position)
sessions         (id, exam_id → exams, course_id, class_id, open_at NULL, close_at NULL, started_at NULL, end_at NULL,
                  ended_by NULL, created_by, created_at, updated_at)                           UNIQUE(exam_id, class_id)
attempts         (id, session_id → sessions, exam_id → exams, class_id, user_id, started_at, extra_minutes DEFAULT 0,
                  submitted_at NULL, submit_how 'mahasiswa'|'waktu_habis'|'diakhiri_dosen' NULL, urutan JSON,
                  page_token CHAR(32), last_saved_at NULL)                                     UNIQUE(exam_id, user_id)
answers          (id, attempt_id → attempts, exam_question_id → exam_questions, option_id NULL → exam_options,
                  benar NULL, text NULL, ragu, counter, saved_at)                              UNIQUE(attempt_id, exam_question_id)
integrity_events (id, user_id, attempt_id NULL, session_id NULL, kind, detail JSON, ip, user_agent, created_at)
```

- **The frozen copy.** `exam_groups`, `exam_questions` and `exam_options` are written by publishing and by nothing else: every question, option, key, points value and picture reference of the exam, with `position` 1…n in exam order (the questions of a group are consecutive). Later edits in the bank never reach them. Withdrawing an exam to `draf` deletes them. Ids in every student page and request are ids of the frozen copy, never of the bank.
- `sessions` holds times, not a state. The state is derived: for `per_mahasiswa` the session is **open for starting** while `open_at <= now` and (`close_at` is null or `now < close_at`); for `dikendalikan_dosen` it **runs** from `started_at` until its end, which is `end_at`, and never later than 8 hours after `started_at`. `ended_by` is set by "Akhiri".
- **One attempt per student per exam** is enforced by `UNIQUE(exam_id, user_id)`. `urutan` is `{ "soal": [frozen question ids in this student's order], "opsi": { "<question id>": [option ids in this student's order] } }`, fixed when the attempt is created and never rewritten. With question shuffling the units of the shuffle are groups and questions outside a group; inside a group the order never changes. *Benar* / *Salah* are not shuffled.
- `extra_minutes` is part of the deadline; it is granted through §24. The columns stage U5 added to `attempts` and `sessions` are listed there.
- An answer row with `option_id`, `benar` and `text` all empty is "not answered" (a cleared choice keeps its row and its counter).
- All times are UTC. No attempt, answer or integrity event is ever deleted; a session or an exam can be deleted only while it has no attempt.

### The time rule

Written once, in `App\Libraries\Tenggat`, as SQL over MySQL's clock (`UTC_TIMESTAMP()`); the browser's clock and the container's clock decide nothing. The deadline is not stored:

```
deadline = per_mahasiswa:       attempts.started_at + exams.duration_minutes + extra_minutes
           dikendalikan_dosen:  end of the session (above)                   + extra_minutes
           reopened (§24):      attempts.reopen_until, in place of both
```

- **A student may answer exactly when the attempt is not submitted and the server's time is before its deadline.** An attempt whose deadline has passed is ended whatever its stored status says.
- A save is accepted up to **10 seconds** after the deadline; the grace is not shown and not configurable. Anything later is refused.
- A student who starts just before a `per_mahasiswa` session closes gets the full duration. A student who joins a running `dikendalikan_dosen` session gets the time that is left.

### Exam routes (in addition to §20), for whoever manages course `m`

All under `/mata-kuliah/{m}/ujian/{id}`; a draft route on an exam that is not a `draf` answers `404`.

| Route | Does |
|---|---|
| `GET /sunting` | form of a `draf`: settings, the order of its items, and the bank items not yet in it |
| `POST ` (the exam itself) | fields `judul`, `jenis`, `petunjuk`, `mode`, `durasi`, `acak_soal`, `acak_opsi`; checked by the rules of the exam file (§20). A mistake → `422` with the form |
| `POST /butir` | `butir[]` as in `POST /ujian`: appends bank items |
| `POST /butir/{position}/geser`, `POST /butir/{position}/hapus` | field `arah` `naik` or `turun`: one step; or removes the item (the last one cannot be removed) |
| `POST /terbit` | publishes: writes the frozen copy, `status = terbit`. Refused with `422` and a list of **exactly what is missing** — no question; a `pilihan_ganda` without exactly one correct option; a `benar_salah` without a key; `per_mahasiswa` without a duration — and nothing stored |
| `POST /tarik` | back to `draf`, only while the exam has no attempt (`pesan=ada_pengerjaan` otherwise). Its sessions stay and are shown to students again when it is published again |
| `POST /arsip` | field `arsip` `1` or `0`: `terbit` ↔ `arsip`. Archiving is refused while an attempt is running (`pesan=sedang_berjalan`). An archived exam is in no student's list and its sessions take no action |
| `POST /sesi` | fields `kelas`, and for `per_mahasiswa` `buka`, `tutup` (`YYYY-MM-DDTHH:MM`, Asia/Jakarta): gives a `terbit` exam to a class of this course that is not archived and belongs to the active academic year. At most one session per exam per class |

### Session routes, for whoever may run the session

| Route | Does |
|---|---|
| `GET /sesi/{id}` | state, the server's time, the times of the session, whether the scheduler is alive, and since stage U5 the live view per student with its actions (§24). No answer and no score |
| `GET /sesi/{id}/pratinjau` | the published exam with the student's partial, no key |
| `POST /sesi/{id}/buka`, `/tutup` | `per_mahasiswa`: open from now (a closing time still ahead is kept, one that has passed is cleared), or close now. Closing stops nobody who is working |
| `POST /sesi/{id}/mulai` | `dikendalikan_dosen`: the clock starts for the whole class. Optional `menit` (1–480) or `jam` (`HH:MM`, Asia/Jakarta) sets the end with it |
| `POST /sesi/{id}/akhir` | sets or changes the end of a running session: `menit` from now, or `jam` |
| `POST /sesi/{id}/akhiri` | ends the session **30 seconds from now** for everyone; the end cannot be changed afterwards |
| `POST /sesi/{id}/jadwal`, `/hapus` | managers only: new `buka` / `tutup`; delete a session that has no attempt |

A refused action redirects to the session page with `pesan=g_<reason>` and changes nothing.

### Student routes

All behind `masuk:mahasiswa` and `seb` (below); `{s}` is a session id.

| Route | Does |
|---|---|
| `GET /beranda` (§19, not behind `seb`) | the student's exams: in progress, not taken yet, finished. Title, kind, mode, duration and schedule — nothing of the content |
| `GET /ujian-saya/{s}` | before the start: number of questions, time, instructions, rules, and *Mulai* — or the waiting page, which asks `…/keadaan` every 5 seconds and turns into the exam by itself when the lecturer starts. While running: *Lanjutkan*. Afterwards: the receipt — received, when, how, how many answered; the objective score only when the results of the class are released (§24) |
| `POST /ujian-saya/{s}/mulai` | creates the attempt, or returns the existing one; redirects to `/kerjakan`. Not accepted yet → back with `pesan=belum` |
| `GET /ujian-saya/{s}/kerjakan` | the exam page, loaded once with the whole exam and no key. **Opening it takes the attempt over**: a new `page_token` is written. An attempt that has ended redirects to the receipt |
| `POST /ujian-saya/{s}/kumpulkan` | submits (`submit_how = mahasiswa`); an attempt that has already ended is left as it is |
| `GET /api/sesi/{s}/keadaan[?halaman=<token>]` | JSON `{ menerima, sesi_selesai, pengerjaan: null \| { berjalan, sisa, tanpa_akhir, berlalu, diakhiri, tambahan, dikumpulkan, diambil_alih } }` — `menerima` is also true for a student with a reopening in force (§24); for a reopened attempt `diakhiri` and `tanpa_akhir` are false; `dikumpulkan` is true only when the student submitted (`submit_how = mahasiswa`), not when the time ended the attempt (since stage U6; the page then says "time is up"); `sisa` = seconds to the deadline; `tanpa_akhir` = lecturer-controlled without an end time (the page then shows `berlalu`, the seconds since the start) |
| `POST /api/sesi/{s}/jawaban` | one save (below) |
| `POST /api/sesi/{s}/peristiwa` | one integrity event reported by the exam page, as JSON (§23 "Integrity events") |

**Autosave request.** `POST /api/sesi/{s}/jawaban`, `Content-Type: application/json`, header `X-CSRF-TOKEN`:

```json
{ "halaman": "<page_token>", "soal": 123, "nilai": …, "ragu": false, "n": 7 }
```

`nilai` is `"benar"`, `"salah"` or `null` for `benar_salah`; an option id or `null` for `pilihan_ganda`; a string for `isian` (at most 200 characters) and `uraian` (at most 20,000). `n` is the save counter of that question, counted by the page from the stored value upwards.

| Answer | Meaning |
|---|---|
| `200 { ok, n, disimpan, sisa }` | committed to MySQL. `n` = the counter now stored, `disimpan` = `HH:MM:SS` Asia/Jakarta, `sisa` = seconds left. **A save with a counter not above the stored one changes nothing** and is answered the same way |
| `409 { error }` | never to be accepted, the page stops: `waktu_habis`, `dikumpulkan`, or `diambil_alih` (the page's token is no longer the attempt's) |
| `422 { error }` | this request is wrong (`bentuk`, `soal`, `nilai`); nothing stored |
| `404` | no attempt of this user in that session |
| `429` | more than 240 saves in a minute for one student and session; the page retries. The counter lives in Redis (`lokaujian:laju:simpan:…`); with Redis empty or unreachable every save is accepted |
| `403 { error: "seb_wajib" }` | from filter `seb` |

The order of the checks is: the attempt is this user's; the page still holds it; the time rule; the question belongs to this exam and the value is valid; write. The page shows *Tersimpan* only for a `200`. On a network error, a `5xx` or a `429` it keeps the answer and sends it again until it is accepted; unsent answers live in the page's memory only, never in `localStorage`.

### Safe Exam Browser

Since stage U4 filter `seb` is `App\Filters\SebUjian` and the rules are §23. (In stage U3 it was a stand-in that showed the banner with `disabled` and refused every student with `enabled`.)

### Audit

`App\Libraries\Audit` writes, in the transaction of the change, with `course_id` and for sessions `class_id`:

| `action` | When |
|---|---|
| `ujian.diterbitkan`, `ujian.ditarik`, `ujian.diarsipkan`, `ujian.dipulihkan`, `ujian.dihapus` | the exam's status changes |
| `sesi.dibuat`, `sesi.dijadwalkan`, `sesi.dibuka`, `sesi.ditutup`, `sesi.dimulai`, `sesi.akhir_ditetapkan`, `sesi.diakhiri`, `sesi.dihapus` | a person acts on a session |

A session that opens or closes by its schedule, and an attempt that the scheduler marks, write no audit row: nobody acted. Saving settings and reordering a draft are not audited.

## 23. LokaUjian — Safe Exam Browser per exam, and integrity events (stage U4, `SPEC-LOKAUJIAN.md` §9.1, §9.3)

LokaUjian's own. **A SEB configuration of LokaUjian belongs to one ujian/kuis** (the owner's decision of 2026-11-27), not to a course. From §8 LokaUjian takes, unchanged: the two header formulas and `Seb::periksa`, the settings (`Seb\Setelan`), the plist, SEB-JSON and Config Key (`Seb\Plist`), the encryption (`Seb\Brankas`), the `.seb` file form, the 30-second lease, the heartbeat `POST /api/seb/denyut` with `/js/seb.js`, `GET /seb/keluar`, and the meaning of `SEB_ENFORCEMENT`. The course-based store, panel, list and download of §8 have no route in LokaUjian; `App\Libraries\SumberSeb` gives the package LokaUjian's Redis connection and answers "none" to every question about courses.

### Tables (`lokaujian` schema, migration `2026-11-27-000003`)

```
seb_configs    (id, exam_id → exams ON DELETE CASCADE, version, config_enc MEDIUMBLOB, config_key CHAR(64),
                created_by, created_at, retired_at NULL)            UNIQUE(exam_id, version)
seb_exam_keys  (id, seb_config_id → seb_configs, exam_key CHAR(64), created_by, created_at)
                                                                    UNIQUE(seb_config_id, exam_key)
```

As §8 with `exam_id` in place of `course_id`: at most one row per exam with `retired_at IS NULL`, the current one; rotation retires it and inserts the next `version` with a new `examKeySalt`, and every key registered for the old row stops matching at once. `seb_exam_keys` has the name and shape of §8 on purpose: `Seb::periksa` reads the registered keys from it.

- Settings are those of §8 with `startURL` = `APP_URL/ujian/<exam id>/masuk` and `quitURL` = `APP_URL/seb/keluar`. The file is `LokaUjian-<course code>-<exam id>.seb`.
- A configuration survives withdrawing the exam to `draf` and publishing it again; it is deleted with the exam (only an exam without attempts can be deleted).
- At most 20 Browser Exam Keys per configuration. A key is valid for the file of that exam only.

### Which configuration counts

Filter `seb` (`App\Filters\SebUjian`, always after `masuk`) applies to a `mahasiswa` only; staff are never checked and the User-Agent is never read.

| Request | Candidates given to `Seb::periksa` |
|---|---|
| a path that carries a session, `/ujian-saya/{s}/…` and `/api/sesi/{s}/…` | **only the current configuration of that session's exam** |
| any other path behind the filter: `POST /api/seb/denyut`, `GET /gambar/<kunci>` | the current configurations of every exam among the student's sessions (§22: sessions of their classes, and sessions that hold their own attempt) |

- SEB opened with the file of exam A is refused on exam B with reason `kunci_konfigurasi`, even when both are valid exams of the same class.
- An exam without a configuration → `tanpa_konfigurasi`; with a configuration but no matching registered key → `kunci_peramban`. Nobody can start such an exam while enforcement is on.
- A refusal is `403`: JSON `{ "error": "seb_wajib" }` under `/api/`, otherwise the page `seb_wajib` of the app (it speaks of the file of the exam) with `data-seb-wajib="<reason>"`.
- **Behind the filter:** every student route of §22, the heartbeat, and — for a mahasiswa — `GET /gambar/<kunci>`. **Not behind it:** `GET /beranda`, `GET /ujian-saya/{s}/seb`, `GET /ujian/{id}/masuk`, the account routes of §4 and the public SEB pages.
- Lease keys are `lokaujian:seb:sewa:…` and the rate limit of `seb_rejected` is `lokaujian:laju:seb:<user id>`, both in Redis DB `3`.

### Routes

| Route | Who | Does |
|---|---|---|
| `GET /mata-kuliah/{m}/ujian/{id}/seb` | whoever manages course `m` (§20) | the panel: state, the start address, the registered keys, how to read a Browser Exam Key. Never shows the quit password |
| `POST /mata-kuliah/{m}/ujian/{id}/seb` | same | field `sandi_keluar` (12–200 characters): create, or rotate. **`409` while the exam is running** — a session of it accepts starts, or an attempt is in progress — and nothing changes |
| `POST /mata-kuliah/{m}/ujian/{id}/seb/kunci` | same | field `kunci`: Browser Exam Keys, one per line, replacing the list; allowed while the exam runs |
| `GET /mata-kuliah/{m}/ujian/{id}/seb/unduh` | same | the current `.seb` file; `404` when there is none |
| `GET /ujian-saya/{s}/seb` | mahasiswa who sees session `s` (§22); `masuk:mahasiswa`, **not** behind `seb` | the same file, for download in an ordinary browser from the home list. A session of another class is `404` |
| `GET /ujian/{id}/masuk` | any session; not behind `seb` | the `startURL`: redirects a student to `/ujian-saya/<their session of that exam>`, everybody else and every unknown id to `/beranda`. Shows nothing |
| `GET /seb` | public, `noindex` | instructions; names the state of enforcement; **lists no exam and links to no file** |
| `GET /seb/periksa` | public, `noindex` | whether each of the two headers arrived on this request (`data-seb-periksa` = `ada_header` or `tanpa_header`); matches them against nothing |
| `GET /seb/keluar` | public | the `quitURL` (the shared controller of §8) |
| `POST /api/seb/denyut` | mahasiswa, behind `seb` | heartbeat, `{ "ok": true, "sewa": 30 }` |
| `GET /sesi/{id}/peristiwa` | whoever may run the session (§22) | the integrity events of that session, newest first, at most 500: time, student, kind, detail. Its CSV export is `POST /sesi/{id}/csv` with `bentuk=peristiwa` (§24) |

- The student's home lists, next to each exam not yet finished, the link to its file — or "not available yet" when the exam has no configuration and enforcement is on.
- The exam page and the session page show one of three states: no configuration; a configuration without a registered key; ready (`data-seb-ringkas` = `tanpa`, `tanpa_kunci`, `siap`).

### Integrity events

`integrity_events.kind`, each with `user_id`, `session_id`, `attempt_id` (when the student has one), IP address and user agent:

| `kind` | Written by | `detail` |
|---|---|---|
| `seb_terminated` | filter `seb`: the refused request still held a lease (always recorded; the lease is deleted) | `{ alasan, jalur }` |
| `seb_rejected` | filter `seb`: any other refusal, at most one per user per minute | `{ alasan, jalur }` |
| `paste_blocked` | the exam page (since U3) | `{ jalur }`, one of `paste`, `keyboard`, `shift_insert`, `drop`, `middle_click`, `context_menu`, `copy`, `cut` |
| `focus_lost` | the exam page, when focus or visibility returns | `{ durasi }` seconds, 0–86,400 |
| `display_changed` | the exam page, when the screen size or the number of displays differs from before | `{ lebar, tinggi, layar }` — `layar` is `screen.isExtended` or `null` |
| `reconnected` | the exam page, when a request succeeds more than 60 seconds after the last one that did | `{ detik }`, 60–86,400 |
| `page_taken_over` | the save endpoint (since U3) | `{ halaman }`, once per page that was taken over |

The page reports through `POST /api/sesi/{s}/peristiwa` with JSON `{ "jenis": <kind>, …the fields of detail }`. Only the four kinds the page owns are accepted, every value is checked, and nothing else from the request is stored; any other `jenis` → `422`. At most 60 events a minute per student and session (`429`). A user with `paste_allowed` (§3) may paste, and no `paste_blocked` is recorded for them. Events report; they stop nothing.

### Audit

`seb.dibuat`, `seb.dirotasi` (`{ versi }`), `seb.kunci` (`{ versi, jumlah }`), with `target_tipe = ujian`, the exam id and the course id — never a key or a password.

## 24. LokaUjian — lecturer control, scoring, release and export (stage U5, `SPEC-LOKAUJIAN.md` §7.3, §10, §11, §12, §13)

LokaUjian's own; no other component reads these tables or calls these routes. Stage U5 added no environment variable; stage U6 added `JUDGE_QUEUE_REDIS_URL` (§10) for the judge queue warning below.

### Tables (`lokaujian` schema, migration `2026-11-27-000004`)

```
attempts     + score DECIMAL(8,2) NULL, scored_at NULL, reopen_until NULL, reopened_minutes DEFAULT 0
sessions     + release_level 'nilai'|'nilai_dan_kunci' NULL, released_at NULL, released_by NULL
time_grants  (id, session_id → sessions ON DELETE CASCADE, user_id, kind 'tambahan'|'buka_ulang', minutes,
              reason NULL, until_at NULL, created_by, created_at)
```

- `time_grants` is the record of every grant; it is only inserted. Its rows go with a session that is deleted, which is possible only while the session has no attempt (§22).
- Presence for the live view is **not** in MySQL: Redis key `lokaujian:hadir:<session id>:<user id>` = `tunggu|<unix time>` or `kerja|<unix time>`, written by `GET /api/sesi/{s}/keadaan` and by every accepted save. Nothing decides anything from it; with Redis empty the live view says "unknown" until the next request of the student's page.

### Scoring (`App\Libraries\Nilai`)

- `benar_salah` and `pilihan_ganda`: full points for the correct answer, 0 otherwise, 0 without an answer. `isian` and `uraian` have no score in the app.
- `attempts.score` is the **objective score**. It is written when the attempt ends — in the transaction of *Kumpulkan*, or by the pass of §21 — and is always computed in full from the answers and the frozen copy, by one statement. The points available (`SUM(points)` of the automatically scored questions) are never stored.
- A running attempt has `score = NULL`; reopening an attempt clears its score until it ends again.
- There is no total, no percentage and no pass mark.

### Extra time and reopening (`App\Libraries\Kendali`), for whoever may run the session (§22)

The participants of a session are the `AKTIF` students of its class and every owner of an attempt in it; a user id outside that set is refused (`asing`).

| Route | Fields | Does |
|---|---|---|
| `POST /sesi/{id}/tambah-waktu` | `mahasiswa[]` (user ids), `menit` 1–240, `yakin` | adds the minutes for every listed participant. With an attempt in progress: `extra_minutes += menit` (and `reopen_until += menit` while a reopening is in force). Without an attempt: the grant waits in `time_grants` and becomes the attempt's `extra_minutes` when the student starts. **One participant who does not qualify refuses the whole request**: an attempt that has ended, or no attempt in a session that no longer accepts starts (`sudah_berakhir`) |
| `POST /sesi/{id}/buka-ulang` | `mahasiswa` (one user id), `menit` 1–600, `alasan` 1–500 characters, `yakin` | for an attempt that has ended: the **same** attempt runs again with every answer and the same order — `submitted_at`, `submit_how` and `score` are cleared, `reopen_until = now + menit`, `reopened_minutes += menit`. For a participant without an attempt in a session that no longer accepts starts: the grant is stored with `until_at = now + menit`; the student may then start, and the new attempt gets `reopen_until` = that time. Refused: an attempt still in progress (`masih_berjalan`); no attempt while the session still accepts starts (`masih_bisa_mulai`); **the class is released at `nilai_dan_kunci`** (`dirilis`) |

- **Two steps.** Without `yakin=1` the request is only checked and answered `200` with a page that names the students and the minutes (and the reason), with nothing changed; the same fields with `yakin=1` apply it. A refusal redirects to the session page with `pesan=g_<reason>` and changes nothing.
- Grants only add; no route takes one back. The session itself does not change for anybody else.
- Both work only while the exam is `terbit`.

### Live view

`GET /sesi/{id}/langsung`, for whoever may run the session; the session page asks it every 5 seconds (`/js/langsung.js`) and copies the texts into its table without reloading. JSON:

```
{ kini: "HH:MM:SS", keadaan, akhir: "HH:MM:SS"|null, penjadwal: bool, usai: bool, judge: { antre, sibuk }, judge_teks,
  ringkas: { peserta, hadir, mengerjakan, terputus, selesai }, ringkas_teks, hadir_diketahui: bool,
  baris: [ { id, nomor_induk, nama, aktif, status, tersambung, sejak, cara, terjawab, total, simpan, sisa,
             tambahan, buka_ulang, peristiwa, teks: { status, terjawab, simpan, sisa, tambahan, peristiwa } } ] }
```

- One row per participant, ordered by nomor induk. `status` is `belum_hadir`, `menunggu` (no attempt, seen within 30 seconds), `mengerjakan` or `selesai` (`cara` = `mahasiswa`, `waktu_habis`, `diakhiri_dosen`). For `mengerjakan`: `tersambung` is true when the student's page was seen within 30 seconds, false otherwise (`sejak` = `HH:MM` last seen, or null), and null when Redis cannot be read; `sisa` = seconds to the deadline, null without an end time. `aktif` is false for the owner of an attempt who is no longer `AKTIF` in the class. `teks` holds the same values as sentences in the requester's language.
- Times are Asia/Jakarta. **No answer and no score is in this answer or on the session page.**
- When the state of the session or the list of participants differs from the page, the page shows a notice with a reload link; it never reloads by itself.

### Judge queue warning (stage U6, `SPEC-LOKAUJIAN.md` §14)

The session page and the live view carry one more thing: whether LokaKode's judge has jobs waiting (`App\Libraries\AntreanJudge`, reading §6 through `JUDGE_QUEUE_REDIS_URL`).

- `GET /sesi/{id}/langsung` gains `judge: { antre: <jobs waiting now in both queues, or null when that Redis cannot be read>, sibuk: <bool> }` and `judge_teks` (the sentence in the requester's language). `sibuk` is true while `antre > 0` and for 60 seconds afterwards — remembered in LokaUjian's own Redis as `lokaujian:judge:antre` — so the notice does not flicker between two polls.
- The session page shows the sentence in an element `data-judge="sibuk|lengang"`, hidden while `lengang`; the live script shows and hides it.
- It is a notice only: nothing is refused or delayed because of it, no student page carries it, and when Redis cannot be read it stays hidden.

### Correction (`App\Libraries\Koreksi`), for whoever manages the course (§20)

| Route | Does |
|---|---|
| `GET /mata-kuliah/{m}/ujian/{id}/koreksi` | every question of the frozen copy of a `terbit` or `arsip` exam **with its key**, and one form per question. A `draf` is `404` |
| `POST /mata-kuliah/{m}/ujian/{id}/koreksi/{question id}` | fields `poin` (0.25–100 in steps of 0.25; a comma is accepted) and `kunci` (`benar`/`salah` for `benar_salah`; an option id of that question for `pilihan_ganda`; must be empty for `isian` and `uraian`). An empty field means "unchanged". Redirects with `pesan=dikoreksi&p=<attempts rescored>&b=<scores that changed>`, or `pesan=g_poin`, `g_kunci`, `g_sama` (nothing differs) with nothing changed |

- Only key and points change; text, options and order never do. The bank's own question is not touched. Allowed from publication on, also while attempts are running.
- In one transaction: the question is changed, **every submitted attempt of the exam is rescored in full**, and `soal.dikoreksi` is written. A student whose class is released sees the new score at once.

### Release of results, for whoever manages the course

| Route | Does |
|---|---|
| `POST /sesi/{id}/rilis` | field `tingkat` = `nilai` or `nilai_dan_kunci`: releases the results of **that class**. Only when the session is **over** — it accepts no start by its times (a `per_mahasiswa` session opened "until closed" is not over) and no attempt of it is in progress — else `g_belum_usai`. `nilai_dan_kunci` while another class of the same exam is not over answers `200` with a warning that names those classes, nothing changed; the same request with `yakin=1` releases |
| `POST /sesi/{id}/rilis/tarik` | withdraws the release |

Both answer `404` to a pengajar, as `/jadwal` does.

| Level | The student sees |
|---|---|
| none (default) | the receipt only |
| `nilai` | on `/beranda` and on the receipt: the objective score out of the objective points, and the sentence that short and long answers are marked by the lecturer outside the app |
| `nilai_dan_kunci` | that, and `GET /ujian-saya/{s}/tinjau` — **behind `seb`, with the configuration of that exam** (§23): each question in the student's own order, the student's own answer, and for automatically scored questions the correct answer. `/beranda` then keeps the link to the exam's `.seb` file. Without that release, or while the attempt runs, the route redirects to the receipt |

### CSV

`POST /sesi/{id}/csv` (one session; `bentuk` = `panjang`, `lebar` or `peristiwa`) for whoever may run it, and `POST /ujian/{exam id}/csv` (`panjang` or `lebar`) for **all sessions of that exam the requester may run** — a pengajar gets their own classes only; an exam with no such session is `404`. Field `pemisah`: `titik_koma` (default) or `koma`.

- `Content-Type: text/csv; charset=utf-8`, `Cache-Control: no-store`, `Content-Disposition: attachment; filename="lokaujian-<course code>-ujian<exam id>-<class name | semua-kelas>-<YYYYMMDD>-<bentuk>.csv"` (date in Asia/Jakarta; names reduced to letters, digits and `-`).
- **Form** (`App\Libraries\Csv`): UTF-8 with BOM; every record ends with CRLF; a cell is quoted when it holds the separator, a quote, a line break or outer white space, quotes doubled; a line break inside an answer stays LF inside its quoted cell. **A text cell that begins with `=`, `+`, `-`, `@`, tab or CR gets a leading apostrophe.** Numbers written by the app are plain, with the decimal sign that belongs to the separator: a comma with `;`, a point with `,`. Times are `YYYY-MM-DD HH:MM:SS` in Asia/Jakarta. Headers and fixed words are in the requester's language.
- **Long** — one row per question for every participant **with an attempt**: class, nomor induk, name, question number (exam order), question number as that student saw it, frozen question id, group number, type, question text (plain, first 200 characters), answer, key, correct (`1`/`0`; empty for `isian` and `uraian`), maximum points, points (empty for `isian` and `uraian`), time of the last save. **It contains every key.**
- **Wide** — one row per participant, those who never started included: class, nomor induk, name, status (not started / working / finished; with "no longer in this class" for the owner of an attempt who left it), started, submitted, how it was submitted, extra minutes, reopening minutes, questions answered, objective score (empty while the attempt runs), objective points available, points to be marked by hand, number of integrity events, then one column per question in exam order holding the answer.
- A `pilihan_ganda` answer is the option's letter **in exam order** and its plain text, or `[gambar: <alternative text>]` for an option that is only a picture; `benar_salah` is *Benar* / *Salah*; text answers are complete.
- **Events** — time, class, nomor induk, name, kind, detail (`key: value; …`), oldest first.
- An export may be taken while the session runs; the wide file's status column then says who is still working.

### Audit page and audit actions

`GET /audit` (`masuk:superadmin`): `audit_log`, newest first, 50 rows a page (`hal`), filtered by `aksi` (exact action), `matkul` (course id), `pelaku` (nomor induk), `dari` / `sampai` (dates in Asia/Jakarta). It only reads; no route of any method changes or deletes a row.

| `action` | When | `detail` |
|---|---|---|
| `waktu.ditambah` | extra time, one row per student (`target_tipe = sesi`) | `{ ujian, mahasiswa, menit, sudah_mulai }` |
| `pengerjaan.dibuka_ulang` | reopening (`target_tipe = sesi`) | `{ ujian, mahasiswa, menit, alasan, sudah_mulai }` |
| `soal.dikoreksi` | key or points corrected (`target_tipe = ujian`) | `{ soal (number), tipe, poin_lama, poin_baru, kunci_lama, kunci_baru, pengerjaan, nilai_berubah }` — the key as `benar`/`salah` or the option's letter; this is the only audit row that holds a key |
| `hasil.dirilis`, `hasil.ditarik` | release or withdrawal (`target_tipe = sesi`) | `{ tingkat, sebelumnya, kelas_belum_usai }` / `{ tingkat }` |
| `csv.diekspor` | a CSV handed out (`target_tipe = ujian`; `class_id` only for one session) | `{ bentuk, sesi[], baris, pemisah, berkas }` |
| `data.diekspor` | own-data export (§14) | `{ terpotong }` |

## 25. LokaKelas — access and structure (stage K2, `SPEC-LOKAKELAS.md` §3, §4, §5)

LokaKelas's own; no other component reads these tables or calls these routes. Recorded here so that the tests against real containers have something to hold on to. Nothing here adds an environment variable.

Authentication is §4 with app name `lokakelas`, so a user without `app_access` for `lokakelas` gets `403` on every route below, whatever their classes.

### Who may do what

Scoped roles are derived on **every request** from the roster views (§18) and are cached nowhere:

| Scoped role | Derived from |
|---|---|
| Pengampu of a course | `roster_courses.owner_id` |
| Pengajar of a class | `roster_class_teachers` |
| Mahasiswa of a class | `roster_enrollments.status = 'AKTIF'`, and the class has `archived_at IS NULL`, and its academic year is `active` |

The rules live once, in `App\Policy\Akses`, as SQL conditions that `App\Libraries\Roster` puts into every roster query; no function fetches a course or a class by id alone. LokaKelas's own tables are never joined with the roster: `App\Libraries\Struktur` is given only ids that the controller has already read from the roster under those conditions.

- **Sees a class as staff:** superadmin; the pengampu of its course; a pengajar of that class. They also set its schedule.
- **Sees a class as its student:** the mahasiswa of that class by the rule above — the pertemuan with the dates of their class and the names of its pengajar, **never the list of students**.
- **Sees a course in an academic year:** superadmin; its pengampu; a dosen who is pengajar of one of its classes **in that year**.
- **Changes course-level content** (kind and title of a pertemuan, preparing, copying): superadmin and the pengampu. A pengajar of the course gets `403`.
- **Only the active academic year can be written.** In a year with status `archived` — a past year, and equally a new year that has not been activated yet, which the views cannot tell apart — and in an archived class, staff read and every change answers `403`. Content for a new year is therefore prepared after the superadmin has activated it.
- A dosen outside that scope, and a mahasiswa on a class that is not theirs, get `404` with the page *Halaman tidak ditemukan*; the answer for an id that does not exist is the same page, and the container logs `access.denied` with reason `outside_scope_or_missing`. A mahasiswa on a staff route gets `403` from the filter. A refusal changes no row.

### Tables (`lokakelas` schema, migration `2026-11-30-000001`)

`course_id`, `academic_year_id` and `class_id` are roster ids and user ids are `users.id` of §3: plain columns, no foreign key across schemas. No column holds a copy of roster content.

```
matkul_tahun     (course_id, academic_year_id, asal_academic_year_id NULL, disiapkan_oleh, disiapkan_pada)
                 PK(course_id, academic_year_id)
pertemuan        (id PK, course_id, academic_year_id, nomor TINYINT 1–16,
                  jenis ENUM('BIASA','UTS','UAS'), judul VARCHAR(190), diubah_oleh, diubah_pada)
                 UNIQUE(course_id, academic_year_id, nomor); FK(course_id, academic_year_id) -> matkul_tahun
jadwal_pertemuan (id PK, pertemuan_id FK -> pertemuan, class_id, mulai DATETIME NULL, selesai DATETIME NULL,
                  ruang VARCHAR(60), diubah_oleh, diubah_pada)
                 UNIQUE(pertemuan_id, class_id); CHECK(selesai > mulai)
log_audit        (id PK, pelaku_id, aksi, target_tipe, target_id, course_id, academic_year_id, class_id,
                  sebelum JSON, sesudah JSON, ip, user_agent, dibuat_pada)
```

- **Course-level content belongs to a course in one academic year**: its key is `course_id` + `academic_year_id` (the owner's decision of 2026-11-29 and 2026-11-30). A course is the same roster row every year, so without the year its content would be shared by all years. Every later course-level table (materi, tugas) carries the same two columns; class-level rows carry `class_id`.
- A row of `matkul_tahun` exists from the moment the course is prepared for that year; without it the course is *belum disiapkan* there and has no pertemuan. `asal_academic_year_id` is the year of the last copy, `NULL` when it was started empty.
- The 16 pertemuan are fixed: none is added or removed and their order is their number. Started empty, pertemuan 8 is `UTS`, 16 is `UAS`, the others `BIASA`, all titles empty.
- Times are UTC. A schedule that is cleared keeps its row with `mulai` and `selesai` `NULL`.
- `log_audit` is append-only and written in the same transaction as the change; no route changes or deletes a row.

### Routes

| Route | Who | Does |
|---|---|---|
| `GET /beranda` | any session | staff: the courses and classes they see in the active academic year, each course marked prepared or not; mahasiswa: the classes in which they are mahasiswa by the rule above |
| `GET /kelas/{k}` | staff who see class `k`; the mahasiswa of class `k` | staff: the pertemuan with this class's schedule and the `AKTIF` students (nomor induk, name); mahasiswa: the pertemuan with the dates of their class |
| `POST /kelas/{k}/jadwal/{n}` | staff who see class `k` | fields `tanggal` (`YYYY-MM-DD`), `mulai`, `selesai` (`HH:MM`, all Asia/Jakarta) and `ruang` (at most 60 characters) of pertemuan number `n`; all three time fields empty clears the schedule; `303` to `/kelas/{k}`, `422` with the page for a bad value |
| `GET /mata-kuliah/{m}/{t}` | staff who see course `m` in academic year `t` | the 16 pertemuan, and the classes of that course and year that they see |
| `POST /mata-kuliah/{m}/{t}/siapkan` | superadmin, pengampu | starts empty: the row of `matkul_tahun` and 16 pertemuan; a second call changes nothing |
| `POST /mata-kuliah/{m}/{t}/pertemuan/{n}` | superadmin, pengampu | fields `jenis`, `judul` (at most 190 characters) of pertemuan number `n` |
| `GET /mata-kuliah/{m}/{t}/salin` | superadmin, pengampu | choice of the source year (`?dari=`) and a preview of what would be copied; changes nothing |
| `POST /mata-kuliah/{m}/{t}/salin` | superadmin, pengampu | field `dari`: copies from that year |
| `GET /audit` | superadmin | the audit log, newest first, 50 per page, filter `aksi` |

- `{n}` is the **number** of the pertemuan (1–16) inside that course-year or class, not a row id, so no pertemuan of another course can be put into an address; another number is `404`.
- Names and nomor induk come from `user_directory` at the moment of the request.
- Every page is `noindex, nofollow` and carries `Cache-Control: no-store`.

### Copy from an earlier academic year (`App\Libraries\Struktur::salin`)

- **Who:** superadmin and the pengampu of the course, into the active year only.
- **From:** the **same course** in an academic year whose `starts_on` is earlier than the target's and in which the course was prepared. The page offers the most recent one first. Another course can never be a source.
- **When:** only while the target holds no materi and no tugas (`Struktur::punyaIsi`), so that a copy can never duplicate content. Since K3 that is: no row of `materi` for that course and year, at course or class level, in any status (`ARSIP` included); since K4 also no row of `tugas`. Until then the copy can be repeated: on a target that was already prepared it **replaces** kind and title of the 16 pertemuan and puts the old values into the audit row.
- **Copied:** number, kind and title of the pertemuan (K2), and **since K3 course-level materi** (`Materi::salinTingkatMatkul`, in the same transaction): every course-level materi of the source that is not `ARSIP`, with title, kind, link or text, attached to the pertemuan of the same number; it arrives as `DRAF` without a publish time, created by whoever copies; a `BERKAS` materi gets one version, number 1, pointing at **the same `dokumen` row** as the source's current version — no file and no `dokumen` row is duplicated. Older versions and the access trail are not copied. **To be added by K4, in the same function and transaction:** course-level tugas (`DRAF`, without dates).
- **Copied since K4: course-level tugas** (`Tugas::salinTingkatMatkul`, same transaction): every course-level tugas of the source that is not `ARSIP`, with title, instructions, form, accepted types, number of files, scale and late policy, attached to the pertemuan of the same number; it arrives as `DRAF`, created by whoever copies, **without a row in `tugas_kelas`** — no opening time, deadline or release for any class (owner's decision of 2026-12-03).
- **Never copied:** schedules and any date (deadlines included), class-level content, archived materi and tugas, kiriman, marks, groups, extensions, attendance, announcements, access trails.
- The source is only read; the copy is new rows, so a later change of the target does not reach the source.
- **Not provable in production yet:** the production roster holds one academic year. Until there is a second, `tests/Struktur/SalinTest.php` (§12) is the proof.

### Audit actions

`matkul.disiapkan` (`sesudah`: `cara`, `pertemuan`), `matkul.disalin` (`sebelum`: former source year and the 16 former kinds and titles, or `NULL` for a new target; `sesudah`: `asal`, the 16 copied, — since K3 — `materi`, the list of copied materi with `judul`, `jenis`, `pertemuan`, and — since K4 — `tugas`, the list of copied tugas with `judul`, `bentuk`, `pertemuan`), `pertemuan.diubah` and `jadwal.diubah` (`sebelum` and `sesudah` with the number of the pertemuan). A request that changes nothing writes no row.

## 26. LokaKelas — materi and files (stage K3, `SPEC-LOKAKELAS.md` §6, §11)

LokaKelas's own; no other component reads these tables or calls these routes. Nothing here adds an environment variable. Authentication and scope are those of §25: a class or a course-year is first read from the roster under `App\Policy\Akses`, and every query on the tables below is bound to the ids that passed.

### Tables (`lokakelas` schema, migration `2026-12-01-000001`)

```
dokumen       (id PK, kunci CHAR(32) UNIQUE, byte, sha256 CHAR(64), nama_asli VARCHAR(255),
               tipe ENUM('pdf','pptx','docx','xlsx','zip','jpeg','png','webp'),
               course_id, academic_year_id, class_id NULL, diunggah_oleh, diunggah_pada)
materi        (id PK, course_id, academic_year_id, class_id NULL, pertemuan_id NULL FK -> pertemuan,
               jenis ENUM('BERKAS','TAUTAN','TEKS'), judul VARCHAR(190), tautan VARCHAR(2000) NULL, teks MEDIUMTEXT NULL,
               status ENUM('DRAF','TERBIT','ARSIP'), terbit_pada DATETIME NULL,
               dibuat_oleh, dibuat_pada, diubah_oleh, diubah_pada)
               FK(course_id, academic_year_id) -> matkul_tahun; CHECK(status <> 'TERBIT' OR terbit_pada IS NOT NULL)
materi_versi  (id PK, materi_id FK -> materi, versi, dokumen_id FK -> dokumen, dibuat_oleh, dibuat_pada)
               UNIQUE(materi_id, versi)
akses_materi  (materi_id FK -> materi, user_id, class_id, pertama_dibuka, terakhir_dibuka)
               PK(materi_id, user_id)
```

- **`dokumen` is one file of the volume** (§9 "File volume"): `kunci` is its name there, `byte` and `sha256` are those of the stored file — the three columns `infra/uji-restore.sh` reads (§11). `nama_asli` is the upload's name **as text only** (directory parts and control characters removed, at most 200 characters); it never becomes a path. `tipe` is the type decided from the content. A row is never changed or deleted. The file is stored first and the row is committed with its materi afterwards; when that commit fails the file stays without a row (files are never deleted) and the container logs `berkas.yatim`.
- **Level:** `class_id IS NULL` = course level, for every class of that course in that year; otherwise the materi of that one class. **Place:** `pertemuan_id` = a pertemuan of the same course-year, or `NULL` = general.
- **Status.** A new materi is `DRAF`. *Scheduled* is `TERBIT` with `terbit_pada` in the future; there is no fourth status and no background job (§25, `SPEC-LOKAKELAS.md` §2). Times are UTC.
- **What a student sees is one SQL condition**, `App\Libraries\Materi::TERLIHAT`: `status = 'TERBIT' AND terbit_pada <= UTC_TIMESTAMP()` — MySQL's clock, on every request. It is part of every query that serves a mahasiswa: the class page, the materi page, the file and the link. A draft, an archived materi and a scheduled one before its time are therefore not found, and are answered like an id that does not exist.
- **Versions.** Replacing the file adds a row to `materi_versi` with the next number; no row is removed. Students are served the highest number only, from the moment it is committed — also for a materi that is already published. `TAUTAN` and `TEKS` have no versions; their earlier value is in the audit row of the change.
- **Access trail.** One row per materi and student, written only for a mahasiswa of the class, when the app answers them the file, redirects them to the link, or shows them the text page. `pertama_dibuka` is never overwritten. `class_id` is the class through which they asked. Opening the class page, or the page of a file or link materi, is not an opening. Staff are never recorded. "X of Y" counts, among the students who are `AKTIF` in the class **now**, those with a row.
- No endpoint deletes a row of any of these tables. Removing a materi from view sets `ARSIP`.

### Files in and out

- **Accepted, by content** (`App\Libraries\Berkas\Jenis`; `finfo` and the file's own header must agree; the name and the browser's MIME type are never read): PDF; PPTX, DOCX, XLSX (a ZIP container with `[Content_Types].xml` and the main part of that kind — looked up in the container's directory, nothing is extracted); ZIP; JPEG, PNG, WebP. **Refused**, each with its own sentence and without a row: an empty file; old Office files (`.ppt`, `.doc`, `.xls`); Office files with macros (a `vbaProject.bin` part or a `macroEnabled` content type); GIF; and everything else — executables, HTML, SVG. A ZIP is the way to hand out a file of another kind.
- **Pictures are never stored as uploaded** (`App\Libraries\Berkas\Gambar`, a third copy of the pipeline of §16 and §20, kept inside LokaKelas so that the images of the Portal and LokaUjian do not change): decoded and written anew in the same format at the **original pixel size** (at most 30,000,000 pixels; JPEG and WebP quality 90, EXIF orientation applied first), so metadata and anything appended to the file are gone. The `dokumen` row describes the file that was written, not the upload. Other types are stored byte for byte.
- **Limit:** 50 MB per file (§10 "Upload limits"). One file per request. At most 60 uploads per user per 10 minutes (Redis DB `4`, key `unggah:<user id>`; `429`); when Redis cannot be reached the upload is allowed and the failure is logged.
- **The only way out** is `App\Controllers\Materi`, through the materi, after the scope and — for a mahasiswa — the visibility were read in the query on that request. **No route takes the id or the key of a dokumen.** The answer carries the `Content-Type` of the stored `tipe`, `X-Content-Type-Options: nosniff`, `Cache-Control: private, no-store`, and `Content-Disposition: attachment` for every type **except PDF and the three picture types, which are `inline`**. The download name is the stem of `nama_asli` with the extension of the stored `tipe` — a PDF uploaded as `catatan.html` is answered as `catatan.pdf`. A row whose file is missing is the same `404`, with the log line `berkas.hilang`. Files are not embedded in a page: a PDF opens in its own tab (`SPEC-LOKAKELAS.md` §18 point 9); the shared security headers are unchanged.

### Links and text

- **A link** (`Materi::tautanSah`) is accepted only when its scheme is exactly `https`, it has a host, carries no user name or password, holds no space, control character, quote or angle bracket, and is at most 2000 characters. `javascript:`, `data:`, `http:` and every other scheme are refused. It is stored as typed. A student's page never holds the address itself: the anchor is `/kelas/{k}/materi/{id}/buka` with `target="_blank" rel="noopener noreferrer"`, which records the opening and answers `303` to the stored address — after checking it again. Staff pages show the address, with the same `target` and `rel`.
- **Text** is Markdown of at most 20,000 characters, rendered by `App\Libraries\Markdown` (`league/commonmark`, as LokaUjian): raw HTML is shown as text, unsafe links lose their address, every link opens in a new tab with `noopener noreferrer`. The CSP is unchanged; pictures from other hosts do not load. Text direction follows the content (`dir="auto"`).

### Who may do what

- **Sees** a course-level materi: staff who see that course-year; staff who see one of its classes; and — only when visible — the mahasiswa of its classes. **Sees** a class-level materi: staff who see that class and, when visible, its mahasiswa. Nobody else: a materi, file, link or version of another class or another course is `404`, the same page as for an id that does not exist, through any address.
- **Changes** (create, edit, new version, status, schedule) a course-level materi: superadmin and the pengampu; a pengajar gets `403`. A class-level materi: staff who see that class. Both only in the active academic year, and a class-level materi only in a class that is not archived; otherwise `403`.
- **A version by number** and **the access trail**: staff only.

### Routes

`{k}` class, `{m}/{t}` course and academic year, `{id}` materi, `{v}` the **number** of a version inside that materi. `{id}` is always read bound to the class or course-year in front of it.

| Route | Who | Does |
|---|---|---|
| `GET /kelas/{k}` | as §25 | also the materi: staff see all of the course and of this class with status and "X of Y"; a mahasiswa sees the visible ones under their pertemuan, and the general ones |
| `GET /mata-kuliah/{m}/{t}` | as §25 | also the course-level materi |
| `GET …/materi/baru` under `/kelas/{k}` and `/mata-kuliah/{m}/{t}` | who may change at that level | the form; `?jenis=BERKAS|TAUTAN|TEKS`, `?pertemuan=1–16` |
| `POST …/materi` | the same | fields `jenis`, `judul` (1–190 characters), `pertemuan` (1–16 or empty = general), and `tautan`, `teks` or the file field `berkas`; creates a `DRAF`; `303` to the materi, `422`/`413`/`429` with the form |
| `GET /kelas/{k}/materi/{id}` | staff who see class `k`; its mahasiswa when the materi is visible | staff: content, versions, trail of this class, and the forms they may use; mahasiswa: the materi (a text is rendered and recorded as opened) |
| `GET /mata-kuliah/{m}/{t}/materi/{id}` | staff who see the course-year | the same for a course-level materi, with the trail per class they see |
| `POST …/materi/{id}` | who may change that materi | `judul`, `pertemuan`, and `tautan` or `teks`; the kind cannot be changed |
| `POST …/materi/{id}/versi` | the same, `BERKAS` only | file field `berkas`: a new version |
| `POST …/materi/{id}/status` | the same | field `tindakan`: `terbitkan` (a draft or a scheduled one, now), `jadwalkan` with `tanggal` (`YYYY-MM-DD`) and `jam` (`HH:MM`, Asia/Jakarta; must be in the future; a materi students already see must be pulled back first), `tarik` (published or scheduled → `DRAF`), `arsipkan`, `pulihkan` (`ARSIP` → `DRAF`); an action that does not apply is `422` |
| `GET …/materi/{id}/berkas` | as the materi page | the **newest** version; recorded for a mahasiswa |
| `GET …/materi/{id}/versi/{v}/berkas` | staff | that version |
| `GET /kelas/{k}/materi/{id}/buka` | as the materi page | `303` to the link; recorded for a mahasiswa |
| `GET /kelas/{k}/materi/{id}/jejak` | staff who see class `k` | "X of Y", who has not opened it, and first and last opening of who has |
| `GET /data-saya`, `POST /data-saya/unduh` | any session | §14 |

There is no route that deletes, and none for `PUT`, `PATCH` or `DELETE`.

### Audit actions

`materi.dibuat` (`sesudah`: `jenis`, `judul`, `tingkat`, `pertemuan`, `tautan`, `teks`), `materi.versi_diunggah` (written for the first file too; `sebelum`: the replaced version with `versi`, `nama`, `tipe`, `byte`, `sha256`, or `NULL`; `sesudah`: the new one), `materi.diubah` (`judul`, `pertemuan`, `tautan`, `teks` before and after), `materi.diterbitkan`, `materi.dijadwalkan`, `materi.jadwal_diubah`, `materi.ditarik`, `materi.diarsipkan`, `materi.dipulihkan` (each with `status` and `terbit_pada` before and after), and `data.diekspor`. Each row carries course, year and — for a class-level materi — class, and is written in the transaction of the change. A request that changes nothing writes no row. Opening a file is not an audit action; it is the access trail.

## 27. LokaKelas — tugas, kiriman and marks (stage K4, `SPEC-LOKAKELAS.md` §7, §12)

This section describes individual tugas (`tugas.mode = 'INDIVIDU'`). Group tugas (`KELOMPOK`, `SPEC-LOKAKELAS.md` §8) use the same tables and routes with the additions of §29; where §29 says nothing, this section holds for them too. K6 is presensi. Scope is §25: the class or course-year in the address is read from the roster first, every row of the tables below is read bound to it, and what is out of scope is answered like what does not exist.

### Tables (`lokakelas` schema, migration `2026-12-03-000001`)

| Table | Holds |
|---|---|
| `tugas` | `course_id, academic_year_id` (FK to `matkul_tahun`), `class_id` (`NULL` = course level), `pertemuan_id` (`NULL` = general), `judul` (1–190), `petunjuk` (Markdown as §26, at most 20,000 characters; a tugas has no attachment of its own), `mode`, `bentuk` (`BERKAS`, `TEKS`, `KEDUANYA`), `tipe_boleh` (a subset of the eight types of §26: `pdf, pptx, docx, xlsx, zip, jpeg, png, webp`), `maks_berkas` (1–5), `skor_maks` (integer 1–1000, default 100), `terima_terlambat`, `status` (`DRAF`, `TERBIT`, `ARSIP`), who and when |
| `tugas_kelas` | per tugas per class (PK): `buka_pada`, `tenggat` (both or neither; `tenggat > buka_pada`), `batas_akhir` (`NULL` or later than `tenggat`), `dirilis_pada`, `dirilis_oleh`. A class-level tugas has at most the one row of its class |
| `perpanjangan` | `tugas_id, class_id, user_id, tenggat, alasan` (1–500), who and when. Rows are only added; **the newest row of a student counts** |
| `kiriman` | one row per **version**: `tugas_id, user_id, versi` (unique together, counted from 1), `class_id` (the student's class at that moment), `teks`, `tautan`, `terlambat`, `tenggat_berlaku` (the deadline that applied to this student at that moment), `dikirim_pada`. Never updated, never deleted |
| `kiriman_berkas` | `kiriman_id, urutan` (1–5) → `dokumen` (§26) |
| `nilai` | per tugas per student (PK): `class_id` (the class in which the mark was given), `skor` (0 to `skor_maks`, at most 2 decimals), `umpan_balik` (plain text, at most 5,000 characters), `dokumen_id` (one feedback file or `NULL`), `versi_dinilai` (newest version when the mark was given; `NULL` = marked without a kiriman), who and when |

All times are UTC and come from MySQL (`UTC_TIMESTAMP()`); forms take and show Asia/Jakarta. The browser's clock is used nowhere, and no request field carries a time of hand-in.

### When a mahasiswa sees a tugas (`App\Libraries\Tugas::TERLIHAT`, in the query)

`status = 'TERBIT'` **and** the row of `tugas_kelas` for the student's class has `buka_pada` at or before now. A course-level tugas therefore opens class by class: until the pengajar or pengampu gave a class its opening time and deadline, it does not exist for that class's students (owner's decision of 2026-12-03). Before the opening time, in `DRAF` and in `ARSIP` the tugas and the student's own kiriman of it are answered `404` on every student route; the kiriman stay in `/data-saya`.

### The acceptance rule (`App\Libraries\Tugas::keadaan`, the only place that decides)

For one student, with *now* from MySQL:

- **effective deadline** = the newest `perpanjangan.tenggat` of that student when it is later than the class's `tenggat`, otherwise the class's `tenggat`;
- **cut-off** = `batas_akhir`, only when the tugas has `terima_terlambat` and it is later than the effective deadline.

| Now | State | A hand-in |
|---|---|---|
| not visible (above) | `tutup` | `404` |
| before the effective deadline | `tepat` | accepted, `terlambat = 0` |
| from the effective deadline until the cut-off | `terlambat` | accepted, `terlambat = 1`, shown as *Terlambat* to student and staff |
| otherwise | `lewat` | `422`, nothing written |

The rule is asked before any file is stored and again inside the transaction that writes the kiriman. An extension may be given after the deadline passed; it must be later than the class's deadline (`422` otherwise) and needs a reason.

### A kiriman

- Each hand-in is a complete new version; files of the previous version are not carried over; earlier versions are kept and stay readable for the student and staff. Until the effective deadline (or cut-off) a student may hand in again, also after a mark was given; nothing can be withdrawn (owner's decision). Two simultaneous hand-ins of one student both succeed with consecutive version numbers (unique key, up to three attempts).
- What must be there: `BERKAS` — at least one file **or** a link; `TEKS` — a text; `KEDUANYA` — at least one of file, link, text. `teks`: Markdown, at most 20,000 characters, ignored for `BERKAS`. `tautan`: `https` only, as §26.
- Files: field `berkas[]`, at most `maks_berkas` files of 20 MB each (§10), type decided from the content as §26 and then checked against `tipe_boleh`; pictures are re-encoded without metadata. A hand-in with files counts once against the upload limit of §26 (60 per 10 minutes per user).
- Kiriman files and feedback files are **always** answered with `Content-Disposition: attachment`, `nosniff` and `Cache-Control: private, no-store` — never inline, whatever the type.
- A hand-in is not an audit row (the kiriman row is the record); it is logged as `kiriman.diterima`.

### Marks and release

- Staff who see the class give and change a mark for any active student of the class, with or without a kiriman, and for a former student who has a kiriman or a mark from that class. Changing a mark keeps the feedback file unless a new one is sent.
- **A mahasiswa sees a mark, its feedback and its feedback file only when `tugas_kelas.dirilis_pada` of the class in which the mark was given is set** — a join in the query (`Tugas::nilaiDirilis`), on the tugas page, the class page, the feedback-file route and `/data-saya`. Release is per class and can be taken back; a mark changed after release is visible at once and its audit row says `sudah_dirilis`.
- When the student handed in again after being marked, staff see "marked on an older version" (`versi_dinilai` ≠ newest version).

### What is locked

After the first kiriman of a tugas: `bentuk`, `tipe_boleh`, `maks_berkas`, `skor_maks` (`422`); title, instructions, pertemuan and late policy stay editable. The times of a class that has kiriman can be changed but not emptied (`422`). There is no delete; a tugas is archived, its kiriman and marks stay.

### Who may do what

- **Creates and changes** (fields, status) a course-level tugas: superadmin and the pengampu; a pengajar gets `403`. A class-level tugas: staff who see that class. Only in the active academic year and a class that is not archived.
- **Per class** — times, marks, release, extensions, exports, reading kiriman: staff who see that class, for course-level and class-level tugas alike. Writing only in the active year and a class that is not archived (`403`); reading and exporting stay possible.
- **Mahasiswa:** the visible tugas of the class they are `AKTIF` in, their own kiriman, and their own released mark. Nothing of another student, on any route.

### Routes

`{k}` class, `{m}/{t}` course and academic year, `{id}` tugas, `{u}` a user id (UUID) that must be a student of class `{k}` (or have a kiriman or mark from it), `{v}` the **number** of a version, `{n}` the **number** of a file inside that version. No route takes a document id.

| Route | Who | Does |
|---|---|---|
| `GET /kelas/{k}`, `GET /mata-kuliah/{m}/{t}` | as §25 | also the tugas: staff with status and "handed in X of Y"; a mahasiswa the visible ones with deadline and own state |
| `GET …/tugas/baru`, `POST …/tugas` under `/kelas/{k}` and `/mata-kuliah/{m}/{t}` | who may change at that level | fields `judul`, `petunjuk`, `pertemuan` (1–16 or empty), `bentuk`, `tipe_boleh[]`, `maks_berkas`, `skor_maks`, `terima_terlambat` (`1`); creates a `DRAF`; `303`, `422` |
| `GET /kelas/{k}/tugas/{id}` | staff who see class `k`; its mahasiswa when visible | staff: the tugas, the class's times and release, every student with state, newest version, mark; mahasiswa: instructions, own deadline, own versions, the hand-in form, the released mark |
| `GET /mata-kuliah/{m}/{t}/tugas/{id}` | staff who see the course-year | a course-level tugas with the classes they see |
| `POST …/tugas/{id}` | who may change that tugas | the fields above |
| `POST …/tugas/{id}/status` | the same | `tindakan`: `terbitkan`, `tarik` (back to draft), `arsipkan`, `pulihkan` (archive → draft) |
| `POST /kelas/{k}/tugas/{id}/waktu` | staff of class `k` | `buka_tanggal`, `buka_jam`, `tenggat_tanggal`, `tenggat_jam`, and `akhir_tanggal`, `akhir_jam` only with `terima_terlambat`; all empty removes the times while there is no kiriman |
| `POST /kelas/{k}/tugas/{id}/rilis` | the same | `tindakan`: `rilis` or `tarik` |
| `GET /kelas/{k}/tugas/{id}/mahasiswa/{u}` | the same | every version of that student, the mark form, the extension form and the extensions given |
| `POST …/mahasiswa/{u}/nilai` | the same | `skor` (comma or point), `umpan_balik`, file field `berkas` |
| `POST …/mahasiswa/{u}/perpanjangan` | the same, active student only | `tanggal`, `jam`, `alasan` |
| `GET …/mahasiswa/{u}/kiriman/{v}/berkas/{n}`, `GET …/mahasiswa/{u}/umpan-balik` | the same | the file |
| `POST /kelas/{k}/tugas/{id}/kiriman` | **mahasiswa only** (filter `masuk:mahasiswa`; staff `403`) | `teks`, `tautan`, `berkas[]`; `303`, or the page again with `422`/`413`/`429` and the note that the earlier version still counts |
| `GET /kelas/{k}/tugas/{id}/kiriman/{v}/berkas/{n}`, `GET /kelas/{k}/tugas/{id}/umpan-balik` | mahasiswa only | the user's **own** file; the feedback file only when released |
| `POST /kelas/{k}/tugas/{id}/csv`, `POST /kelas/{k}/tugas/csv` | staff of class `k` | marks of one tugas, or of every non-draft tugas of the class; field `pemisah` = `titik_koma` (default) or `koma` |
| `POST /kelas/{k}/tugas/{id}/zip` | the same | the newest version of every student of the class; `303` back with a message when there is none |

Exports are `POST` with the CSRF field because each writes an audit row. There is no route that deletes, and none for `PUT`, `PATCH` or `DELETE`.

### Exports (`App\Libraries\EksporTugas`, `App\Libraries\Csv`)

- **CSV:** UTF-8 with BOM, rows end in CRLF, separator `;` unless asked otherwise; with `;` a decimal mark is written with a comma. One row per active student of the class, then former students who have a kiriman or mark from it. Columns: `Kelas, Nomor induk, Nama, Status, Kiriman terakhir (WIB), Versi, Terlambat, Tautan, Nilai, Nilai maksimum, Umpan balik` (headings in the user's language), with `Tugas` in front for the class-wide file. A cell that starts with `=`, `+`, `-` or `@` gets a leading apostrophe. The CSV holds marks whether released or not.
- **ZIP:** streamed file by file without compression (`maennchen/zipstream-php`), never built in memory or on disk. Names `<nomor induk>_<nama>_<original name>`; text and link of a kiriman as `<nomor induk>_<nama>_kiriman.txt` (UTF-8 with BOM, CRLF); a repeated name gets ` (2)`; path separators and characters Windows refuses become `_`; no directories. A file missing from the volume is listed in `_BERKAS_HILANG.txt` and logged.

### Audit actions

`tugas.dibuat`, `tugas.diubah` (`sebelum`/`sesudah` of the changed fields), `tugas.diterbitkan`, `tugas.ditarik`, `tugas.diarsipkan`, `tugas.dipulihkan` (`status` before and after), `tugas.waktu_diubah` (the three times before and after, with `class_id`), `nilai.dirilis` and `nilai.rilis_ditarik` (`dirilis_pada`, `jumlah_nilai`, with `class_id`), `perpanjangan.diberikan` (`sebelum`: the former extension or `NULL`; `sesudah`: `mahasiswa`, `tenggat`, `alasan`), `nilai.diberikan` and `nilai.diubah` (`mahasiswa`, `skor`, `umpan_balik`, `berkas`, `versi_dinilai`, `sudah_dirilis` — old and new), `ekspor.csv` (`baris`) and `ekspor.zip` (`berkas`). A request that changes nothing writes no row. Each is written in the transaction of the change it records.

`infra/smoke.sh` check 35 asks the running system: the six tables exist, every tugas route sends a request without a session to the login page without content, and the export addresses are not reachable by `GET`.

**Transactions (since K4, all of LokaKelas):** every transaction of `Struktur`, `Materi` and `Tugas` starts with `transException(true)->transBegin()`. Without it CodeIgniter answers a statement that fails inside a transaction with `false` instead of an exception, and a request could report success for something that was not stored (`DECISIONS.md`, 2026-12-03).

## 28. LokaKelas — pengumuman (stage K5, `SPEC-LOKAKELAS.md` §9)

Announcements inside LokaKelas, with a badge; no email, no background job, and nothing in the Portal (the owner's decision of 2026-12-04: the Portal badge comes with K7, when the host opens; the Portal and `packages/lokandita-auth` are unchanged by K5). Scope is §25: the class or course-year in the address is read from the roster first, every row below is read bound to it, and what is out of scope is answered like what does not exist.

### Tables (`lokakelas` schema, migration `2026-12-04-000001`)

| Table | Holds |
|---|---|
| `pengumuman` | `course_id, academic_year_id` (FK to `matkul_tahun`), `class_id` (`NULL` = every class of the course in that year), `pertemuan_id` (`NULL`, or one pertemuan — only with a `class_id`; CHECK), `judul` (1–190), `isi` (Markdown as §26, 1–20,000 characters, required), `status` (`DRAF`, `TERBIT`, `ARSIP`), `terbit_pada` (required for `TERBIT`), `disematkan` (never together with `ARSIP`; CHECK), `disunting_pada` (set when title, text or pertemuan changed **while students could see it**), who and when |
| `pengumuman_lampiran` | `pengumuman_id, nomor` (unique together, counted from 1, never reused) → `dokumen` (§26); `dilepas_oleh`, `dilepas_pada` (`NULL` = attached). A detached attachment keeps its row and its file |
| `pengumuman_baca` | `pengumuman_id, user_id` (PK), `class_id` (the student's class at that moment), `dibaca_pada` — the **first** opening; never updated, never deleted |

The three targets: `class_id NULL` = all classes of the course-year; `class_id` = that class; `class_id` and `pertemuan_id` = one pertemuan of that class. The level is fixed at creation; the pertemuan of a class announcement may be changed.

### When a mahasiswa sees an announcement (`App\Libraries\Pengumuman::TERLIHAT`, in the query)

`status = 'TERBIT'` **and** `terbit_pada <= UTC_TIMESTAMP()`, for the course-year of the class they are `AKTIF` in, with `class_id` `NULL` or that class. "Scheduled" is `TERBIT` with a later `terbit_pada`: it appears by the clock of MySQL, with no job and no action. Lists, the page, the attachment, the badge and every count use this one constant. A draft, a scheduled, an archived announcement and one of another class are answered `404` like one that does not exist.

### Read, and the badge

- **Read** = the announcement's page was answered to a mahasiswa of the class, or one of its attachments was (`INSERT IGNORE`: the first time stays). Seeing the title in a list is not reading. Staff are never recorded. Reading writes no audit row.
- **Badge** (`BaseController::lencana`): for a mahasiswa, the number of visible announcements without a `pengumuman_baca` row of theirs, per class they are `AKTIF` in now. Shown in the LokaKelas navigation (`[data-lencana-pengumuman]`, the sum) and on each class card of `/beranda` (`[data-lencana-kelas-pengumuman]`). Computed after the controller recorded a reading, so the opened page already shows the lower number. `/data-saya` is the shared package's page without the LokaKelas navigation and shows no badge. Editing an announcement does not make it unread.
- **Tugas badge** on the class card (`[data-lencana-kelas-tugas]`, `App\Libraries\Tugas::belumDikumpulkan`): tugas visible to the class (§27), without a kiriman of this student, whose state by `Tugas::keadaan` is `tepat` or `terlambat` — extensions count. No rule of its own.
- **Staff see** "X of Y" per class: Y = students `AKTIF` in the class now, X = those of them with a row; and the names of who has and has not read (`…/pembaca`). A student moved to another class sees the new class's announcements as unread, gets `404` for the old class's, keeps their rows, and is counted only in the class they are in now.

### Attachments

At most 5 attached per announcement, 50 MB each, the eight types and every rule of §26 (type from content, pictures re-encoded, write-once key, upload limit per user). One file per request: the create form takes at most one, further ones are added on the announcement's page (5 × 50 MB does not fit the 128 MB of the edge, §10). PDF and pictures are answered inline, the rest as download, as materi. A mahasiswa gets attached files only; staff also detached ones. Addresses carry the attachment's **number** inside its announcement; no route takes a document id.

### Status, pin, edit

- `tindakan` of `POST …/status`: `terbitkan` (draft or scheduled → now), `jadwalkan` (`tanggal`, `jam` in Asia/Jakarta, must be in the future; from draft or scheduled only — a visible one must be taken back first), `tarik` (→ draft), `arsipkan` (also removes the pin), `pulihkan` (archive → draft), `sematkan`, `lepas_semat`. An action that does not fit the current state is `422` and writes nothing. There is no delete.
- **Pin:** at most 3 pinned class-level announcements per class and 3 pinned course-level ones per course-year (counted under row locks); a draft or scheduled one may be pinned. Order everywhere: pinned first, then newest `terbit_pada`.
- **Edit** (`judul`, `isi`, `pertemuan`) in any status; the audit row `pengumuman.diubah` holds title, text and pertemuan **before and after** and `sudah_tampil`. Students see "Diubah" with `disunting_pada`; the earlier text is readable only in `/audit` (superadmin). An unchanged form writes nothing.

### Who may do what

- **Course-level** (all classes): written and changed by superadmin and the pengampu, in the active academic year; a pengajar reads it and sees the count of their own classes (`403` on any change, also through their class's address).
- **Class-level** (class or one pertemuan): written and changed by staff who see that class, in the active year and a class that is not archived (`403` otherwise; reading stays).
- **Mahasiswa:** the visible announcements of the class they are `AKTIF` in, and their attached files. Staff routes answer `403` by filter.
- A course-year that was not prepared (§25) cannot have announcements (`422`).

### Routes

`{k}` class, `{m}/{t}` course and academic year, `{id}` announcement, `{n}` the number of an attachment.

| Route | Who | Does |
|---|---|---|
| `GET /kelas/{k}/pengumuman` | staff who see class `k`; its mahasiswa | staff: course-level and this class's, every status, "X of Y" of this class; mahasiswa: the visible ones — title, author, time, pin, unread mark, never the text |
| `GET /kelas/{k}/pengumuman/{id}` | the same | staff: the manage page; mahasiswa: the announcement, recorded as read |
| `GET /kelas/{k}/pengumuman/{id}/lampiran/{n}` | the same | the file; for a mahasiswa recorded as read |
| `GET /kelas/{k}/pengumuman/{id}/pembaca` | staff who see class `k` | who of the class has read, with the first time, and who has not |
| `GET /mata-kuliah/{m}/{t}/pengumuman`, `GET …/pengumuman/{id}`, `GET …/pengumuman/{id}/lampiran/{n}` | staff who see the course-year | course-level announcements only, with the count of each class they see |
| `GET …/pengumuman/baru`, `POST …/pengumuman` under both | who may write at that level | `judul`, `isi`, `pertemuan` (1–16 or empty; class only), file field `berkas` (optional); creates a `DRAF`; `303`, `422`, `413`, `429` |
| `POST …/pengumuman/{id}` | who may change it | `judul`, `isi`, `pertemuan` |
| `POST …/pengumuman/{id}/status` | the same | `tindakan` as above |
| `POST …/pengumuman/{id}/lampiran` | the same | file field `berkas`; `422` when 5 are attached |
| `POST …/pengumuman/{id}/lampiran/{n}/lepas` | the same | detaches; `404` when that number is not attached |

`GET /kelas/{k}` shows a mahasiswa the link to the list with the unread count, and under each pertemuan the visible announcements addressed to it. No route for `PUT`, `PATCH` or `DELETE`.

### Year copy

`Struktur::salin` (§25) copies **no** announcement, and announcements in the target year neither block a copy nor are changed by it (pertemuan rows are updated in place, so an announcement of a pertemuan stays attached).

### Audit actions

`pengumuman.dibuat`, `pengumuman.diubah`, `pengumuman.diterbitkan`, `pengumuman.dijadwalkan`, `pengumuman.jadwal_diubah`, `pengumuman.ditarik`, `pengumuman.diarsipkan`, `pengumuman.dipulihkan`, `pengumuman.disematkan`, `pengumuman.semat_dilepas` (status, `terbit_pada` and pin before and after), `pengumuman.lampiran_ditambah`, `pengumuman.lampiran_dilepas` (number, name, size, SHA-256). Each in the transaction of its change, with course, year and — for a class-level announcement — class. Every transaction of `App\Libraries\Pengumuman` starts with `transException(true)->transBegin()` (§27).

`infra/smoke.sh` check 36 asks the running system: the three tables exist, nine announcement addresses send a request without a session to the login page without content, and six addresses that must not be `GET` routes (the changing ones, a readers page under `/mata-kuliah`, anything with a document id) answer `404`. `infra/uji-restore.sh` counts the three tables among those whose rows are never deleted (§11).

Tests: `tests/Pengumuman/PengumumanTest.php` (visibility and the schedule, reading and badges, edit and audit, levels, pin, attachments, tugas badge), `tests/Policy/MatriksAksesTest.php` (all 19 routes), `tests/Policy/LingkupKelasTest.php` (an announcement of one class in addresses, lists, badges, counts, export, and a moved student), `tests/Struktur/SalinTest.php` (nothing copied, nothing blocked), `tests/Peramban/HalamanTest.php` (three languages, dark, 360 and 390 px).

## 29. LokaKelas — tugas kelompok (stage K4b, `SPEC-LOKAKELAS.md` §8)

Group tugas, built in the K5 session on the owner's order of 2026-12-04 (`DECISIONS.md`). A tugas with `mode = 'KELOMPOK'` is a tugas of §27 in every respect not named here. The Portal and `packages/lokandita-auth` are unchanged. Scope is §25: the class in the address is read from the roster first; a set is read bound to that class, a group bound to that set, and what is out of scope is answered like what does not exist.

### Tables (`lokakelas` schema, migration `2026-12-04-000002`; additions only, no row changed)

| Table | Holds |
|---|---|
| `set_kelompok` | one **set** of groups of one class: `course_id, academic_year_id` (FK to `matkul_tahun`), `class_id`, `nama` (1–100, unique per class), `ukuran_min`, `ukuran_maks` (1–50 or `NULL`; CHECK min ≤ max), `kelompok_maks` (1–200 or `NULL`), `daftar_tutup_pada` (`NULL` = registration never opened) |
| `kelompok` | `set_id`, `nama` (1–60, unique per set), `ketua_user_id` (`NULL`, or a current member; a label only). At most 200 per set. Never deleted; an empty group stays |
| `anggota_kelompok` | membership as **history**: `set_id, kelompok_id, user_id`, `masuk_pada, masuk_oleh`, `keluar_pada, keluar_oleh` (`NULL` = member now). Leaving or being moved closes one row and opens another. The stored generated column `terbuka` (1 while open, else `NULL`) with the unique key `(set_id, user_id, terbuka)` makes **at most one open membership per student per set** a rule of the database |
| `tugas_anggota` | `tugas_id, user_id` (PK) → `kelompok_id`, `class_id`, `dibekukan_pada`: the members of a group **for one tugas**, frozen at that group's first kiriman or first mark |
| `nilai_kelompok` | `tugas_id, kelompok_id` (PK), `class_id`, `skor`, `umpan_balik`, `dokumen_id`, `versi_dinilai`, `dinilai_oleh`, `dinilai_pada`: the group's mark |

New columns on §27's tables: `tugas_kelas.set_kelompok_id`; `kiriman.kelompok_id` with unique `(tugas_id, kelompok_id, versi)` — versions are numbered **per group**, `user_id` is the member who sent that version; `perpanjangan.kelompok_id` (`user_id` becomes nullable; CHECK exactly one of the two); `nilai.kelompok_id`, `nilai.disesuaikan`, `nilai.alasan_penyesuaian` (CHECK: an adjusted row has a group and a reason).

### Registration and the lock

- Registration by students is **open** while `daftar_tutup_pada > UTC_TIMESTAMP()` (the clock of MySQL); otherwise the set is **locked**. A new set is locked. Nothing runs at the closing time. Staff open it with a closing time in the future (`tanggal`, `jam` in Asia/Jakarta) and the three optional limits, and may close it at once.
- **Current members** of a group = open memberships whose student is `AKTIF` in the class now. A student who moved class or left the roster keeps the row and is neither shown nor counted.
- Every change to a set runs in one transaction that first locks the `set_kelompok` row `FOR UPDATE`. `ukuran_maks` and `kelompok_maks` are checked inside it: two students asking for the last place at the same moment get one `303` and one `422`.
- **Mahasiswa, only while open:** create a group (own name, unique in the set; becomes its member), join a group that is not full, leave, choose the ketua of their own group. While locked each of these is `403` and writes nothing. `ukuran_min` is shown as a rule and not enforced.
- **Staff, at any time, not bound by the limits:** add empty groups ("Kelompok N", N continuing), rename, place a student `AKTIF` in the class in a group, move, take out, set the ketua, and **random grouping** of the students who are in no group: `cara=baru` makes ⌊n ÷ size⌋ new groups (at least one) and spreads the remainder over them (10 students, size 3 → 4, 3, 3); `cara=ada` puts each into the then smallest existing group. Students already in a group are never moved by it.
- A ketua who leaves the group stops being ketua.
- **What a mahasiswa sees:** the names of the members of their own group; while registration is open also the name and the number of members of the other groups of the set; never the names of another group's members. Staff of the class see everything.

### A group tugas

- `mode` is chosen when the tugas is made and, like `bentuk`, can be changed only while the tugas has no kiriman and no frozen group (`422` afterwards).
- Each class chooses its set with its times (`POST …/waktu`, field `set`, a set **of that class**): an opening time without a set is `422`; the set of a class cannot be changed once that class has a kiriman or a frozen group for the tugas (`422`).
- `Tugas::TERLIHAT` for a group tugas also requires `tugas_kelas.set_kelompok_id`: a class without a set does not see the tugas.
- **The group of a student for a tugas** (`Tugas::kelompokUntuk`): their `tugas_anggota` row of this class if there is one; otherwise their current group in the class's set — unless that group is already frozen for the tugas without them, then none. A student frozen in a class they have left has no group for that tugas in the new class.
- **Kiriman:** any member of the group hands in; the version belongs to the group and every member sees all versions with the sender's name and opens the files through the same addresses as in §27 (`…/kiriman/{v}/berkas/{n}`). The first kiriman freezes the group's current members for that tugas. A student without a group sees the tugas and cannot hand in (`422`). Anyone outside the group — another group, no group, another class — gets `404` for its files.
- **Moved after the hand-in:** the kiriman and the mark stay with the group and with the members frozen at that time. The moved student still sees and may replace that kiriman, and is not a member of the new group for that tugas; a student who joins a group after its first kiriman is without a group for that tugas.
- **Deadline and extension** are per group: `perpanjangan` rows with `kelompok_id`; `Tugas::keadaan` is asked with the group.
- **Mark:** `POST …/kelompok/{g}/nilai` writes `nilai_kelompok` and one `nilai` row per frozen member (freezing the current members if the group had no kiriman; a group without members is `422`). **Adjustment:** `POST …/kelompok/{g}/penyesuaian` with `user`, `skor` (0…`skor_maks`, absolute) and `alasan` (required, at most 500) sets that member's `nilai.skor`, `disesuaikan = 1` and the reason; an empty `skor` cancels it and the mark follows the group again. A later change of the group mark does not overwrite an adjusted member's mark; feedback and feedback file are the group's. Release (§27) is unchanged; a member sees their own mark and, if adjusted, the reason.
- The addresses `…/tugas/{id}/mahasiswa/{u}…` of §27 answer `404` for a group tugas; `…/tugas/{id}/kelompok/{g}…` answer `404` for an individual one and for a group that is not of the set this class uses for the tugas.
- **Badge and counts:** `Tugas::belumDikumpulkan` counts a group tugas for a student whose group has not handed in; a student without a group is not counted. "X of Y handed in" counts every frozen member of a group that handed in.

### Routes

`{k}` class, `{s}` set, `{g}` group, `{id}` tugas.

| Route | Who | Does |
|---|---|---|
| `GET /kelas/{k}/kelompok` | staff who see class `k`; its mahasiswa | the sets of the class; a mahasiswa sees the name of their own group in each |
| `GET /kelas/{k}/kelompok/{s}` | the same | staff: groups, members, students without a group, and the forms; mahasiswa: as described above |
| `POST /kelas/{k}/kelompok` | staff who see class `k` | `nama`; a new, empty, locked set; `422` when the name is taken or the course-year is not prepared |
| `POST /kelas/{k}/kelompok/{s}` | the same | `nama` of the set |
| `POST …/{s}/pendaftaran` | the same | `tindakan=buka` with `tanggal`, `jam`, `min`, `maks`, `jumlah`; or `tindakan=tutup` |
| `POST …/{s}/grup` | the same | `jumlah` empty groups |
| `POST …/{s}/acak` | the same | `cara` (`baru` with `ukuran`, or `ada`); `422` when nobody is without a group |
| `POST …/{s}/anggota` | the same | `user` (a student `AKTIF` in the class, else `404`), `grup` (empty = take out) |
| `POST …/{s}/grup/{g}` | the same | `nama` of the group |
| `POST …/{s}/grup/{g}/ketua` | the same | `user` (a current member; empty = none) |
| `POST …/{s}/buat`, `…/gabung`, `…/keluar`, `…/ketua` | mahasiswa of class `k` only (filter `masuk:mahasiswa`) | `nama`; `grup`; —; `user`. `303`, `422` (full, name taken, already in a group), `403` (locked) |
| `GET /kelas/{k}/tugas/{id}/kelompok/{g}` | staff who see class `k` | members for this tugas, all versions, group mark, adjustments, extension |
| `POST …/kelompok/{g}/nilai`, `…/penyesuaian`, `…/perpanjangan` | the same, class writable | as above |
| `GET …/kelompok/{g}/kiriman/{v}/berkas/{n}`, `GET …/kelompok/{g}/umpan-balik` | the same | the file, always as an attachment |

Staff routes answer a mahasiswa `403` by filter; the four student routes answer staff `403`. A class that cannot be written (year not active, class archived) answers every `POST` `403`. No route takes a document id; no route for `PUT`, `PATCH` or `DELETE`.

### Exports

For a group tugas the CSV (§27) has, after the name, the column **Kelompok**, and before the feedback **Nilai kelompok** and **Alasan penyesuaian**; **Nilai** is the mark that counts for that student. The class CSV over all tugas has these columns when at least one of its tugas is a group tugas. The ZIP holds the last version of each group, files named `NamaKelompok_namaasli`, text and link in `NamaKelompok_kiriman.txt`.

### Year copy

`Struktur::salin` copies a course-level group tugas with its `mode`; sets, groups and memberships belong to a class and are never copied.

### Audit actions

`kelompok.set_dibuat`, `kelompok.set_diubah`, `kelompok.pendaftaran_dibuka`, `kelompok.pendaftaran_ditutup`, `kelompok.dibuat`, `kelompok.diubah`, `kelompok.diacak`, `kelompok.anggota_dipindah` (student, group before and after), `kelompok.ketua_diubah` — target `set_kelompok`; `nilai.kelompok_diberikan`, `nilai.kelompok_diubah` (group, frozen members, mark before and after), `nilai.disesuaikan`, `nilai.penyesuaian_dibatalkan` (student, group, mark before and after, the group's mark, the reason, `sudah_dirilis`) — target `tugas`. Each in the transaction of its change. The §27 rows `perpanjangan.diberikan` and `tugas.waktu_diubah` now also carry `kelompok` and `set_kelompok` (`null` for an individual tugas). What students do during registration (create, join, leave, choose ketua) writes **no audit row**: the membership rows with `masuk_oleh` and `keluar_oleh` are the record, and each is logged (`kelompok.dibuat_mahasiswa`, `kelompok.bergabung`, `kelompok.keluar`).

`infra/smoke.sh` check 37 asks the running system: the five tables and the four new columns exist, the unique key `uq_anggota_satu` exists and no student is in two groups of one set, five group addresses send a request without a session to the login page without content, and seven changing addresses are not `GET` routes. `infra/uji-restore.sh` counts the five tables among those whose rows are never deleted (§11).

Tests: `tests/Kelompok/KelompokTest.php` (the gate of K4b: three form a group and the fourth is refused, no leaving after the lock, who sees whose names; two students and the last place; random grouping; one member hands in and the others see it, outsiders `404`, group mark, adjustment with audit, moved members, extension, CSV and ZIP; individual tugas unchanged, `/data-saya`), `tests/Policy/MatriksAksesTest.php` (all 20 routes), `tests/Policy/LingkupKelasTest.php` (sets, groups, group kiriman and marks of another class through every address), `tests/Peramban/HalamanTest.php` (three languages, dark, 360 and 390 px).

## 30. LokaKelas — presensi (stage K6, `SPEC-LOKAKELAS.md` §10)

Attendance, entered by the lecturer by hand. The Portal and `packages/lokandita-auth` are unchanged. Scope is §25: the class in the address is read from the roster first; a sheet is read bound to that class, and what is out of scope is answered like what does not exist.

### Tables (`lokakelas` schema, migration `2026-12-05-000001`; additions only, no row changed)

| Table | Holds |
|---|---|
| `lembar_presensi` | one **sheet** per class per pertemuan (unique `uq_lembar (pertemuan_id, class_id)`): `course_id, academic_year_id` (FK to `matkul_tahun`), `class_id`, `tanggal` (a date in Asia/Jakarta, chosen when the sheet is opened), `dibuka_oleh`, `dibuka_pada` (UTC) |
| `presensi` | the state **now** of one student on one sheet (unique `uq_presensi (lembar_id, user_id)`): `status` (`HADIR`, `TERLAMBAT`, `IZIN`, `SAKIT`, `ALPA`, or `NULL` = not filled in), `keterangan` (plain text, at most 100 characters, `''` when none), `diubah_oleh`, `diubah_pada` |
| `presensi_riwayat` | **every** change of status or note: `presensi_id`, `status_lama` (`NULL` for the first fill), `status_baru`, `keterangan_lama`, `keterangan_baru`, `setelah_batas` (1 when made after the pengajar's window), `oleh`, `pada`. Rows are only added |

`matkul_tahun.ambang_presensi`: the attendance threshold of the course for that academic year, a whole number 1–100 (CHECK) or `NULL` = not set.

No route deletes or empties a row of the three tables; the migration has no `down`.

### The sheet

- **Opening** (`POST /kelas/{k}/presensi/{n}` with `tanggal`, `YYYY-MM-DD` in Asia/Jakarta): any staff who see the class, class writable. The date is not in the future, and for a pengajar not so old that their own window is already over; otherwise `422`. The form proposes the class's schedule date of that pertemuan when it is not in the future, else today. Opening writes one `presensi` row with `status NULL` for every student `AKTIF` in the class at that moment. Opening a sheet that exists changes nothing (`303`).
- A student who is `AKTIF` in the class and has no row on the sheet (joined later) is shown on it marked as such; the row is written at the first save. **A `GET` writes nothing.** A student with a row who is no longer `AKTIF` in the class stays on the sheet, marked, and can still be corrected.
- **Saving** one student: `status` is one of the five; `keterangan` at most 100 characters after trimming, else `422`. **For `SAKIT` no note is stored**, whatever was sent. A save that changes nothing writes nothing.
- **Tandai semua Hadir** sets `HADIR` only for students `AKTIF` in the class who have no status; a status already given is never overwritten.
- **Window:** a pengajar may fill and change a sheet until the end of the 7th day after `tanggal` (Asia/Jakarta, clock of the application). Afterwards a pengajar gets `403` and nothing is written; the pengampu of the course and a superadmin may still change it, and such a change has `setelah_batas = 1`.
- **Changing `tanggal`** of an open sheet: only the pengampu or a superadmin (`403` for a pengajar); not in the future.
- Every write runs in one transaction that first locks the `lembar_presensi` row `FOR UPDATE`: two requests for the same student at the same moment end in one row and one history row per change that happened.

### Recap and threshold

- **Present** = `HADIR` or `TERLAMBAT`. **Percentage = present ÷ 16 × 100**, the 16 pertemuan of the course (owner's decision of 2026-12-05). `IZIN`, `SAKIT`, `ALPA` and a pertemuan not filled in add nothing. **Consequence, intended:** early in the semester every student is below any threshold; the percentage only reaches it as pertemuan are held. The pages say so under the number.
- **Below the threshold** when `present × 100 < ambang × 16` (whole numbers; no rounding decides it). No threshold set: no mark. The mark is shown to staff and to the student.
- The recap of a student covers the **course and year**, not the class: each pertemuan is counted once — the row of the class in the address if it has a status, otherwise the row of another class of the same course and year (most recently changed first). Such a row is shown as "from another class"; staff of the new class see its status in the recap and **cannot open the sheet of the former class** (`404`).
- The threshold is set by the pengampu or a superadmin (`POST /mata-kuliah/{m}/{t}/ambang`, `ambang` 1–100 or empty = none). `Struktur::salin` copies neither the threshold nor any attendance.

### Routes

`{k}` class, `{n}` pertemuan number 1–16, `{u}` user id (UUID).

| Route | Who | Does |
|---|---|---|
| `GET /kelas/{k}/presensi` | staff who see class `k`; its mahasiswa | staff: the 16 sheets and the recap of the class; mahasiswa: **their own** recap only, per pertemuan |
| `GET /kelas/{k}/presensi/{n}` | staff who see class `k` | the sheet, or the form to open it |
| `POST /kelas/{k}/presensi/{n}` | the same, class writable | opens the sheet (`tanggal`) |
| `POST /kelas/{k}/presensi/{n}/semua-hadir` | the same, within the window or pengampu/superadmin | as above |
| `POST /kelas/{k}/presensi/{n}/mahasiswa/{u}` | the same | `status`, `keterangan`. `{u}` is a student `AKTIF` in the class or one with a row on this sheet, else `404`. With `Accept: application/json` the answer is JSON `{ ok, status, keterangan, pesan }` (`200`, `403`, `422`); otherwise `303` back to the sheet |
| `POST /kelas/{k}/presensi/{n}/tanggal` | pengampu of the course, superadmin | `tanggal` |
| `GET /kelas/{k}/presensi/{n}/riwayat` | staff who see class `k` | every change on the sheet: who, when, from what to what, and whether after the window |
| `GET /kelas/{k}/presensi/mahasiswa/{u}` | the same | the recap of one student of the class |
| `POST /kelas/{k}/presensi/csv` | the same | CSV of the recap (`pemisah` as in §27) |
| `POST /mata-kuliah/{m}/{t}/ambang` | pengampu of the course, superadmin | the threshold; a pengajar who sees the course gets `403` |

Staff routes answer a mahasiswa `403` by filter. A sheet that is not open answers `404` on every route but the first two of the sheet. A class that cannot be written (year not active, class archived) answers every `POST` but the CSV `403`. No route for `PUT`, `PATCH` or `DELETE`.

### Export

`presensi_<course code>_<class name>.csv`, as an attachment, UTF-8 with the separator chosen: class, nomor induk, name, whether still in the class, one column per pertemuan 1–16 (the status word, empty when not filled in), the count of each of the five statuses, the percentage, the threshold, and whether below it. One row per student of the class, including those who left it with rows.

### Own data (§14)

`/data-saya` of LokaKelas gains `presensi[]` (`mata_kuliah, kelas, pertemuan, tanggal, status, keterangan, diubah, riwayat[]` — the user's **own** rows with their history, never who changed them) and for staff `lembar_presensi_dibuka[]` (`mata_kuliah, kelas, pertemuan, tanggal, dibuka`).

### Audit actions

`presensi.dibuka` (pertemuan, date, number of students), `presensi.semuaHadir`, `presensi.dikoreksi` (pertemuan, student, status and note before and after, `setelah_batas`) — **only when a status that was already given is changed**; the first fill of a student is recorded in `presensi_riwayat` alone, which holds every change — `presensi.tanggal` (date before and after) — target `lembar_presensi`; `presensi.ambang` (before and after) — target `matkul_tahun`; `ekspor.presensi` (number of rows) — target `kelas`. Each in the transaction of its change.

`infra/smoke.sh` check 38 asks the running system: the three tables and the column `ambang_presensi` exist, the two unique keys exist, every stored status equals the last row of its history (a count only), four attendance addresses send a request without a session to the login page without content, and five changing addresses are not `GET` routes. `infra/uji-restore.sh` counts the three tables among those whose rows are never deleted (§11).

Tests: `tests/Presensi/PresensiTest.php` (open, fill, every change in the history; correction after the window refused for the pengajar and recorded for the pengampu; late joiner, moved student, student who left; recap against a count by hand, threshold, CSV; simultaneous requests; `/data-saya`), `tests/Policy/MatriksAksesTest.php` (all 10 routes), `tests/Policy/LingkupKelasTest.php` (sheet, row, history, student recap and export of another class through every address, as pengajar of another class, mahasiswa of another class and dosen without a class), `tests/Struktur/SalinTest.php` (not copied, copy not blocked), `tests/Peramban/HalamanTest.php` (three languages, dark, 360 and 390 px, a class of 40, saved state per row).
