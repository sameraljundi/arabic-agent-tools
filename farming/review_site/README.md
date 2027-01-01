# Syrian farming guide: open site and expert review

## Open site (added 2027-01-01)

The site is now the one home for the project's work. Anyone can open these pages without signing in:

| Page | What it shows |
|---|---|
| `/` | Home: search, sections, how to help |
| `/q`, `/q/{id}` | Q&A (v3.1) with search (loose Arabic spelling), topic chips, safety filter, expert status, photos, sources |
| `/crops`, `/crops/{id}` | 56 crop and tree cards; each fact has its own ✓ / ✎ |
| `/photos` | Photos attached to the Q&A and cards, filterable by location, plus the image bank counts |
| `/data?kind=dataset|organisation|reference` | Datasets catalogue (225), organisations (221), reviewer reference shelf (42), from `../landscape/` |
| `/data/new` | Suggest a new dataset or organisation |
| `/guides`, `/guides/{slug}` | Satellite mapping guide, image bank README, image datasets checked (rendered from the repo's Markdown) |
| `/about` | How corrections work, privacy |

**How visitors help.** Every answer, card fact, dataset and guide has two big buttons: «✓ صحيح» (one tap, counted once
per browser) and «✎ فيه خطأ» (a short form: quick "what's wrong" chips, one line of explanation or an edit of the text
itself, optional source, optional role and name). Datasets and guides also take comments. After sending, a thank-you
page offers the next question and, for a confirmation, an optional "who are you" tap.

**Nothing is published until a reviewer accepts it.** Everything lands in `/queue` (reviewers only), newest first,
text before confirmations. A reviewer accepts (and can edit the text that will be published), rejects, or reopens;
pending confirmations can be accepted in one go. Other reviewers can agree or disagree with a decision. A correction to
a **safety-critical** answer is shown only after a second reviewer agrees. An accepted correction is shown as the answer
with «صُحّح بعد مراجعة مختص» and the original under a fold; it stops showing if the underlying text changes on
re-import. Accepted suggestions become catalogue items marked «اقترحه زائر وقبله مراجع». Dataset files are not
changed: fold accepted corrections into the next dataset version using the export (`/admin/feedback.csv|jsonl`).

**Spam protection.** CSRF token, a hidden honeypot field, a signed form time (forms sent in under 2 seconds are
dropped quietly), at most 3 links per message, and in-memory rate limits (per visitor address: 6 text messages per
10 minutes and 30 per day, 40 confirmations per hour; site-wide flood caps). Addresses are never stored.

**Privacy.** No email or phone is asked for. Name and role are optional and shown to reviewers only; published
corrections show the role without the name. Pages send `noindex` unless `PUBLIC_INDEXING=1` is set.

New tables (`catalogue_items`, `public_feedback`, `public_feedback_votes`) are created at start-up; the catalogue files
are listed in `data/auto_import.txt`. Tests: `tests/test_public.py`.

---

# Expert review (reviewers)

A small Arabic, right-to-left website where invited farming specialists (agronomists, vets)
review the Syrian farming Q&A collection and approve, correct or reject each entry.
Research agents can attach notes through an API; those notes are shown to reviewers but
never count as a verdict.

Stack: Python 3.13, FastAPI, server-rendered Jinja pages (no JavaScript needed), SQLAlchemy,
Postgres in production (Neon), SQLite for local runs. Pages are about 15–20 KB and use system
fonts only, so they load on a phone with a weak connection.

## What reviewers see

1. **Sign in** with a personal link the admin sends them (WhatsApp, SMS, email). The link
   pre-fills their code; they tap «دخول». No passwords. Only a SHA-256 hash of each code is
   stored, and the admin can issue a new code or switch a reviewer off at any time.
2. **Question list** with filters: topic, safety-critical, status (unreviewed, needs a second
   approval, approved, needs edit, rejected), "not reviewed by me yet", and text search.
   Safety-critical entries are listed first.
3. **One entry per page**: Syrian-dialect question, MSA answer, sources, flags, any extra
   fields from the file (e.g. `source_note`), then the review form: موافقة / تحتاج تعديل / رفض,
   an editable copy of the answer, a comment, and their specialty. After saving, a link takes
   them to the next entry they haven't reviewed.
4. **Dashboard** with counts by status, safety-critical counts and per-topic counts.

## Status rules

Only each reviewer's newest verdict counts, and only if it was made on the entry's current
text. If an entry's question or answer changes on re-import, earlier reviews are kept but
marked "on an older version" and stop counting.

| Status | Rule |
|---|---|
| مرفوضة (rejected) | any counted verdict is reject |
| تحتاج تعديل (needs_edit) | otherwise any counted verdict is needs edit |
| معتمدة (approved) | otherwise approvals ≥ required: **2 different reviewers** for `safety_critical`, 1 otherwise |
| تحتاج موافقة ثانية (needs_second) | at least one approval, fewer than required |
| بانتظار المراجعة (unreviewed) | no counted verdicts |

## Pictures, knowledge items and crop cards (added 2027-01-01)

- **Pictures on an entry.** An entry's `images` (Q&A v3, `../qa/v3/`) are shown under the answer with the credit, licence (and a warning when it is non-commercial or no-derivatives), a location badge (من سوريا / من الجولان السوري / ليست من سوريا / الموقع غير معروف), place, coordinates, date, how the location is known, links to the photo page and GBIF record, and any note for the reviewer. Pictures are linked from iNaturalist's open-data store, not copied, so the credit and licence stay with the source and nothing is stored on Render.
- **Each picture is judged on its own**, separately from the answer: مناسبة (approve) / غير مناسبة (reject) / تحتاج تدقيق (flag), with a reason required for reject and flag. The newest verdict per reviewer counts; one reject makes the picture rejected. Stored in `item_reviews` (created automatically at start-up).
- **Knowledge items** (`knowledge_items` in an entry, e.g. `source_type: local_farmer_knowledge` with `needs_reviewer_check`) are reviewed the same way.
- **Reference material** beside each entry: its sources with the source note, `reference_links` (e.g. related crop cards) and the crop cards that list the entry in `related_qa_ids`.
- **Filters** on the entries list: source type (including "needs reviewer check"), and pictures (has / none / not yet reviewed / by location). The dashboard counts pictures by review status and location.
- **Crop cards** (`../crop_cards/*.jsonl`): the admin imports them from the admin page (or `python -m app.cli import-cards FILE`). `/cards` lists them, filterable by source type and review flag; each card page shows every fact with its source types, confidence and review flag, and reviewers confirm or reject single facts and pictures (`card_item_reviews`). A fact's id is its section plus a hash of its text, so an edited fact needs a fresh review. Related Q&A entries are linked both ways.
- **The live site keeps itself in step with the repo.** In production, start-up re-imports the files listed in `data/auto_import.txt` (Q&A v3 and the crop cards), reading them from the repo checkout or, if the host only has this folder, from GitHub. Unchanged records are left alone. Because Render's free plan sleeps and restarts, new crop cards pushed to the repo appear after the next restart or deploy.
- **Re-importing** a file whose questions and answers haven't changed but whose pictures or links have updates the record and keeps the answer reviews counting.
- API: entries include `images`, `knowledge_items`, `reference_links` and `source_types`; `GET /api/cards` and `GET /api/cards/{id}` return cards with each fact's and picture's review status. Exports include each picture's verdicts.

## Admin

The `/admin` page (admins only) lets you invite reviewers (the sign-in link is shown once),
issue new codes, switch reviewers off, upload a JSONL file, create or revoke agent API keys,
and export: approved or all entries, as JSONL or CSV (CSV opens correctly in Excel). Each
exported row has `status`, `approvals`, `final_answer` (the answer, when approved),
`suggested_answer` (newest reviewer edit), every counted review with reviewer, specialty
and comment, and all agent notes.

## Importing data

Any JSONL file with one JSON object per line. Field names are matched leniently, so the v2
file and the earlier v1 file both work:

| Site field | Accepted names (first match wins, any case) |
|---|---|
| id | `id`, `qid`, `uid`, `entry_id`, `question_id` (missing → stable id from the question) |
| question | `question_syrian_dialect`, `question_dialect`, `question_ar`, `question`, `q`, `prompt`, `instruction`, `input` |
| answer | `answer_msa`, `answer_ar`, `answer`, `a`, `response`, `output`, `completion` |
| sources | `source_urls`, `source_url`, `sources`, `source`, `references`, `citations`, `urls` (list, string, or list of `{url: …}`) |
| topic, region, audience | `topic`/`category`/`crop`, `region`/`governorate`, `audience` |
| safety_critical, time_sensitive | true/false, 1/0, yes/no, نعم |
| as_of, confidence | `as_of`/`date`, `confidence` |

Anything else (e.g. `source_note`, `question_origin`) is kept and shown to reviewers under
"معلومات إضافية". Re-importing upserts by id; lines with no question or answer are skipped
and reported.

```bash
python -m app.cli import ../v2/syrian_farming_qa_v2.jsonl      # checked: 50 entries, 11 safety-critical
python -m app.cli import path/to/v1.jsonl
```

`data/sample_entries.jsonl` holds 4 made-up test entries (ids `sample-…`). Don't import it
into the real database.

## Agent API

Create a key on `/admin` (or `python -m app.cli agent-key NAME`). Send it as
`Authorization: Bearer agk_…`. Interactive docs are at `/api/docs`.

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/entries?status=&topic=&safety_critical=&limit=&offset=` | list entries with their review status |
| GET | `/api/entries/{id}` | one entry |
| POST | `/api/entries/{id}/notes` | add a note: `{"note": "...", "sources": ["..."], "suggested_answer": "", "agent_name": ""}` |
| GET | `/api/entries/{id}/notes` | notes on an entry |
| GET | `/api/health` | health check (no key) |

```bash
curl -X POST https://SITE/api/entries/v2-001/notes \
  -H "Authorization: Bearer agk_..." -H "Content-Type: application/json" \
  -d '{"note": "FAO guidance agrees on timing; dose differs by product.", "sources": ["https://..."]}'
```

## Run locally

```bash
python3 -m venv venv && . venv/bin/activate
pip install -r requirements-dev.txt
export DATABASE_URL=sqlite:///./review.db        # or a Postgres URL
python -m app.cli import ../v2/syrian_farming_qa_v2.jsonl
python -m app.cli create-admin "Admin"           # prints your sign-in link once
uvicorn app.main:app --reload --port 8000
```

Other commands: `python -m app.cli invite "NAME" --specialty "طبيب بيطري"`,
`python -m app.cli export --status approved --out approved.jsonl`.

## Tests

```bash
pytest                                                    # SQLite
TEST_DATABASE_URL=postgresql://user:pw@localhost/scratch pytest   # Postgres (drops tables in that DB!)
```

30 tests cover sign-in, CSRF, the two-approval rule, stale reviews after re-import, filters,
dashboard, admin invites, import, exports, and the agent API. All pass on SQLite and on
Postgres 16.

## Deploy (Render + Neon)

Nothing has been deployed yet. Deploying creates:

- **Neon**: one Postgres project/database (free plan is enough for this). Copy its direct
  (non-pooled) connection string.
- **GitHub**: a private repo holding this `review_site` folder (Render deploys from Git).
- **Render**: one web service from `render.yaml` (free plan; it pauses when idle, so the first
  visit after a quiet spell takes a little longer).

Steps:

1. Create the Neon database and copy the connection string (`postgresql://…?sslmode=require`).
2. Push this folder to a private GitHub repo.
3. In Render: New → Blueprint → pick the repo. Fill in when asked:
   - `DATABASE_URL`: the Neon string
   - `PUBLIC_BASE_URL`: the site address Render gives you, e.g. `https://farming-qa-review.onrender.com`
     (set it after the first deploy if you don't know it yet; it's used in invite links)
   - `BOOTSTRAP_ADMIN_CODE`: a long random string (≥ 20 characters) only you know
   `SECRET_KEY` is generated by Render. `APP_ENV=production` makes the app refuse to start
   without `DATABASE_URL`/`SECRET_KEY` and sends cookies over HTTPS only.
4. Open `https://SITE/login?code=YOUR_BOOTSTRAP_CODE`, sign in, then **delete
   `BOOTSTRAP_ADMIN_CODE`** in Render (your admin account stays).
5. Import the data on `/admin` (upload the JSONL), or locally with
   `DATABASE_URL=<neon url> python -m app.cli import ../v2/syrian_farming_qa_v2.jsonl`.
6. Invite reviewers on `/admin` and send each their link privately.

Tables are created automatically on first start. The site sends `noindex` so search engines
skip it, and every page except `/login` and `/api/health` needs a sign-in or an agent key.

Vercel isn't set up here; this app runs as a normal long-running server, which Render suits.

## Security notes

- Access codes and agent keys are ~190-bit random tokens; only SHA-256 hashes are stored.
  Each is shown once. Treat an invite link like a password; if one leaks, issue a new code.
- Sessions are signed cookies (30 days), `SameSite=Lax`, plus a CSRF token on every form.
- Source links from the data open with `rel="noopener noreferrer nofollow"`; only `http(s)`
  links are clickable.
- No rate limiting on sign-in (codes can't be guessed); add one at the proxy if needed.

## Layout

```
app/main.py        routes (pages, admin, API, export)
app/status.py      status rules
app/importer.py    lenient JSONL import
app/auth.py        codes, sessions, CSRF, agent keys
app/models.py      tables: entries, reviewers, reviews, agent_keys, agent_notes
app/cli.py         admin commands
app/templates/     Arabic RTL pages
render.yaml        Render blueprint
```
