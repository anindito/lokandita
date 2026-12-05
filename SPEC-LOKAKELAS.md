# SPEC — LokaKelas

Product specification of **LokaKelas**, the online classroom of Lokandita: materials, assignments, announcements and attendance per class of a course. It continues `SPEC.md`: stack, roles, LokaAuth, the account menu, security headers and languages are as written there and are not repeated. Wire-level details shared between components live in `KONTRAK.md`; working rules for the coding agent live in `CLAUDE.md` and apply unchanged. Where this file and `KONTRAK.md` disagree, `KONTRAK.md` wins and the disagreement must be reported.

Written 2026-11-29 from `LOKAKELAS-PLAN.md` (revision 2 of 2026-11-27). Items marked *Ditetapkan* there are settled and applied here (§16). Items marked *Usulan* are accepted as written, except where they do not fit what exists in the repository and on the server: every such point is listed in §18 and is **not resolved in this file**. Points this file had to settle beyond the plan are listed in §17 for the owner to confirm. What stage K1 will add to `KONTRAK.md` is in §19; `KONTRAK.md` itself is unchanged.

**Revised 2026-11-29 (2):** the owner answered §18 points 1, 2 and 3 ("do all your recommendations so I can start K1"): files are backed up incrementally, each file stored once, with a copy off the server; the PHP upload limit is raised for LokaKelas only; K1 may change LokaAuth. The three points stay listed in §18 with their answer; §14, §15 and §19 follow.

**Revised 2026-11-29 (3), stage K1:** the owner approved K1's plan with one change — **no automatic copy off the server**; he downloads backups by hand from time to time. He also approved: a permanent test file in the file volume, the backup store being readable by user `deploy`, PHP limits of 64 MB / 128 MB for LokaKelas, and the disk thresholds of 30 GB (warning) and 15 GB (failure). §14, §18 point 1 and §19 follow; §19 is now applied to `KONTRAK.md`, which is the text that counts.

**Revised 2026-11-30 (4), stage K2:** the owner approved K2's plan in full ("approve all"). Settled with it: the form of course content per academic year (§5.3, §18 point 6) — key `course_id` + `academic_year_id`, a course is *belum disiapkan* in a year until its pengampu starts it empty or copies it; only the **active** academic year can be written (§3); §17 points 2 and 3 confirmed; `lokakelas` access granted to every account, the suspended one included (§17 point 8). `KONTRAK.md` §25 is the text that counts.

**Revised 2026-12-01 (5), stage K3:** the owner approved K3's plan in full ("approve all"). Settled with it, and applied in §6, §11 and §17: pictures are re-encoded at their original size and **GIF is not accepted** (it was listed as an inline picture in §11); old Office files and Office files with macros are refused; the quota per course and the storage dashboard are **not** part of K3 and wait for a later stage; LokaKelas answers `/data-saya` from K3 but the Portal links to it only when the host opens; what counts as "opened"; a replaced file applies at once; the size limit is enforced at three layers, Caddy included. `KONTRAK.md` §26 is the text that counts.

Domain words are kept in Indonesian because they are the names users see: *pertemuan* (meeting), *materi* (material), *tugas* (assignment), *kiriman* (one submission), *tenggat* (deadline), *perpanjangan* (extension), *kelompok* (group), *set kelompok* (a set of groups of one class), *pengumuman* (announcement), *presensi* (attendance), *lembar presensi* (the attendance sheet of one class at one meeting), *dokumen* (one stored file).

---

## 1. Product

A plain classroom tool. A lecturer puts materials and assignments into the meetings of a course, students of the class read them and hand in work, the lecturer marks it, announces things, and records who attended.

| Host | App | Purpose |
|---|---|---|
| `lokakelas.lokandita.com` | **LokaKelas** | Materials, assignments, announcements and attendance per class |

Scope, as settled by the owner on 2026-11-27:

1. **Materi** (§6): files, links and short texts per meeting.
2. **Tugas** (§7), individual or **group** (§8), with files of at most 20 MB or a link instead.
3. **Pengumuman** (§9), with badges and **no email**.
4. **Presensi** (§10), **entered by the lecturer by hand**. No QR code, no self check-in, no request for leave through the app.
5. The order of building is materi → tugas → pengumuman → presensi.
6. LokaKelas has **no connection with SIAKAD** or any official campus system: no synchronisation and no special format.

Users are all classes of the Lokandita roster, whatever the study programme of their students (for example Teknik Sipil in `TS-PY`).

**Not built:** exams and quizzes (LokaUjian), coding practice (LokaKode), course final grades, a grade recap across apps, a discussion forum, video conferencing, plagiarism checking, AI-generated material inside the app, email of any kind, marking rubrics, peer assessment, QR attendance, upload of a doctor's letter, malware scanning of uploads (§17 point 1).

Limits accepted knowingly:

- **A link handed in instead of a file can change after the deadline.** LokaKelas proves when the link was sent, not what was behind it at that moment. The assignment page says so to the lecturer; for strict work a lecturer asks for a link that cannot change (a tag or commit).
- **Uploaded files are not scanned for malware.** They are never executed on the server and are downloaded as attachments (§11); a lecturer opens a student's file at their own risk, as with email.
- **Storage only grows.** Nothing is deleted (§13), so disk and backup space are watched from the first day (§14).

## 2. Place in the platform

| Topic | Choice |
|---|---|
| Code | `apps/lokakelas`, CodeIgniter 4 on PHP 8.3, same layout as the other apps |
| Database | Schema `lokakelas`, MySQL user `lokakelas_app`; tests on `lokakelas_test` |
| Login, session check, account menu | `packages/lokandita-auth`, exactly as LokaUjian uses it. `app_access` value `lokakelas`, service token `SERVICE_TOKEN_LOKAKELAS` (§18 point 3) |
| Classes and enrollment | Read from the **roster views** (§4). Never copied, never written |
| Meetings | LokaKelas keeps its own list of pertemuan (§5). It does not read LokaKode's `meetings`; a link is the only tie to LokaKode and LokaUjian |
| Files | One volume, outside the web root, answered only by the app after authorisation (§11) |
| Judge worker, SEB | Not used. LokaKelas runs no code and has no exam mode. Its files must never be reachable from a judge container |
| Background work | None. Everything that depends on time — a scheduled material, a deadline, the lock of a set kelompok, the correction window of attendance — is derived from the server's time on every read and write (§17 point 2) |
| Email | None |
| Front end | Server-rendered views, Tailwind, Alpine.js. All assets self-hosted |
| Shared with other apps | Nothing in the first version, **except** what the Portal badge needs (§9, §18 point 5) |

LokaKelas does not create accounts, does not manage classes and does not reset passwords. An unknown student or class is never created on the fly.

### 2.1 Initial data model

The tables of `LOKAKELAS-PLAN.md` §8 are accepted as the starting point: `pertemuan`, `jadwal_pertemuan`, `materi`, `materi_versi`, `tugas`, `tugas_jadwal`, `perpanjangan`, `set_kelompok`, `kelompok`, `anggota_kelompok`, `kiriman`, `kiriman_berkas`, `penilaian`, `penyesuaian_nilai`, `pengumuman`, `pengumuman_baca`, `lembar_presensi`, `presensi`, `dokumen`, `akses_materi`, `log_audit`. Exact columns are written into `KONTRAK.md` by the stage that creates each table, as LokaUjian did.

Rules that hold for all of them:

- `course_id`, `class_id`, `academic_year_id` are stored as plain BIGINT UNSIGNED and `user_id` as CHAR(36). There is no foreign key across schemas and no join across them.
- Times are stored in UTC and shown in Asia/Jakarta.
- History is kept by adding rows, not by overwriting: versions of a material, versions of a kiriman, membership of a kelompok (`bergabung_pada`, `keluar_pada`), corrections of attendance.
- The model of the plan keys course-level content by `course_id` alone. That does not fit the roster (§18 point 6); since K2 course-level content is keyed by `course_id` + `academic_year_id` (§5.3).

## 3. Roles

Global roles are those of LokaAuth. Scoped roles are derived from the roster views on every request, never from a role column and never cached beyond the request:

| Scoped role | Derived from |
|---|---|
| Pengampu of a course | `roster_courses.owner_id` (also acts as pengajar of every class of the course) |
| Pengajar of a class | `roster_class_teachers` |
| Mahasiswa of a class | `roster_enrollments` with status `AKTIF`, class not archived, academic year `active` |

Permission matrix (one policy layer, applied in queries, never only in views):

| Action | Superadmin | Pengampu | Pengajar | Mahasiswa |
|---|---|---|---|---|
| Settings, storage quota, storage dashboard | yes | no | no | no |
| Pertemuan of a course: titles, kinds, order | yes | own course | no | no |
| Schedule of a pertemuan for a class (date, time, room) | yes | own course | own classes | no |
| Course-level materi and tugas: create, edit, publish, archive | yes | own course | no | no |
| Class-level materi and tugas: create, edit, publish, archive | yes | own course | own classes | no |
| Copy a course from an earlier academic year | yes | own course | no | no |
| Deadlines per class, late policy window, extensions | yes | own course | own classes | no |
| Set kelompok: create, form, open registration, lock, move members | yes | own course | own classes | no |
| See kiriman, mark, adjust a member's mark, release or withdraw marks | yes | own course | own classes | no |
| CSV and ZIP export | yes | own course | own classes | no |
| Pengumuman to a class or a pertemuan of a class | yes | own course | own classes | no |
| Pengumuman to all classes of a course | yes | own course | no | no |
| Attendance sheet: open, fill, correct within the window | yes | own course | own classes | no |
| Attendance correction after the window | yes | own course | no | no |
| Attendance threshold of a course | yes | own course | no | no |
| Access trail of a materi, read count of a pengumuman | yes | own course | own classes | no |
| See the class, read and download materi, read pengumuman | — | — | — | own class |
| Hand in a tugas, create or join a kelompok while registration is open | no | no | no | own class |
| See own kiriman, own released mark, own attendance recap | no | no | no | own |
| Audit log | yes | no | no | no |

- A lecturer never sees another lecturer's class. A pengajar of class A requesting class B, or a pengampu requesting another course, gets *Halaman tidak ditemukan* (404), indistinguishable from an id that does not exist. That holds for the id of a class, a pertemuan, a materi, a tugas, a kiriman, a kelompok, a pengumuman, a lembar presensi and a dokumen. A mahasiswa on a staff route gets 403.
- A student never sees another student's kiriman, mark or attendance — except the kiriman of their own kelompok (§8). A student sees and joins only kelompok of their own class; those of another class do not exist for them.
- A pengajar may change a class-level item of their own class; a course-level item is the pengampu's. A pengajar sees course-level items and what students of their own classes did with them.
- Every endpoint has an authorisation test with a cross-class (IDOR) case, against real containers.
- In an archived academic year, and in an archived class, staff can read and export but change nothing. **A new academic year that has not been activated yet has the same status `archived` in the roster** — the views cannot tell it from a past year — so it cannot be written either: content for a new year is prepared after the superadmin has activated it (the owner's decision at K2's plan).

## 4. Roster

The academic structure — academic years, courses, classes, teacher assignments, enrollments — is platform data. Since stage A1 (2026-11-28, tag `tahap-a1`) it lives in the core schema `roster`, owned by `auth_app`; since stage A2 (tag `tahap-a2`, gate of 2026-11-29) it is managed only in Akun Lokandita (LokaAuth), by a superadmin, and only LokaAuth writes it. `KONTRAK.md` §18 is the contract.

**What exists** (read on 2026-11-29 from the running server, as MySQL root; counts only):

| Schema `roster` | Objects |
|---|---|
| Tables | `academic_years`, `courses`, `classes`, `class_teachers`, `enrollments`, `enrollment_moves` |
| Contract views (`SQL SECURITY DEFINER`, definer `auth_app`) | `roster_academic_years`, `roster_courses`, `roster_classes`, `roster_class_teachers`, `roster_enrollments` |
| MySQL user `roster_reader` | `SELECT` on the five views; nothing on any table, no write privilege, nothing in any other schema |

Rows on that day: 1 academic year (`active`), 3 courses, 11 classes (10 not archived), 11 teacher assignments, 238 enrollments of which 237 `AKTIF`, held by 236 students.

**LokaKelas reads these five views and nothing else of the roster**, through `ROSTER_READER_DSN` and `Lokandita\Auth\RosterDb`, the same way LokaUjian does. It needs no new view and no new grant. The columns it may rely on, as they are in the running database:

| View | Column | Type | Meaning |
|---|---|---|---|
| `roster_academic_years` | `id` | BIGINT UNSIGNED | |
| | `label` | VARCHAR(40) | unique |
| | `starts_on`, `ends_on` | DATE | |
| | `status` | `'active'` \| `'archived'` | at most one row is `active` |
| `roster_courses` | `id` | BIGINT UNSIGNED | |
| | `code` | VARCHAR(20) | unique |
| | `name` | VARCHAR(190) | |
| | `owner_id` | CHAR(36) | the pengampu; `users.id` |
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

Rules:

- LokaKelas queries only the views, never the tables, and has no write privilege on anything outside its own schema.
- The policy layer first reads which classes the user may see, then every query on LokaKelas's tables is bound to those ids.
- Names and nomor induk come from `user_directory` of LokaAuth at the moment of the request. They are not copied. Exports and ZIP file names (§12) read them at the moment of the export.
- One enrollment per student per course per academic year; a class move changes `class_id` on that row. Capacity, creation times and the history of class moves cannot be read (§18 point 7).
- **A student who is moved to another class** keeps their kiriman and attendance rows, which stay where they were written; from the next request they are a student of the new class. **A student who leaves the roster** (status no longer `AKTIF`) loses access at the next request; their data stays and staff still see it, marked.
- A row of the roster can disappear where a delete is allowed (§18 point 8). LokaKelas keeps working when an id it stored no longer appears, and shows such a class to a superadmin only.
- Anything LokaKelas caches by class is keyed on the state of the enrollments or kept short, as `PROGRESS.md` (A2, step 2) asks of every reader.

## 5. Structure

### 5.1 Pertemuan

- A course has pertemuan **1–16** in each academic year. By default pertemuan 8 is of kind `UTS` and 16 of kind `UAS`, the others `BIASA`; the pengampu can change kind and title. The sixteen are fixed: none is added or removed, and their order is their number.
- A course is *belum disiapkan* in an academic year until its pengampu (or a superadmin) either starts it empty — the sixteen pertemuan with the default kinds — or copies it from an earlier year (§5.3).
- Materi, tugas and attendance hang on a pertemuan. A materi or a tugas may also stand outside any pertemuan (general to the course or class).
- LokaKelas holds this list itself. Titles are typed here; they are not read from LokaKode (§18 point 10).

### 5.2 Course level and class level

- The pengampu assembles materi and tugas **once at course level**; they apply to every class of the course.
- A pengajar can add items **for their own class only**, and sets the dates per class: the schedule of each pertemuan (start, end, room) and the opening time and deadline of each tugas. Class A may have pertemuan 3 on Monday and class B on Wednesday.
- A student sees one timeline: the course-level items and those of their own class, in the order of the pertemuan, with the dates of their class.

### 5.3 Copy from an earlier academic year

A course can be copied from a previous academic year: the pertemuan, the materi (their current versions) and the tugas. **Never copied:** kiriman, marks, groups, extensions, attendance, announcements, access trails, dates. Everything arrives as `DRAF`. Files are not duplicated on disk: the copy points at the same dokumen. The copy is audited.

The exact form, approved by the owner with K2's plan (2026-11-30):

- **Key.** Course-level content belongs to a course **in one academic year**: every course-level row carries `course_id` + `academic_year_id`; class-level rows carry `class_id`.
- **Who.** The pengampu of the course and a superadmin. A pengajar cannot.
- **Source.** The same course only, in any earlier academic year in which it was prepared; the most recent is offered first.
- **When.** Only into the active year, and only while the target has no materi and no tugas, so that a copy never duplicates content. Until materi exist (K3) it can therefore be repeated, and it then replaces kind and title of the pertemuan; the old values go into the audit log.
- **What.** K2: number, kind and title of the pertemuan. K3 adds course-level materi (current version, not `ARSIP`, as `DRAF`, the same dokumen). K4 adds course-level tugas (`DRAF`, without dates). Class-level content, schedules and every date are never copied.
- **Proof.** The production roster has one academic year, so the copy cannot be tried there; it is proven by tests with several years in the test roster (`KONTRAK.md` §12, §25) until a second year exists.

## 6. Materi

| Topic | Rule |
|---|---|
| Kinds | `BERKAS` (PDF, PPTX, DOCX, XLSX, ZIP, pictures: JPEG, PNG, WebP), `TAUTAN` (YouTube, Google Drive, LokaKode, LokaUjian, any `https` address), `TEKS` (short Markdown) |
| Size | **At most 50 MB per file.** Anything larger (video, datasets) is shared as a link. The refusal says so |
| Status | `DRAF`, `TERBIT`, `ARSIP`. A draft is invisible to students |
| Publishing | at once, or **scheduled** for a date and time; a scheduled materi becomes visible to students at that moment by the server's clock, without anyone acting |
| Versions | Replacing the file keeps the old version; students see the newest, from the moment it is uploaded. Staff see the list of versions and can download each |
| Preview | PDF and pictures open in the browser; every other type is downloaded (§11, §18 point 9) |
| Access trail | Per materi, for staff who may see the class: "X of Y students have opened it", and who has not. First and last opening are stored per student. *Opened* means: the file was answered to the student, the link was followed through LokaKelas, or the page of a text was shown. Y is the students who are `AKTIF` in the class now; staff are not recorded |

- Markdown is rendered as in LokaUjian: raw HTML is shown as text, never executed. Text direction follows the content (`dir="auto"`).
- A link is stored as typed and opened in a new tab with `rel="noopener noreferrer"`. Only `https` is accepted.
- A materi is never deleted; removing it from view sets `ARSIP`. A published or scheduled materi can be pulled back to `DRAF`, and an archived one restored to `DRAF`; each is audited.
- Refused as a file, with advice to use a ZIP or a link: old Office files (`.ppt`, `.doc`, `.xls`), Office files with macros, GIF, and anything else outside the list.

## 7. Tugas

| Topic | Rule |
|---|---|
| Form of a kiriman | per tugas: file upload (one or several), a text answer, or both |
| File size | **At most 20 MB per file.** A larger file is refused with the advice to send a **link** instead (Google Drive, GitHub). A kiriman may always carry a link. The link is stored as typed with the server's time |
| Allowed types | per tugas, a white list (for example PDF only); the type is decided from the content, not the name (§11) |
| Deadline | the **server's** time, never the browser's. Each class has its own opening time and deadline |
| Late | per tugas: refused, or accepted with the mark **Terlambat** until a final cut-off; after that refused |
| Extension | per student, by whoever may run the class, with a new deadline and a reason; audited |
| Resubmission | allowed until the deadline (or the student's extended deadline). Every version is kept; the **last** one is marked |
| Marking | a number on the scale of the tugas (`skor_maks`), feedback text, optionally one feedback file. No rubric |
| Release | marks are hidden until whoever may run the class releases them, per tugas per class; a release can be withdrawn. Both are audited |
| Mode | `INDIVIDU` or `KELOMPOK`, set per tugas (§8) |
| Plagiarism check | none |

- One rule decides whether a kiriman is accepted, written once: the tugas is published and open for the student's class, and the server's time is before the deadline that applies to that student (class deadline, or their extension), or before the late cut-off when late work is accepted. *Terlambat* is derived from the time of the kiriman and the deadline that applied, and stored with it.
- A kiriman is complete or absent: files are checked and stored first, then the row is committed. A failed upload leaves the previous version in force and tells the student so.
- After the deadline a student can read their own kiriman and cannot change it.
- A student sees for each tugas: not handed in, handed in (when, which version), late, and — only after release — mark and feedback.
- Staff see per class: not handed in, handed in, late, marked; the marking panel; the ZIP and CSV of §12.
- A mark can be changed after release; the old and new value are audited.
- A tugas with a kiriman is never deleted, only archived; its form and scale are locked once the first kiriman exists.

**Settled with the plan of stage K4 (owner, 2026-12-03); the exact rules are `KONTRAK.md` §27:**

- A course-level tugas opens for a class only once that class has an opening time and a deadline, set by its pengajar or the pengampu. Before the opening time students do not see the tugas at all.
- At most 5 files per kiriman (set per tugas, 1–5), 20 MB each. Types: the eight types of materi (§11), narrowed per tugas; program code is handed in as a ZIP or as text.
- The text answer is Markdown, at most 20,000 characters. The tugas itself has no attachment: its instructions are Markdown.
- `skor_maks` is a whole number 1–1000 (default 100); a mark may have two decimals; feedback is plain text of at most 5,000 characters.
- A mark may be given to a student who handed in nothing. The mark belongs to student and tugas, not to a version; when the student hands in again afterwards, staff see that the mark was given on an older version.
- An extension replaces the deadline for that student, must be later than the class's deadline, and may be given after the deadline passed. Work after an extended deadline is late only while the class's cut-off is still ahead.
- A student cannot withdraw a kiriman, only replace it before the deadline.
- Copying a course into a new year (§5.3) takes its course-level tugas along as drafts without any dates.

## 8. Tugas kelompok

Settled: there are group assignments, and groups are formed by students or by the lecturer.

| Topic | Rule |
|---|---|
| Set kelompok | Groups are stored as a **set** per class (for example "Kelompok proyek akhir"), so that one set serves several tugas. A group tugas chooses one set per class |
| Formed by the lecturer | The lecturer creates groups and puts members in, or uses **automatic random** grouping with a given size and then adjusts |
| Formed by students | The lecturer opens registration: minimum and maximum size, maximum number of groups, and a **closing time**. A student creates a group or joins one that is not full, and can leave before the closing time. At the closing time the set is **locked** |
| After the lock | Only staff move members. Students without a group are listed as *belum berkelompok*, to be placed by the lecturer or distributed at random with one button |
| Ketua | optional; chosen by the lecturer or by the members. A label only, no extra right |
| Kiriman | **One per group.** Any member can hand in or replace it before the deadline; all members see the same kiriman; every version records who sent it |
| Deadline and extension | per group |
| Mark | One mark for the group, which reaches every member. The lecturer can **adjust the mark of one member** with a reason, which is stored and audited |
| Roster changes | A student who moves class or leaves the roster stays recorded in the group for every tugas already handed in; for later tugas they are out of the set |
| Export | the CSV carries the group's name; the ZIP names files `NamaKelompok_namaasli` |

- A student is in at most one group of a set. The size limits are enforced by the database transaction that adds a member, so two students joining the last place at the same moment cannot both succeed.
- A student of the class who is in no group of the set cannot hand in a group tugas; the page tells them to ask the lecturer.
- Membership is history: leaving or being moved closes one row and opens another; nothing is overwritten.
- No peer assessment.

Settled by the owner on 2026-12-04 ("approve all" of the K4b plan; `DECISIONS.md`), and built as `KONTRAK.md` §29:

- Sets and groups are made by any staff who see the class. A course-level tugas may be a group tugas: each class chooses its own set when it sets its times, and the tugas does not open for a class without a set.
- Individual ↔ group can be changed only while the tugas has no kiriman; the set a class uses for a tugas only while that class has no kiriman for it.
- **The members of a group for one tugas are fixed at the group's first kiriman (or first mark).** A member moved afterwards leaves the kiriman and the mark with the old group and its members of that time, and counts in the new group only for tugas not yet handed in. A student who joins a group after its first kiriman, or the class after the lock, is *belum berkelompok* for that tugas until staff place them.
- A member's mark is the adjusted value if there is one, otherwise the group's. An adjustment is an absolute mark (0 to the maximum) with a required reason.
- Random grouping takes a group size, spreads the remainder over the groups, and distributes only students who are in no group.
- The ketua is chosen by staff, or by any member before the lock; a label only.
- Groups made by staff are named "Kelompok 1, 2, …" and can be renamed by staff; a group made by a student is named by its creator (1–60 characters, unique in the set). An empty group is kept, never deleted.
- A member sees the names of their own group. While registration is open students see the names and sizes of the groups of the set, never the members of another group.
- The minimum size is shown to students as a rule and is not enforced by the system; the maximum size and the maximum number of groups are. Staff are not bound by either.

## 9. Pengumuman

| Topic | Rule |
|---|---|
| Target | one class, all classes of one course, or one pertemuan of a class |
| Content | Markdown, optional attachments (files as materi, at most 50 MB each) |
| Publishing | at once or scheduled; can be pinned to the top |
| Notification | a badge inside LokaKelas. **No email.** The Portal badge is not built in K5: owner's decision of 2026-12-04, it comes with K7 when the host opens (§18 point 5) |
| Read | staff see how many students have read it |

- An announcement to one class is invisible to every other class, in lists, badges and addresses.
- "Read" is recorded when the student opens the announcement. The badge counts published, unread announcements of the student's classes and disappears when they are read.
- The student's list of classes also carries a badge for tugas that are open and not handed in.
- An announcement is never deleted; removing it archives it. Editing a published announcement keeps the earlier text in the audit log.

Settled with the K5 plan (owner, 2026-12-04; the contract is `KONTRAK.md` §28):

- **Who:** an announcement for all classes is written and changed by the pengampu and the superadmin; one for a class or a pertemuan by the staff who see that class. A pengajar reads course-level announcements and sees the count of their own classes.
- **Read** = the page or one of its attachments was answered to a student of the class; the first time is kept. Staff are not readers. Staff see "X of Y" over the students active in the class now, with the names of who has and has not read. A student moved to another class sees the new class's announcements as unread and no longer reaches the old class's.
- **List:** title, author, time, pin and unread mark; the text only on the announcement's own page. Pinned first, at most 3 pinned per class and 3 per course; archiving removes the pin; a scheduled announcement may be pinned.
- **Attachments:** at most 5, 50 MB each, the types and rules of materi; added and detached after publishing with an audit row; a detached file is never deleted. No pictures inside the text.
- **Status** as materi: draft, published, scheduled (published with a later time), archived; back to draft and restore exist. Edit in any status; students see "Diubah" with the time; an edit does not make the announcement unread; the level is fixed at creation.
- **Badge:** for a mahasiswa only, in the LokaKelas navigation and on each class card. The tugas badge counts tugas that are visible, still accept a hand-in from this student (on time or late, extensions included) and have no kiriman.
- **Year copy:** announcements are not copied and do not block a copy. **`/data-saya`:** the announcements a user opened, and for staff those they wrote.

## 10. Presensi

| Topic | Rule |
|---|---|
| Way | **By the lecturer, by hand.** No QR, no self check-in |
| Status | `HADIR`, `TERLAMBAT`, `IZIN`, `SAKIT`, `ALPA` |
| Sheet | One *lembar presensi* per class per pertemuan, holding the `AKTIF` students of the roster at the moment it is opened; its date is chosen at opening and is never in the future. Button **Tandai semua Hadir** fills only students without a status, then the lecturer changes those who are not; an optional short note per student (plain text, at most 100 characters) |
| Izin, Sakit | recorded by the lecturer. There is **no upload of a doctor's letter and no diagnosis**: the note for *Sakit* is "Sakit". Where the study programme demands a letter it is handed over outside LokaKelas |
| Correction | A pengajar can change a sheet for 7 days after its date (§17 point 4); afterwards only the pengampu or a superadmin. **Every change is stored**: who, when, from what to what |
| Recap | per student and per class. **Percentage = (`HADIR` + `TERLAMBAT`) ÷ 16**; `IZIN` and `SAKIT` lower it like `ALPA` and are shown separately. A mark where it is below the threshold of the course, shown to staff and to the student (§17 point 5; `KONTRAK.md` §30) |
| Student | sees their own recap, never anybody else's |
| Export | CSV of the recap per class (§12) |

- A student who joins the class after a sheet was opened is added to it when the sheet is next opened, with no status until the lecturer sets one. A student who has left keeps their rows.
- The recap of a student covers the course: rows written in a former class of the same course and year count.
- The sheet is usable on a phone: one row per student, large targets, saved per change with a visible state, no horizontal scrolling at 360 px.
- Attendance is evidence in disputes. No endpoint deletes a row of a sheet or of its history.

## 11. Files

- **Storage.** Every uploaded file is one *dokumen*: a random name never derived from the upload, on a volume **outside the web root**, with its original name (as text only), SHA-256, type and size in the database. A file is written once and never changed or deleted. The path to storage goes through one interface in the code, so that an old academic year can later be moved to cold storage without changing callers.
- **Not mounted elsewhere.** The volume is mounted in the `lokakelas` container only — never in another app, and above all never visible from a judge container or readable by the judge worker (§19).
- **Type from content.** The type is decided from the content (`finfo` and the file's own header), never from the name or the browser's MIME type. A file whose content is not on the white list of the materi form, or of the tugas, is refused. Office files are ZIP containers and are recognised as such by their content.
- **Never executed, never static.** No file of the volume is answered by the web server as a static file. The only way out is a controller that checks the right with the policy layer in the query and then answers the file with `X-Content-Type-Options: nosniff` and `Cache-Control: private, no-store`.
- **Attachment by default.** `Content-Disposition: attachment` for every type except PDF and pictures (JPEG, PNG, WebP). GIF, SVG and HTML are not accepted at all (K3).
- **Pictures** — every picture uploaded as a materi (K3), and later those shown inside an announcement — go through the picture pipeline of `KONTRAK.md` §16 and §20: decoded and written anew, at their original pixel size, so they carry no metadata. Other files are stored as uploaded (§18 point 4).
- **Limits.** Materi and announcement attachments 50 MB per file, kiriman and feedback files 20 MB per file. A file above the limit gets a sentence that names the limit and suggests a link. The limit is enforced at every layer — the edge, PHP and the app (`KONTRAK.md` §10 "Upload limits").
- **Quota** (**not built in K3**; the owner's decision with K3's plan — K3 records size and course on every dokumen so that it can be computed later). A quota per course, set by the superadmin. The superadmin's dashboard shows space used per course and in total, free disk space, and a warning at 80 % of a quota. A full quota refuses new materi of that course with a clear message; **it never refuses a student's kiriman** (§17 point 6).
- **Who gets a file:** staff who may see the class or course it belongs to; a student for a published materi or announcement of their class, for their own kiriman or that of their own kelompok, and for the feedback file of their own released mark. Everything else is the same 404.

## 12. Exports

- **CSV of marks** per tugas per class, and per class over all tugas: class, nomor induk, name, group name (group tugas), status, time of the last kiriman, late, link (if any), mark, adjusted mark and its reason, feedback. Written as LokaUjian writes CSV (`SPEC-LOKAUJIAN.md` §12): UTF-8 **with BOM**, CRLF, separator chosen at download (semicolon by default), decimal sign following it, and a leading apostrophe for a cell that begins with `=`, `+`, `-`, `@` or a tab.
- **ZIP of all kiriman** of a tugas for a class: the last version of each student, files named `NIM_Nama_namaasli`, for a group tugas `NamaKelompok_namaasli`. Names are made safe for a file system; two files that would get the same name are numbered. A kiriman that is only text or a link is included as a small text file. The ZIP is streamed, not built in memory.
- **CSV of attendance** per class: one row per student, one column per pertemuan, totals per status and the percentage.
- Every export is audited: who, what, row or file count. Times are Asia/Jakarta. Marks appear in an export whether or not they are released; exports are staff actions.
- **Export of a user's own data**, as in the other apps (`KONTRAK.md` §14, `GET /data-saya`): a student's kiriman (times, versions, text, links, file names and sizes), their groups, their released marks and feedback, their attendance, and which announcements and materi they opened. Never anything of another person.

## 13. Audit and personal data

- Append-only audit log in LokaKelas's schema, written in the same transaction as the change: publishing and archiving of materi, tugas and pengumuman; copy of a course; deadlines changed; extensions; marks set, changed, adjusted per member, released, withdrawn; groups formed, locked, members moved; attendance corrections; quota changes; every export. Each row holds who, what, when, and the value before and after. The superadmin has a filterable page. No endpoint changes or deletes an audit row.
- **No permanent delete** of a materi, a kiriman, a mark, an attendance row, a dokumen or an audit row. What is removed from view becomes `ARSIP`.
- Kiriman and attendance are personal data and may be assessment records. The retention period must be decided before the first real use and written into the Portal's privacy text (§17 point 7). Health data is not collected (§10).
- The Portal's privacy text names what LokaKelas stores before the host opens (K7).

## 14. Non-functional

`SPEC.md` §16 applies. In addition, with what was measured on the server on 2026-11-29:

**Disk.** One disk of 145 GB: 58 GB used, 87 GB free. `BACKUP_DIR` is on the same disk.

**Backups today.** 55 backups (2026-11-15 to 2026-11-29) hold 216 MB together; one backup is about 7.8 MB (dump 6.1 MB, the two picture volumes 1.7 MB). The nightly backup runs at 02:00 server time and keeps 14 days; more are made by hand before deploys.

**One semester of LokaKelas**, estimated: 236 students × about 10 tugas × about 5 MB ≈ 12 GB of kiriman, plus materi and old versions, assumed 2 GB — about **14 GB of files**. Uploaded files (PDF, Office, ZIP) do not shrink under gzip.

- The files themselves fit: 14 GB of 87 GB free.
- **They do not fit if they are backed up the way the picture volumes are** (a full archive in every backup): 14 nightly copies of 14 GB are about 196 GB. The disk would be full when the files reach about 5.8 GB — around week 6 or 7 of 16 at even growth, sooner with the backups made before deploys. This is §18 point 1; the owner's answer of 2026-11-29 is the next line.
- **Settled:** files are stored once in the backup and backed up incrementally, which costs about twice their size on this disk: about 28 GB for the first semester. **No copy goes off the server automatically** (the owner's decision at K1's plan, replacing the earlier answer): he downloads the backup folder and the file store by hand from time to time, and `infra/backup.sh` reminds him at every run. Until he does, data and backups share one disk.
- Docker holds about 33 GB that is not in use (build cache, orphaned volumes, old images). Nothing was removed.

**MySQL connections.** The server runs with `max_connections = 500` (since LokaUjian U6; `infra/smoke.sh` check 19), not the default 151. Measured: 4 connections at rest, a peak of 17 in the 35 hours since MySQL last started, 265 in the load test of 250 LokaUjian students. A request of LokaKelas holds up to three connections (own schema, `identity_reader`, `roster_reader`), so its 150 Apache workers can ask for 450. A deadline rush of one cohort of the size of that load test leaves about 235 free. An exam of that size **and** such a rush together would ask for about 530. Therefore:

- A large deadline is not set for the time of an exam or of a LokaKode class. LokaKelas cannot see the schedules of the other apps (nothing is shared), so this is a rule for lecturers, stated on the deadline form, until the load test of K7 says more.
- The limit of 500 stays; `infra/smoke.sh` keeps failing below it.

**Everybody uploads at the deadline.** The gate of K7 is a load test of uploads near a deadline at cohort size (about 110 students at once, files of several MB), with no kiriman lost: every upload the server confirmed is on disk with the SHA-256 stored for it. An upload is confirmed only after the file is on the volume and the row is committed.

**Other.**

- Rate limits protect the upload endpoints per user without refusing a normal student.
- A deploy during the last hour before a deadline needs the owner's explicit word.
- Backup and the documented restore test cover the `lokakelas` schema **and the files**; the restore test checks every dokumen row against its file (size and SHA-256).
- Maintenance page until the owner opens the host (`infra/pemeliharaan.sh lokakelas on|off`).
- Student pages work on a phone as on a desktop. Lecturer pages are built for a desktop first, except the attendance sheet (§10).
- Interface in Indonesian (default), English and Arabic (mirrored), dark mode. Content is shown as written.
- Tests follow `CLAUDE.md`: real MySQL, Redis, LokaAuth and HTTP; real files on a real volume; the judge isolation test that proves the volume cannot be reached runs a real hostile program and is never skipped.

## 15. Stages

One stage per working session, a plan first, and a gate done by the owner in a browser. Tags are `lokakelas-k<n>`. Every stage ends with `infra/smoke.sh` passing and an entry in `PROGRESS.md`. Gates are those of `LOKAKELAS-PLAN.md` §10, unchanged: nothing in the repository makes one of them impossible.

| # | Stage | Gate |
|---|---|---|
| K0 | **Prerequisites.** P2–P4, the remaining decisions (L3, L7–L10), disk and backup check | The roster is in the core (A2 marked); decisions recorded; the storage estimate is sufficient |
| K1 | **Contract and skeleton.** Additions to `KONTRAK.md` (§19: host, schema, MySQL users, roster views, environment variables, file volume), skeleton of `apps/lokakelas` behind the maintenance page, added to Caddy, deploy, smoke and backup | The maintenance page shows over HTTPS; smoke test passes with the new checks; the file volume is not visible from a judge container |
| K2 | **Access and structure** (§3, §4, §5). Login, roles and class scope from the roster, pertemuan and schedule per class, copy from an earlier year | A pengajar sees only their own classes; another class's id in the URL is refused; a student sees only the classes they are enrolled in |
| K3 | **Materi** (§6, §11). Safe upload, links, text, scheduled publishing, versions, preview, access trail | The owner uploads a PDF, a PPTX and a link; a scheduled materi appears on time; a file cannot be opened through a direct URL without the right |
| K4 | **Tugas** (§7, §12). Deadline per class, late, extension, resubmission, kiriman as a link, marking, release, ZIP, CSV | A test student hands in before and after the deadline with the result the policy says; a 21 MB file is refused with the advice to send a link; a mark is not visible before release; the CSV opens correctly in Excel and carries the links; the ZIP holds correctly named files |
| K4b | **Tugas kelompok** (§8). Set kelompok, formation by the lecturer (by hand and random) and by students (registration, closing time, lock), one kiriman per group, group mark and adjustment per member | Three test students form a group themselves; a fourth member is refused when the maximum size is 3; after the lock a student cannot leave; one member hands in and the others see the same kiriman; a student outside the group cannot open it; the adjustment of one member's mark is recorded with its reason |
| K5 | **Pengumuman** (§9). Targets, schedule, pinning, badge in the app (the Portal badge moved to K7, §18 point 5), read count | An announcement to one class is not visible to another class; the badge disappears after reading |
| K6 | **Presensi** (§10). Manual sheet per pertemuan, *Tandai semua Hadir*, recorded corrections, recap, threshold, export | The lecturer fills one pertemuan on a phone in a short time; another pengajar cannot open the sheet of this class; a correction after the window is possible only for the pengampu and is recorded; the recap matches a count by hand |
| K7 | **Readiness** (§14). Full cross-class access test, load test of uploads near a deadline, restore of a backup including files, review of the three languages and of the phone layout, maintenance page off | All tests pass; one class uses LokaKelas for one whole pertemuan before all classes do |

The order K3–K6 is settled: materi, tugas (K4 individual, K4b group), pengumuman, presensi. On the owner's order of 2026-12-04 K4b is built in the session of K5, after the announcements and with a plan of its own (`DECISIONS.md`); it is built on branch `k5-lokakelas` and described in `KONTRAK.md` §29.

**Where K0 stands on 2026-11-29:**

| Part of K0 | State |
|---|---|
| P4, roster in the core | **Done.** Tags `tahap-a1`, `tahap-a2`; all four apps run commit `217b141` |
| L3, L7, L8, L9, L10 | Accepted as proposed in the plan (the owner's instruction for this specification); applied in §16 |
| Disk and backup check | **Done**, figures in §14. The estimate is sufficient for the files and **not** for their backup by the present method (§18 point 1) |
| P2, attendance threshold and the rules for Izin/Sakit | **Settled 2026-12-05** (§17 point 5) |
| P3, retention of kiriman and attendance | **Open** — the owner's (§17 point 7) |

P2 is needed before K6 and P3 before K7; neither blocks K1. The backup of files (§18 point 1), the upload limit (§18 point 2) and the change to LokaAuth (§18 point 3) were answered by the owner on 2026-11-29; **K1 can start.** Still open and needed later: course content per academic year (§18 point 6) before K2, the Portal badge (§18 point 5) before K5.

## 16. Decisions applied

| # | Settled as | Where |
|---|---|---|
| L0 | Order of building: materi → tugas → pengumuman → presensi (*Ditetapkan*) | §15 |
| L1 | Attendance is entered by the lecturer by hand (*Ditetapkan*) | §10 |
| L2 | No QR attendance, so no safeguard for it (dropped) | §1 |
| L3 | No malware scanner in the first version; files are never executed and are downloaded as attachments | §1, §11 |
| L4 | No email; badges in the app and on the Portal only (*Ditetapkan*) | §9 |
| L5 | Materi 50 MB, kiriman 20 MB per file; anything larger is a link (*Ditetapkan*) | §6, §7, §11 |
| L6 | Group assignments exist; groups are formed by students or by the lecturer (*Ditetapkan*) | §8 |
| L7 | No rubric in the first version; a mark and feedback | §7 |
| L8 | No shared definition of pertemuan; LokaKelas keeps its own list | §2, §5.1 |
| L9 | A student sees their own attendance recap | §10 |
| L10 | Student pages on a phone equal to the desktop; lecturer pages desktop first, the attendance sheet comfortable on a phone | §10, §14 |
| P1 | No connection with SIAKAD or any official campus system (*Ditetapkan*) | §1 |
| P4 | The roster is read from the core from the first day | §4 |

## 17. Points settled in this file, for the owner to confirm

`LOKAKELAS-PLAN.md` does not answer these, or leaves them to the owner. Each is written into the sections above as the simplest behaviour that satisfies the plan; each is the owner's to overrule before the stage named.

| # | Point | Written as | Before |
|---|---|---|---|
| 1 | Malware scanning (L3) | None. Stated on the instructions for lecturers as a limit (§1). **K3:** the upload form says so | K3 |
| 2 | Things that happen at a time (scheduled publishing, deadlines, lock of a set, correction window) | Derived from the server's time on every request; no scheduler container (§2). **Confirmed by the owner on 2026-11-30 (K2's plan)** | K2 |
| 3 | Who may do what between pengampu and pengajar | Course-level items are the pengampu's; a pengajar adds and changes only class-level items of their own class, and marks, extends, releases, groups and announces for their own classes (§3). **Confirmed by the owner on 2026-11-30 (K2's plan).** In K2: a pengajar sets the schedule of their own classes and cannot change kind or title of a pertemuan, prepare a course or copy it | K2 |
| 4 | Correction window of attendance | 7 days after the date of the sheet for a pengajar; afterwards the pengampu or a superadmin (§10). The plan gives 7 days as an example | K6 |
| 5 | **P2 — attendance threshold** and how Izin and Sakit count | **Settled by the owner 2026-12-05.** A threshold per course per academic year, a whole number 1–100, empty until the pengampu sets it, no mark while it is empty, not copied to a new year. Present = `HADIR` and `TERLAMBAT`; **`IZIN` and `SAKIT` lower the percentage**; the percentage is measured against **16** pertemuan, so it starts at 0 and rises through the semester (§10, `KONTRAK.md` §30) | K6 |
| 6 | A full quota | Refuses new materi of that course, never a student's kiriman (§11). **Deferred at K3's plan (2026-12-01):** no quota yet | later |
| 7 | **P3 — retention** of kiriman and attendance | **Open.** Until decided, nothing is removed, as in LokaUjian (§13) | K7 |
| 8 | Which accounts get `lokakelas` access | **Answered by the owner on 2026-11-29:** superadmin and dosen accounts; later the same day: **mahasiswa too** — so every account, as in LokaUjian. Granted in K2, not before. **K2 (2026-11-30):** all accounts, the suspended one included; existing accounts through `akses:beri lokakelas`, new accounts through the defaults of import, form and `akun:superadmin` (`KONTRAK.md` §3, §13) | K2 |
| 9 | Links | `https` only, stored as typed, opened in a new tab (§6, §7). **Confirmed by the owner's rules for K3 (2026-12-01)**, with `rel="noopener noreferrer"` and no user name or password inside the address | K3 |
| 10 | What is marked when there are several versions | The last kiriman before the deadline that applied; a late one only where late work is accepted (§7) | K4 |
| 11 | Changing a mark after release | Allowed, audited with old and new value (§7) | K4 |
| 12 | A student without a group at a group tugas | Cannot hand in; told to ask the lecturer (§8) | K4b |
| 13 | A student who joins a class after a sheet was opened | Appears on the sheet with no status until the lecturer sets one (§10) | K6 |

## 18. Konflik dengan kode yang ada

Points where an accepted *Usulan* of the plan, or a figure in it, does not fit what exists in the repository or on the server on 2026-11-29. They are listed for the owner and **not resolved here**. Where a section above depends on one, it says so.

| # | The plan says | What exists | Consequence |
|---|---|---|---|
| 1 | §5: "Cadangan mencakup berkas, bukan hanya basis data" | `infra/backup.sh` writes each media volume as a **full** `tar.gz` into every backup (through `docker exec <app> tar`), 14 days kept, on the same disk as the data; `infra/uji-restore.sh` hashes the whole live volume | At about 14 GB of files this method needs about 196 GB of 87 GB free (§14). Files need another way of backup (stored once, incremental) or another place. Also: data and backups share one disk. **Answered by the owner on 2026-11-29:** incremental, each file stored once, and a copy off the server. At K1's plan the owner changed the second half: **no automatic copy off the server; he downloads backups by hand** |
| 2 | L5: materi 50 MB, kiriman 20 MB, several files per kiriman | `infra/docker/app.Dockerfile`, shared by every app, sets `upload_max_filesize = 24M`, `post_max_size = 25M` (`max_file_uploads = 20`, `memory_limit = 128M`) | A 50 MB materi cannot reach the app, and two 20 MB files in one request are dropped by PHP before the app can answer. The limit must be raised for all apps or made per app. **Answered by the owner on 2026-11-29:** for LokaKelas only; the other apps keep 24 MB / 25 MB |
| 3 | §1, §4: login through Akun Lokandita | `identity.app_access.app` is `ENUM('portal','lokakode','lokaujian','lokasiber')`; there is no `SERVICE_TOKEN_LOKAKELAS`; `ALLOWED_HOSTS` does not hold the host; `KONTRAK.md` §16 says `lokakelas` "is not a value of `app_access.app`" | K1 needs a LokaAuth migration on the `identity` schema, a new token and a redeploy of `auth`. Not a LokaKelas-only stage. **Answered by the owner on 2026-11-29:** K1 may do it, at a quiet time and after a fresh backup |
| 4 | §4: "Jalur unggah aman yang sudah ada (tipe dari isi, encode ulang, metadata dibuang)" | It exists twice, as `App\Libraries\Gambar` in `apps/portal` and in `apps/lokaujian`, for JPEG, PNG and WebP only, and not in the shared package | It can serve pictures. A PDF, PPTX, DOCX, XLSX or ZIP cannot be re-encoded: such files are stored as uploaded, with their metadata. A third copy of `Gambar`, or a move into the shared package, is a choice |
| 5 | §2.4, §4: badge on the Portal, a card "Kelas saya" on `lokandita.com`; and §4: "Yang dibagikan ke aplikasi lain: tidak ada" | The Portal reads `identity` and its own schema only. The only channel between apps is app → LokaAuth on the `internal` network. `/beranda` of the Portal shows one card per app from `app_access` | A Portal badge needs something new in the contract (a read-only view for the Portal, or an internal endpoint of LokaKelas), which contradicts "nothing shared". K5 cannot build it without that decision. **Decided 2026-12-04: not in K5.** The Portal and the shared package were not changed; the badge is taken up in K7 together with the card becoming a link, and the recommendation then is an internal endpoint of LokaKelas, not a view |
| 6 | §2.1: content at course level; "salin dari tahun akademik sebelumnya"; §8: tables keyed by `course_id` | `roster_courses` has no academic year: a course is the same row every year; only `roster_classes` carries `academic_year_id`. There is one academic year in the roster | Course-level content keyed by `course_id` alone would be shared by every year, and there would be nothing to copy from. It needs `academic_year_id` next to `course_id`, or another rule. The copy can be proven only with test fixtures until a second year exists. **Answered by the owner on 2026-11-29:** "every new academic year new course can be created and copy materials from the previous academic year". Read by the agent as: course-level content belongs to a course **in one academic year**; a new year starts empty and its materials can be copied from the previous year. The exact form (key `course_id` + `academic_year_id`, who may copy, what besides materi is copied) is for K2's plan. **Settled with K2's plan on 2026-11-30:** §5.3 |
| 7 | §2.3a, §3: a moved student "membawa kiriman dan presensinya", stays in the group for work already handed in | The views give the current `class_id` only; `enrollment_moves` is outside the contract | LokaKelas must store the class on its own rows at the time of writing, and can show that a student is now elsewhere but not when or by whom they were moved |
| 8 | §5: "Tidak ada penghapusan permanen" | An empty class (no enrollment, no move history) can be deleted in Akun Lokandita; a reader app has no foreign key, so nothing protects what LokaKelas holds for it (`KONTRAK.md` §18) | Materi, schedule and announcements of a class without students can lose their class. LokaKelas must keep working (§4) |
| 9 | §2.2: "PDF dan gambar tampil di peramban" | Every app sends `X-Frame-Options: DENY`, `frame-ancestors 'none'` and `object-src 'none'` (`Lokandita\Auth\Filters\SecurityHeaders`) | A PDF cannot be embedded in a LokaKelas page. Opening it in a new tab with `Content-Disposition: inline` works; an embedded viewer would need a change in the shared headers |
| 10 | §2.4 pengumuman per class; §2.1 pertemuan 1–16 with titles | LokaKode already has class announcements and notifications (`SPEC.md` §14) and `lokakode.meetings`, 16 per course with titles | Two announcement lists per class in two apps, and meeting titles typed twice. L8 accepts the second; the first is not mentioned by the plan |
| 11 | §1: `LOKANDITA-BRAND.md`; "LokaSiswa"; "235 mahasiswa"; §6 P4 | The file is `docs/branding/LOKANDITA-BRAND.md`, where the host of LokaKelas is "by pattern, not yet confirmed" and its scope beyond materials is "proposed, not decided"; LokaSiswa is not in the lineup; the roster holds 236 students | The brand document lags behind the plan; figures in §14 use 236 |
| 12 | The request for this specification names `max_connections` 151 | The server runs with 500 (`infra/compose.yml`, `KONTRAK.md` §9, smoke check 19) | §14 is computed with 500. At 151 LokaKelas would not fit: the 250-student run of LokaUjian failed at that limit |

## 19. Tambahan KONTRAK.md

What stage K1 adds to `KONTRAK.md`, in the same commit as the code. **Applied in stage K1 (2026-11-29): `KONTRAK.md` now holds all of this, with the values K1 settled, and wins where the two differ.** The differences from the text below: the off-server copy is not built (the owner downloads by hand); PHP limits are 64 MB / 128 MB; disk thresholds 30 GB and 15 GB; the test file of the volume; check 26 looks at every existing container, not only running ones; the `dokumen` check of the restore test waits for K3, where that table is created.

**§1 Repository layout.** `apps/lokakelas/` — CodeIgniter 4, LokaKelas (`SPEC-LOKAKELAS.md`); `SPEC-LOKAKELAS.md` in the list of root documents; the shared package is used by five apps.

**§3 Identity.** `app_access.app` gains the value `lokakelas` (LokaAuth migration; approved by the owner, §18 point 3). It is run at a quiet time after a fresh backup, with `infra/deploy.sh auth`.

**§4 Authentication and public routes.** App name `lokakelas` for filter `masuk`; account routes from `Routes::akun()`. Public routes of LokaKelas: `/` (a short page with the way in; with a `lokandita_sid` cookie it redirects to `/beranda`), `/robots.txt` (disallows everything), `/healthz`, `GET /bahasa/{id|en|ar}`. Every page is `noindex, nofollow`.

**§5 Internal API.** LokaAuth holds `SERVICE_TOKEN_LOKAKELAS`; the audit log stores `app = lokakelas`. LokaKelas uses only `session/touch`, `session/revoke` and `session/prefs`; `POST /internal/password-reset` with its token is answered `403 {"error":"app_not_allowed"}`, as for LokaUjian.

**§9 Host, container, networks.**

| Item | Value |
|---|---|
| Public host | `lokakelas.DOMAIN` → container `lokakelas`, port 8080; `/internal` and `/internal/*` answered `404` by Caddy |
| Container name, image | `lokakelas`, `lokandita/lokakelas:<commit>` and `:aktif` |
| Networks | `edge`, `internal`, `data` |
| Maintenance flag | `infra/caddy/bendera/lokakelas.buka`; `infra/pemeliharaan.sh lokakelas on|off` |
| Other containers | none: no scheduler, no worker |
| `max_connections` | stays 500 |

**§9 File volume.**

| Item | Value |
|---|---|
| Volume | `lokandita_lokakelas_berkas` (Compose name `lokakelas_berkas`) |
| Mounted at | `/srv/berkas` in `lokakelas` — deliberately not `/srv/media`, which Apache's shared configuration serves under `/media/` |
| Mounted in | **`lokakelas` only** |
| Must NOT mount it | `auth`, `lokakode`, `portal`, `lokaujian`, `lokaujian-jadwal`, `caddy`, `mysql`, `redis`, every test container of another app, and **every judge container** (label `lokandita.judge=true`). The judge worker, a process on the host, must not be able to read the volume's directory, and never passes a mount to a container |
| Content | files named by random key only; written once, never changed or deleted; no file is answered as a static file |
| Tests | test containers have no volume; their `/srv/berkas` is the image's own directory |

**§10 Schema and MySQL users** (`infra/mysql-init.sh`).

| User | Rights |
|---|---|
| `lokakelas_app` (new) | all on `lokakelas`, `lokakelas_test`; nothing on any other schema |
| `identity_reader` (existing) | unchanged; LokaKelas uses it through `IDENTITY_READER_DSN` |
| `roster_reader` (existing) | unchanged; LokaKelas uses it through `ROSTER_READER_DSN`. **No new view and no new grant** |

**§18 Roster views read by LokaKelas.** The five contract views, with the columns of §4 of this file, which are those of `KONTRAK.md` §18 today:

| View | Columns |
|---|---|
| `roster_academic_years` | `id`, `label`, `starts_on`, `ends_on`, `status` |
| `roster_courses` | `id`, `code`, `name`, `owner_id` |
| `roster_classes` | `id`, `course_id`, `academic_year_id`, `name`, `archived_at` |
| `roster_class_teachers` | `class_id`, `user_id` |
| `roster_enrollments` | `id`, `user_id`, `course_id`, `academic_year_id`, `class_id`, `status`, `graduated_on` |

§18 names LokaKelas as the second reader app. `apps/lokakelas/tests/RosterTest.php` proves, as LokaUjian's does, that `roster_reader` reads the five views and nothing else and that `lokakelas_app` cannot touch the roster schema.

**§10 Environment variables.**

| Variable | Where | Note |
|---|---|---|
| `APP_URL`, `CONTACT_EMAIL`, `COOKIE_DOMAIN`, `PORTAL_URL` | lokakelas | as every app |
| `DB_DSN` | lokakelas | `MySQLi://lokakelas_app:<password>@mysql:3306/lokakelas` |
| `IDENTITY_READER_DSN`, `ROSTER_READER_DSN` | lokakelas | same values as LokaUjian |
| `REDIS_URL` | lokakelas | Redis DB **`4`** (0 lokakode, 1 auth, 2 portal, 3 lokaujian, 15 tests) |
| `AUTH_PUBLIC_URL`, `AUTH_LOGIN_URL`, `AUTH_INTERNAL_URL`, `AUTH_SERVICE_TOKEN` | lokakelas | as every client app |
| `SERVICE_TOKEN_LOKAKELAS` | auth | new secret |
| `ALLOWED_HOSTS` | auth | gains `lokakelas.lokandita.com` |
| `DB_PASSWORD_LOKAKELAS` | `infra/.env` | must equal the password inside `DB_DSN` |
| `LOKAKELAS_URL` | portal | only when the card becomes a link (K7), as `LOKAUJIAN_URL` did |

`apps/lokakelas/.env.example` is the list of required variables; `infra/buat-env.sh`, `infra/cek-env.sh` and `infra/lib.sh` (`KOMPONEN`, `APLIKASI`, public hosts) gain the app. No variable for the storage path or the upload limits: both are fixed by this contract.

**Upload limits.**

| Kind | Limit per file | Checked by |
|---|---|---|
| Materi, announcement attachment | **50 MB** | the app, with its own message |
| Kiriman, feedback file | **20 MB** | the app, with the advice to send a link |
| PHP (`upload_max_filesize`, `post_max_size`) | above the app's limits, so that a slightly larger file gets the app's message instead of being dropped | **for `lokakelas` only** (§18 point 2); `auth`, `lokakode`, `portal` and `lokaujian` keep `24M` / `25M`. The values, and how one image definition gives one app its own, are in K1's plan |
| Caddy | no request body limit today; none added | |

**§11 Deploy.** `infra/deploy.sh lokakelas` builds, migrates, starts and verifies the commit at `/healthz` like the other apps; `infra/tes.sh lokakelas` builds `lokakelas_test`, `lokakode_test` and `roster_test` in the production layout and serves `auth-tes` and `lokakelas-tes`.

**§11 New smoke checks** (numbers from 22):

22. `lokakelas.DOMAIN` answers over HTTPS — `503` in maintenance, `2xx`/`3xx` when open — and `/internal/anything` is `404`; the container reports the current `HEAD` at `/healthz` (checks 0, 1, 2 extended).
23. From inside `lokakelas`: `POST auth-internal:8080/internal/session/touch` with its token and a bogus `sid` answers 422 or 404-with-JSON, with a wrong token 401; `POST /internal/password-reset` answers `403 app_not_allowed` (checks 3, 4 extended).
24. Through `IDENTITY_READER_DSN` of `lokakelas`: `session_identity` can be read, `users` cannot. Through its `ROSTER_READER_DSN`: the user is `roster_reader`, each of the five views can be counted, `enrollments` and an `INSERT` into `roster_classes` are refused with 1142, and the DSN names the schema `roster` (checks 5, 13, 20 extended). Only counts are printed.
25. The way in, asked as in check 8: `GET /` without a cookie answers `200` with `noindex, nofollow` and a link to `/beranda`; `GET /beranda` redirects to `AUTH_LOGIN_URL` with `next` equal to that address.
26. **The file volume:** `/srv/berkas` of the running `lokakelas` container is the volume `lokandita_lokakelas_berkas`; **no other running container has that volume or its host directory among its mounts**; no container with the label `lokandita.judge=true` has any mount of it; `GET /berkas/anything` and `/media/anything` of `lokakelas` answer `403` or `404`, never a file.
27. The schema `lokakelas` exists; `lokakelas_app` has no privilege in any other schema.
28. The upload limits in the running `lokakelas` container are the ones this contract states, and `upload_max_filesize` in the running `lokaujian` and `portal` containers is still `24M`.
29. Free disk space is above a threshold, printed in GB — a warning line below it, a failure below a lower one (values set in K1).

Check 12 (brand files, card order) gains `lokakelas`; check 19 (500 connections) is unchanged. In addition, the judge's isolation tests (`infra/tes.sh judge`) gain one case: a real hostile program inside a judge container tries to read `/srv/berkas` and the volume's host path and fails.

**§11 Backup coverage.**

- `infra/backup.sh` dumps `lokakelas` with the other schemas, after `roster`, and includes `apps/lokakelas/.env`.
- **Files are part of every backup**: every file named by a `dokumen` row of the dump can be restored from that backup. The dump is taken first and files are never deleted, as with the picture volumes.
- **How the files are written** (§18 point 1, settled): **incrementally, each file stored once** — not as a full archive per backup. A file is written once under a random name and never changes, so a backup adds only the files that are new since the last one, and every backup still restores every file its dump names. The 14-day retention removes old dumps, never a file that a kept dump names.
- **A copy off the server** is not made automatically: the owner decided at K1's plan to download backups by hand. `infra/backup.sh` says in its output that the files have no copy outside this disk and names what to download.
- K1's plan gives the tool and the measured cost before writing it.
- `infra/uji-restore.sh` restores `lokakelas`, refuses any file whose name is not a random key, and checks every row of the restored `dokumen` table against its file (size and SHA-256). It fails when a table whose rows are never deleted (`kiriman`, `presensi`, `dokumen`, `log_audit`) holds more rows in the backup than live.
- `docs/RESTORE.md` gains the section for LokaKelas's files.

**§14 Own-data export.** LokaKelas answers `GET /data-saya` and `POST /data-saya/unduh` (from the stage that first stores personal data, K3); the Portal's `/data-saya` links to it for a user with `lokakelas` access.

**§16 App list.** `lokakelas` stays `segera` in `apps/portal/app/Config/Aplikasi.php` until K7, when it becomes `aktif` with `alamat = LOKAKELAS_URL`.

**§12 Tests.** Redis DB `15`, schemas ending in `_test` only; roster rows written as `auth_app` through `TES_ROSTER_TULIS_DSN` with `Lokandita\Auth\Testing\RosterFixtures`; uploads are real files sent over real HTTP to `lokakelas-tes`; the matrix test fails when a route registered in `Config/Routes.php` is missing from it.
