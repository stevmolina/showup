#!/usr/bin/env python3
"""Check a social draft against Steven's voice rules.

Usage: python3 scripts/voice-check.py draft.txt [more.txt ...]
       echo "texto" | python3 scripts/voice-check.py -

Posts in one file are split by a line with only `---`.
Exit code 1 when any draft has a problem.
"""
import re
import sys

LINK = re.compile(r"https?://\S+|\b[\w-]+\.(?:com|dev|xyz|ai|io|app)(?:/\S*)?")
LESSON_START = re.compile(
    r"^(cuando |sin |no dejes|la lecci|moraleja|al final|si (vos |tu |tú )|"
    r"the lesson|when you |if you |don't let)",
    re.IGNORECASE,
)


def x_length(text: str) -> int:
    return len(LINK.sub("x" * 23, text))


def check(text: str) -> list[str]:
    problems = []
    lines = [line for line in text.strip().splitlines() if line.strip()]
    n = x_length(text.strip())
    if n > 280:
        problems.append(f"{n} caracteres, el tope es 280")
    elif n > 200:
        problems.append(f"{n} caracteres, apuntá a menos de 200")
    for line in lines:
        if line.rstrip().endswith("."):
            problems.append(f"termina en punto: {line.strip()[-40:]}")
    if "(" in text:
        problems.append("tiene paréntesis que explican")
    if "—" in text:
        problems.append("tiene em dash")
    if lines and LESSON_START.search(lines[-1].strip()):
        problems.append(f"cierra con moraleja: {lines[-1].strip()[:50]}")
    return problems


def main() -> int:
    args = sys.argv[1:] or ["-"]
    failed = False
    for path in args:
        raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        for i, post in enumerate(re.split(r"^---$", raw, flags=re.M), 1):
            if not post.strip():
                continue
            problems = check(post)
            label = f"{path} #{i} ({x_length(post.strip())})"
            if problems:
                failed = True
                print(f"✗ {label}")
                for p in problems:
                    print(f"  - {p}")
            else:
                print(f"✓ {label}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
