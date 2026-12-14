---
name: library-intake
description: File new Barclays PDFs or public research into this library: duplicate check, index row, tags, working files, threads, checks and push. Use when the owner uploads notes.
---

# Filing a note

1. `python3 -I tools/library.py intake FILE...` shows duplicates, pages, the date and the first lines. Skip duplicates.
2. Read the front page and the body without the disclaimers (`pdftotext -layout`). Decks and tables are mostly numbers; the prose
   and the first page carry the point. Read in a scratch folder; never print a whole deck.
3. Copy the PDF to `notes/YYYY/YYYY-MM-DD_barclays_desk_topic.pdf`; create the year folder if needed.
4. Add a row to `INDEX.md`, newest first, with tags. Tag `primer` or `SLR` where they apply (the owner marked both important).
   Tag `offscope` (outside the repo core), `reprint` (repeats another note) or `superseded` (a later note replaced its forecasts).
5. Add what it teaches, in one to three lines each and in own words, to `HOW_THEY_SAY_IT.md`, `HOW_THEY_SHOW_IT.md` and the table
   in `WHAT_THEY_WATCH.md`. Check the site's coverage against the map at the top of `WHAT_THEY_WATCH.md` and by reading the page in the
   Tidewater repo; a keyword search alone is not proof. Add a habit to `VOICE.md` only when it is new and has recurred.
   Settle dates and levels from official data, not from the note. Extend the threads in `threads/` that the note belongs to and add a row to `threads/calls-and-outcomes.md` when the
   note makes or settles a dated call.
6. `python3 -I tools/library.py short`, then `check`, then `lint`. Fix findings. Commit with no model name; `git push origin main`.
7. Update `BRIEF.md` only when the story, the coverage list or the open decisions change; add owner calls to `DECISIONS.md`.

Public documents: index row with the link and an own-words summary. Ask before downloading. Robots file first, one request per
address, no retries, an identified reader.
