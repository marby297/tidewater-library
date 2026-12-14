#!/usr/bin/env python3
"""Helpers for the library. Run with: python3 -I tools/library.py <command> [files]

  intake FILE...   for each new PDF: duplicate check against notes/, page count, date and the first lines of text
  check            every PDF under notes/ has a row in INDEX.md; index_short.md is up to date
  short            rewrite index_short.md from INDEX.md (one line per note: date | desk | tags | file | topic)
  lint             house-rule checks on the summaries, threads with a stale date, broken file references
  grep PATTERN     search the PDFs' text on demand (nothing is stored); prints at most 40 matching lines

Needs pdftotext and pdfinfo (poppler). Nothing here touches the network.
"""
import hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = re.compile(r"\b(offscope|reprint)\b")
DATE = re.compile(r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d)\b")


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def library_pdfs():
    out = []
    for d, _, fs in os.walk(os.path.join(ROOT, "notes")):
        out += [os.path.join(d, f) for f in fs if f.lower().endswith(".pdf")]
    return sorted(out)


def intake(files):
    have = {md5(p): p for p in library_pdfs()}
    for f in files:
        h = md5(f)
        pages = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
        pages = next((l.split()[-1] for l in pages.splitlines() if l.startswith("Pages")), "?")
        txt = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
        dates = DATE.findall(txt[:3000])
        lines = [re.sub(r"\s+", " ", l).strip() for l in txt.splitlines()]
        lines = [l for l in lines if len(l) > 3][:14]
        print("=" * 70)
        print(os.path.basename(f), "| pages", pages, "| words", len(txt.split()))
        print("DUPLICATE of " + os.path.relpath(have[h], ROOT) if h in have else "new", "| date:", dates[0] if dates else "?")
        print("\n".join("  " + l[:150] for l in lines))


def rows():
    r = []
    for l in open(os.path.join(ROOT, "INDEX.md"), encoding="utf-8").read().split("\n"):
        if l.startswith("| ") and "`notes/" in l:
            c = [x.strip() for x in l.strip("| ").split(" | ")]
            if len(c) >= 8:
                r.append(c)
    return r


def short():
    keep = [c for c in rows() if not SKIP.search(c[5])]
    out = ["# Short index", "",
           "One line per filed note, newest first. Detail is in `INDEX.md` (grep the file name). Left out to save tokens: "
           f"{len(rows()) - len(keep)} notes tagged offscope (outside the repo core) or reprint (a repeat of another note);",
           "find them with `grep -E 'offscope|reprint' INDEX.md`. Notes tagged superseded are listed: a later note replaced their forecasts.", "",
           "date | desk | tags | file | topic", "---|---|---|---|---"]
    for c in keep:
        out.append(" | ".join([c[0], c[2], c[5], os.path.basename(c[3].strip("`")), c[4]]))
    open(os.path.join(ROOT, "index_short.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("index_short.md:", len(keep), "of", len(rows()), "notes")


def check():
    idx = open(os.path.join(ROOT, "INDEX.md"), encoding="utf-8").read()
    bad = [os.path.relpath(p, ROOT) for p in library_pdfs() if os.path.basename(p) not in idx]
    print("PDFs:", len(library_pdfs()), "| not in INDEX.md:", bad or "none")
    cur = open(os.path.join(ROOT, "index_short.md"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "index_short.md")) else ""
    want = len([c for c in rows() if not SKIP.search(c[5])])
    have = len([l for l in cur.split("\n") if re.match(r"\d{1,2} \w{3} 20\d\d \|", l)])
    print("index_short.md lines:", have, "| expected:", want, "(run `short` if they differ)")


MD = ["BRIEF.md", "CLAUDE.md", "GLOSSARY.md", "QUESTIONS.md", "SITE_IDEAS.md", "DECISIONS.md", "HOW_THEY_SAY_IT.md",
      "HOW_THEY_SHOW_IT.md", "WHAT_THEY_WATCH.md"]
MONTHS = "January|February|March|April|June|July|August|September|October|November|December"   # May is both long and short form
SHORT = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def lint():
    files = [f for f in MD if os.path.exists(os.path.join(ROOT, f))]
    tdir = os.path.join(ROOT, "threads")
    files += [os.path.join("threads", f) for f in sorted(os.listdir(tdir))] if os.path.isdir(tdir) else []
    names = []
    nf = os.path.join(ROOT, "tools", "names.txt")           # optional, never committed: one name per line
    if os.path.exists(nf):
        names = [l.strip() for l in open(nf, encoding="utf-8") if l.strip()]
    bad = 0
    for f in files:
        for n, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n"), 1):
            text = re.sub(r'"[^"]*"', '""', line)            # a quoted title or term is not the author's own voice
            probs = []
            if re.search(r"\b(we|our|ours|us)\b", text) and "`" not in text[:2]:
                probs.append("first person")
            if re.search(r"(?<![A-Za-z'])I (?!\w*\.)\b(?:am|was|will|think|have)\b", text):
                probs.append("first person (I)")
            if re.search(r"\b\d{1,2} (?:%s) 20\d\d\b" % MONTHS, text) or re.search(r"\b(?:%s) \d{1,2}, 20\d\d" % MONTHS, text) \
                    or re.search(r"\b20\d\d-\d\d-\d\d\b", text):
                probs.append("date format (use 1 Dec 2026)")
            if "\u201c" in text or "\u201d" in text:
                probs.append("curly quotes (a quotation?)")
            for nm in names:
                if nm.lower() in text.lower():
                    probs.append("a name from tools/names.txt")
            for pr in probs:
                bad += 1
                print(f"{f}:{n}: {pr}: {line[:90]}")
    # stale threads
    notes = rows()
    def parse(d):
        m = re.match(r"(\d{1,2}) (\w{3}) (20\d\d)", d.strip())
        return (int(m.group(3)), SHORT.get(m.group(2), 0), int(m.group(1))) if m else None
    for f in files:
        if not f.startswith("threads"):
            continue
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        m1 = re.search(r"Draws on index tags: (.*?)\.", t, re.S)
        m2 = re.search(r"Current as of (\d{1,2} \w{3} 20\d\d)", t)
        if not (m1 and m2):
            continue
        tags = [x.strip().lower() for x in re.split(r",|\n", m1.group(1).replace("Also", ",")) if x.strip()]
        asof = parse(m2.group(1))
        newest = max((parse(c[0]) for c in notes if any(tg in c[5].lower() for tg in tags) and parse(c[0])), default=None)
        if newest and asof and newest > asof:
            bad += 1
            print(f"{f}: stale: current as of {m2.group(1)} but a note with its tags is dated {newest[2]}/{newest[1]}/{newest[0]}")
    # broken references
    for f in files:
        for ref in re.findall(r"`((?:threads|notes|tools)/[^`\s]+)`", open(os.path.join(ROOT, f), encoding="utf-8").read()):
            ref = ref.split(" ")[0]
            if "YYYY" in ref:
                continue
            if not os.path.exists(os.path.join(ROOT, ref)):
                bad += 1
                print(f"{f}: broken reference: {ref}")
    print("lint:", "clean" if not bad else f"{bad} findings")


def grep(pattern):
    import tempfile
    rx = re.compile(pattern, re.I)
    shown = 0
    for p in library_pdfs():
        txt = subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout
        for line in txt.splitlines():
            if rx.search(line):
                print(os.path.basename(p)[:50], "|", re.sub(r"\s+", " ", line).strip()[:160])
                shown += 1
                if shown >= 40:
                    print("... stopped at 40 lines: narrow the pattern")
                    return
    print("matches:", shown)


if __name__ == "__main__":
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    {"intake": lambda: intake(args), "check": check, "short": short, "lint": lint, "grep": lambda: grep(args[0])}.get(cmd, lambda: print(__doc__))()
