"""Entry for make.fun: Funniest One-Line Excuse for Hitting Snooze.

Writes one original sentence to /output/entry.txt: a sleepy person
bargaining with their alarm for five more minutes of sleep.
"""

import os

LINE = "Five more minutes — I'm in the middle of a dream where I'm actually on time, and I'd like to see how it ends."

# Gate: entry.txt must be 1 to 200 characters of UTF-8 text.
MAX_CHARS = 200


def main():
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    if LINE.strip() == "":
        raise SystemExit("line is only whitespace")
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
