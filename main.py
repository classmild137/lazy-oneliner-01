#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - make.fun entry.

Writes one line, 1-200 chars, to /output/entry.txt: the funniest
one-line joke about being lazy.

The joke: my bed and I "agreed to see other people" - the classic
breakup line - only for the punchline to reveal the other person
is the couch. Still lazy, just a different piece of furniture.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-200 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "My bed and I agreed to see other people, so I spend my days "
    "on the couch instead."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-200")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    # Honour the harness output dir when set (shared machines run
    # several entries at once; /output is clobbered by concurrent
    # builders). Default stays /output for the grader.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and verify: a partial or mangled write must fail
    # loudly instead of shipping a truncated entry to the grader.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match LINE after write")
    print(f"wrote {path} ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
