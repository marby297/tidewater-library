# Working in the Tidewater library

A private research library for the owner. Read `BRIEF.md` first (about 2,000 tokens), then `QUESTIONS.md` or `index_short.md`. Open a
thread, the working files or the full `INDEX.md` row only for the point you need (grep a tag or a file name). Never read
the PDFs unless the owner asks; the summaries are the point.

## Rules (from the owner)

- Private. Nothing in `notes/` or in the working files is copied into the Tidewater or Reservoir repos, the sites, the
  recap or an alert. One exception, from the owner on 14 Dec 2026: Tidewater may take voice (`VOICE.md`) and ideas as a
  read-only review step (the owner wants it automatic, built from the Tidewater side), never numbers it cannot verify and rebuild itself, never text. A point learned here is rebuilt from an official public source, in the desk's own words, before
  the site says it.
- Working files summarise in own words and never quote. Third person, plain English. Dates as "1 Dec 2026".
- No personal names in any file (analysts, officials, the owner). Say "the chair", "the Desk's manager". Public URLs may
  hold a name in the address. Never print the owner's surname.
- Commit messages carry no model name. No pull requests. Push only to `main` of this repo. Publish nothing anywhere.
- Do not touch the Tidewater or tidewater-runner repos beyond reading, and start no runner jobs. Change nothing in Tidewater's
  environment either. Anything wanted in Tidewater goes as a message to the original Tidewater session, which recommends it
  to the owner; a library session never acts on it.
- Do not fetch from the bank's site or log in anywhere. The owner uploads the PDFs in chat.
- Public documents: index entry with the public link and a summary in own words. Ask before downloading. If you fetch:
  read the host's robots file first; one request per address; no retries; an identified reader (the string in
  Tidewater's `engine/fed.py`); never disguise the reader. A blocked host is a network setting: say so, do not test
  other hosts. The Tidewater environment's allowed hosts can be edited with `update_environment` (needs approval).

- Some early PDFs (Oct and Nov 2020, Jan 2021) carry an internal-restriction label. The owner said on 14 Dec 2026 to keep them.

A hook (`.claude/hooks/guard.py`) enforces the branch, commit-message and pull-request rules. Do not work around it.

## Two habits learned the hard way

- Before writing that the site does not cover a topic, read the map at the top of `WHAT_THEY_WATCH.md` and the page itself.
  A keyword search is not proof: the site uses plain words, not the dealers' terms.
- Take dates, rate decisions and levels from official data (the site's published files or the source), never from a note.

## Adding a note

Use the `library-intake` skill (`.claude/skills/library-intake/SKILL.md`): duplicate check, index row and tags, working files,
threads, then `short`, `check`, `lint`, commit and push. To answer questions use `library-lookup`. To review or tighten weekly wording use `library-voice-review`.

## Files

`BRIEF.md` the story; `QUESTIONS.md` short answers; `GLOSSARY.md` terms; `index_short.md` and `INDEX.md` the notes; `threads/`
the themes; `WHAT_THEY_WATCH.md`, `HOW_THEY_SAY_IT.md`, `HOW_THEY_SHOW_IT.md` the working files; `VOICE.md` the one-page voice and charts sheet; `SITE_IDEAS.md` the backlog for
the site; `DECISIONS.md` the owner's calls (check it before asking a question the owner has already answered).

## Token habits

- Start from `BRIEF.md`; grep `index_short.md` by tag; open one thread. A full read of all text is about 35,000 tokens: avoid.
- Extract PDF text to a scratch folder, read prose only, and never print whole decks.
- Keep the working files short: summarise a new note in one to three lines and fold repeats into an existing line.
