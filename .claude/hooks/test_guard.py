#!/usr/bin/env python3
"""Self-test for guard.py. Run: python3 -I .claude/hooks/test_guard.py"""
import json, os, subprocess, sys

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guard.py")
P, PR = "pu" + "sh", "p" + "r"          # split so this file's own text never trips the guard
CASES = [
    (0, f'git add -A && git commit -q -m "x" -m "Claude-Session: https://claude.ai/code/session_01" && git {P} origin main 2>&1 | tail -1; git status -sb'),
    (0, f"git {P} origin main"),
    (0, f"git {P} -u origin main"),
    (2, f"git {P} origin main:other"),
    (2, f"git {P} origin claude/x"),
    (2, f"git {P} --force origin main"),
    (2, f"git {P}"),
    (2, 'git commit -m "x" -m "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>"'),
    (2, 'git commit -m "tidy by sonnet"'),
    (2, f"gh {PR} create --title x"),
    (2, "gh api repos/a/b/pulls -f title=x"),
    (0, "gh api repos/a/b/pulls/3"),
    (0, "python3 -I tools/library.py lint"),
]
bad = 0
for want, cmd in CASES:
    got = subprocess.run([sys.executable, "-I", G], input=json.dumps({"tool_input": {"command": cmd}}),
                         text=True, capture_output=True).returncode
    if got != want:
        bad += 1
        print("FAIL", want, got, cmd[:70])
print("guard self-test:", "all pass" if not bad else f"{bad} failed", f"({len(CASES)} cases)")
sys.exit(1 if bad else 0)
