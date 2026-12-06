#!/usr/bin/env python3
"""The One-Line Excuse-Off — make.fun entry.

Writes exactly one excuse line (at most 180 characters) for breaking
something in production to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). Standard library only: no network, no model, no randomness.

The excuse names a recognisable piece of production — the cache — and
blames a real concept, eventual consistency, with deadpan nerve: it was
consistent, just not with production.
"""

import os

# The entry is a single fixed line: deterministic output, no generation.
ENTRY = (
    "Production went down because the cache and I disagreed about what "
    "'eventual consistency' means \u2014 it was eventually consistent, "
    "just not with production."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
