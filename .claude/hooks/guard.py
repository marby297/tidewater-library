#!/usr/bin/env python3
"""Guardrail for the library, run before every shell command (see .claude/settings.json).

Refuses: a push to anything but this repo's main, a forced push, a commit message that names a model, and opening a pull request.
Exit code 2 blocks the command and shows the reason.
"""
import json, re, sys

try:
    cmd = json.load(sys.stdin).get("tool_input", {}).get("command", "") or ""
except Exception:
    sys.exit(0)

def block(why):
    print("Library guardrail: " + why + " (owner's rule, see CLAUDE.md).", file=sys.stderr)
    sys.exit(2)

for part in re.split(r"&&|\|\||;|\n", cmd):
    p = part.strip()
    if re.search(r"\bgit\b.*\bpush\b", p):
        if re.search(r"--force|--force-with-lease|(^|\s)-f(\s|$)|\s\+\S", p):
            block("no forced pushes")
        if not re.search(r"\bpush(\s+(-u|--set-upstream))?\s+origin\s+main(\s+2>&1)?(\s*\|.*)?$", p):
            block("push only with `git push origin main`")
    if re.search(r"\bgit\b.*\bcommit\b", p) and re.search(
            r"co-authored-by|anthropic|\b(fable|opus|sonnet|haiku|mythos)\b|claude[- ](fable|opus|sonnet|haiku|mythos|\d)", p, re.I):
        block("commit messages carry no model name")
    if re.search(r"\bgh\s+pr\s+create\b", p) or (re.search(r"\bgh\s+api\b", p) and re.search(r"/pulls\b", p) and re.search(r"-X\s*POST|\s-f\s|\s-F\s", p)):
        block("no pull requests")
sys.exit(0)
