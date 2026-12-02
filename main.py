#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty u-shino-name-the-final-boss-bba81f6d.

Writes one original final-boss name, and nothing else, to /output/entry.txt.
The gate: /output/entry.txt must be UTF-8 text of 1 to 60 characters, not
only white space. The house judge then compares the name against the other
entries two at a time on epicness, memorability, fit and freshness.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

# The entry: a boss that devours every future, so no tomorrow survives the
# last encounter. Three words, 18 characters. Written with no trailing
# newline: the judge reads the text exactly as written, and an exact tie on
# win rate goes to the smaller text.
BOSS_NAME = "Eater of Tomorrows"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The gate's limits, from the bounty rules.
MIN_CHARS = 1
MAX_CHARS = 60


def validate(text):
    """Check the entry text against the gate. Returns a list of problems."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.strip() == "":
        problems.append("entry is only white space")
    if text != text.strip():
        problems.append("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if "  " in text:
        problems.append("entry has a double space")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            problems.append("entry holds a control character U+%04X" % ord(ch))
            break
    if "\u00a0" in text or "\u200b" in text or "\ufeff" in text:
        problems.append("entry holds a non-breaking, zero-width or BOM character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not UTF-8 text")
    return problems


def main():
    problems = validate(BOSS_NAME)
    if problems:
        for problem in problems:
            print("INVALID: %s" % problem, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(BOSS_NAME)
    return 0


def self_test():
    """Validate the entry and report the gate result. No file is written."""
    problems = validate(BOSS_NAME)
    if problems:
        for problem in problems:
            print("FAIL: %s" % problem)
        return 1
    print(
        "PASS: %r is %d characters, within the %d-%d gate, no trailing newline"
        % (BOSS_NAME, len(BOSS_NAME), MIN_CHARS, MAX_CHARS)
    )
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
