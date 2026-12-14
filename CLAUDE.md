# Working in the Tidewater library

A private research library for the owner. Read `BRIEF.md` first (about 2,000 tokens), then `index_short.md`. Open a
thread, the working files or the full `INDEX.md` row only for the point you need (grep a tag or a file name). Never read
the PDFs unless the owner asks; the summaries are the point.

## Rules (from the owner)

- Private. Nothing in `notes/` or in the working files is copied into the Tidewater or Reservoir repos, the sites, the
  recap or an alert. A point learned here is rebuilt from an official public source, in the desk's own words, before
  the site says it.
- Working files summarise in own words and never quote. Third person, plain English. Dates as "1 Dec 2026".
- No personal names in any file (analysts, officials, the owner). Say "the chair", "the Desk's manager". Public URLs may
  hold a name in the address. Never print the owner's surname.
- Commit messages carry no model name. No pull requests. Push only to `main` of this repo. Publish nothing anywhere.
- Do not touch the Tidewater or tidewater-runner repos beyond reading, and start no runner jobs.
- Do not fetch from the bank's site or log in anywhere. The owner uploads the PDFs in chat.
- Public documents: index entry with the public link and a summary in own words. Ask before downloading. If you fetch:
  read the host's robots file first; one request per address; no retries; an identified reader (the string in
  Tidewater's `engine/fed.py`); never disguise the reader. A blocked host is a network setting: say so, do not test
  other hosts. The Tidewater environment's allowed hosts can be edited with `update_environment` (needs approval).

- Some early PDFs (Oct and Nov 2020, Jan 2021) carry an internal-restriction label. The owner said on 14 Dec 2026 to keep them.

## Adding a note (checklist)

1. `python3 -I tools/library.py intake FILE...` shows duplicates, pages, the date and the first lines. Skip duplicates.
2. Read the front page and the body without disclaimers (`pdftotext -layout`). Be selective: decks and tables are mostly
   numbers; the prose and the first page carry the point.
3. Copy the PDF to `notes/YYYY/YYYY-MM-DD_barclays_desk_topic.pdf` (create the year folder if needed).
4. Add a row to `INDEX.md` (newest first). Add tags. Add `primer` or `SLR` where they apply: the owner
   marked primers and the leverage ratio as important. Tag a note `offscope` if it is outside the repo core (foreign demand,
   macro, crypto), `reprint` if it repeats another note, `superseded` if a later note replaced its forecasts.
5. Add what it teaches to `HOW_THEY_SAY_IT.md`, `HOW_THEY_SHOW_IT.md` and the table in `WHAT_THEY_WATCH.md` (check the site's
   coverage by searching the Tidewater engine; say "no mention found" only after searching). Extend the threads in `threads/`
   that the note belongs to (each lists the tags it draws on) and add a row to `threads/calls-and-outcomes.md` when a note
   makes a dated call or settles an old one.
6. `python3 -I tools/library.py short` then `check`; commit; `git push origin main`.
7. Update `BRIEF.md` only when the story, the coverage list or the open decisions change.

## Token habits

- Start from `BRIEF.md`; grep `index_short.md` by tag; open one thread. A full read of all text is about 35,000 tokens: avoid.
- Extract PDF text to a scratch folder, read prose only, and never print whole decks.
- Keep the working files short: summarise a new note in one to three lines and fold repeats into an existing line.
