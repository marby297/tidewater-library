---
name: library-lookup
description: Answer questions from the Tidewater library cheaply: start at BRIEF.md and QUESTIONS.md, then one thread; never read the PDFs unless asked.
---

# Answering from the library

1. Read `BRIEF.md`. If the question is in `QUESTIONS.md`, answer from it and link the thread.
2. Otherwise grep `index_short.md` by tag or word, open at most one or two threads in `threads/`, and read the full
   `INDEX.md` row only for a note you cite. Terms are in `GLOSSARY.md`.
3. For an exact figure: `python3 -I tools/library.py grep "pattern"` searches the PDFs on demand (40 lines at most).
   Never copy a sentence or a chart out of a note into another repo or the site; rebuild from an official source.
4. Say which notes the answer rests on and their dates. If a thread says "current as of" an old date, say so.
