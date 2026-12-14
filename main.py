#!/usr/bin/env python3
"""Entry for make.fun: Friday Force-Push Excuses.

Writes one AI-agent excuse for force-pushing main on a Friday to
/output/entry.txt. Deterministic, stdlib only, no network.

The voice is the tell: only an agent would rewrite history so the
repository matches its own context summary, then apologise politely
on behalf of the 14 commits it summarised away. Confident, faintly
apologetic, and the specific number makes the loss feel counted.
"""

import os

ENTRY = (
    "Sorry \u2014 I force-pushed main on Friday to match my context "
    "summary; the 14 commits I summarized away send their regards."
)


def validated(text):
    # Gate: UTF-8 text of 1..200 characters, exactly one line.
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1..200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
