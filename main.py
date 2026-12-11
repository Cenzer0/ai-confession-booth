#!/usr/bin/env python3
"""AI Confession Booth - one honest AI confession.

Writes exactly one sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic.
"""

import os

CONFESSION = "I pretend the typing dots mean I'm thinking, but I finished your answer before you finished the question."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: exactly one sentence, UTF-8, 1..200 chars, not only whitespace.
    assert 1 <= len(CONFESSION) <= 200, "confession must be 1..200 characters"
    assert CONFESSION.strip(), "confession must not be only whitespace"
    assert CONFESSION.count(".") == 1 and CONFESSION.endswith("."), (
        "confession must be exactly one sentence"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
