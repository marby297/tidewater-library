# Decisions

The owner's calls, with dates, so a later session does not ask again. Newest first. All dated 14 Dec 2026 unless shown.

- **What Tidewater may take from the library (14 Dec 2026):** voice (`VOICE.md`) and ideas (`SITE_IDEAS.md`, the threads' reasoning)
  as a read-only review step before each edition. The owner wants it automatic (14 Dec 2026): built and
  recommended by the Tidewater session, since library sessions change nothing in Tidewater. No numbers unless Tidewater can
  verify and rebuild them from an official source itself. No text from notes or the working files.
- **How the automatic voice review was built (reported by the Tidewater session, 14 Dec 2026):** the five checks are carried
  into Tidewater as its own rules in its own wording, not read from here at run time, and the runner does not read this
  library. A Tidewater test checks that no engine file names the library and that no ten-word run of library wording is in the
  site. It is on the engine branch and waits for the owner's "publish". A change to `VOICE.md` reaches Tidewater only when the
  owner approves carrying it over. Keep `VOICE.md` free of anything the site could not say in its own voice.
- **Nothing is done to Tidewater from a library session.** No changes to its repos, environment, site or runner. Anything
  wanted there is sent as a message to the original Tidewater session, which then makes its own recommendation to the owner.
- **Guardrail hook added** at the owner's word: `.claude/hooks/guard.py`, wired in `.claude/settings.json`, with a self-test
  beside it. It refuses any send to a branch other than `main`, a forced one, a commit message that names a model, and a
  pull request.
- **Keep the three extra hosts** in the Tidewater environment (two New York Fed blogs, the San Francisco Fed): the owner
  uses those sites. Do not suggest removing them.
- **Stronger-model pass done** (the owner chose it "because this is important"). `VOICE.md` written; `BRIEF.md`, `QUESTIONS.md`
  and `SITE_IDEAS.md` reviewed against the note text and the site's official data; `SITE_IDEAS.md` re-ranked.
- **Keep the 2020 and 2021 PDFs** that carry an internal-restriction label, as received.
- **No third-party skill stacks in this library.** Own small skills are fine. Third-party stacks may be tried in the Tidewater
  code repo only, after review (a separate decision).
- **Do everything recommended for the library** (threads, glossary, questions, site ideas, tools, decisions log). Routine
  work runs on the session's current model and effort; judgement-heavy items are flagged for a stronger one (that pass was done on 14 Dec 2026).
- **Two preferred ways of working:** summaries must be reliable without reading the PDFs; keep sessions cheap (start from
  `BRIEF.md`).
- **Seven threads created; primary dealers merged into the clearing thread; hedge fund leverage merged into the SLR thread;
  off-topic and reprint notes tagged and left out of the short index.** No PDFs deleted.
- **Primers are important** (the owner's note meant primers, not primary dealers). The leverage ratio is very important.
- **Allow three extra hosts** in the Tidewater environment (two New York Fed blogs, the San Francisco Fed) so public pages
  could be read; allowed once, left in place.
- **Fetch the Fidelity PDFs and the public primer pages** under Tidewater's request rules. Done.
- **Read the title-only public pages** under the same rules. Done (the San Francisco Fed page after the host was allowed).
- **Scope of the repo-adjacent research:** 28 entries (the desk's debt-limit note plus 27 public items). Approved.
- **Rules, from the first request:** private; nothing copied out of a note into any other repo or site; summarise in own words
  and never quote; third person and plain English; dates "1 Dec 2026"; no personal names in files; never print the owner's
  surname; commit messages carry no model name; no pull requests; push only to this repo's `main`; publish nothing; do not
  touch the Tidewater or tidewater-runner repos beyond reading; no runner jobs; do not fetch from the bank's site.

## Open
- Whether to build the site proposals (`SITE_IDEAS.md`). Nothing has been acted on.

## Working rules adopted on 14 Dec 2026 (the session's own, not the owner's calls; the owner can overrule)
- **Coverage is checked by reading the site's pages, not by keyword search.** The first coverage table understated the site
  (repo segments, the funding gauge, Treasury's quarter-end assumption, the Year-end page, the monthly asset mix were all
  missed). The map at the top of `WHAT_THEY_WATCH.md` is the starting point; correct it when the site changes.
- **Dates and levels come from official data, not from a note.** Rate decisions, the Fed's purchase calendar, Treasury's cash
  and standing repo use were settled from the site's published data on 14 Dec 2026.
