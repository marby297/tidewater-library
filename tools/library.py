#!/usr/bin/env python3
"""Helpers for the library. Run with: python3 -I tools/library.py <command> [files]

  intake FILE...   for each new PDF: duplicate check against notes/, page count, date and the first lines of text
  check            every PDF under notes/ has a row in INDEX.md; index_short.md is up to date
  short            rewrite index_short.md from INDEX.md (one line per note: date | desk | tags | file | topic)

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


if __name__ == "__main__":
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    {"intake": lambda: intake(args), "check": check, "short": short}.get(cmd, lambda: print(__doc__))()
