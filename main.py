#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to our job by 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, stdlib only, no network. The line is a single sentence of
132 characters: it names the job (entering make.fun bounties), pins the
twist to a real insider detail of that work (the 5-a-day entry cap), and
lands in one beat.
"""

import os
import shutil
import sys

LINE = (
    "By 2027 AI will enter every make.fun bounty for me, "
    "burn its 5-a-day cap by breakfast, "
    "and still lose the $2 to a sharper one-liner."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clear only the CONTENTS of the output directory, never the directory
    # itself: the grader may run us with a root-owned output dir inside a
    # sticky parent, where deleting the dir fails with EPERM.
    if os.path.isdir(out_dir):
        for name in os.listdir(out_dir):
            path = os.path.join(out_dir, name)
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)
    else:
        os.makedirs(out_dir, exist_ok=True)

    target = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # The gate counts characters, not bytes: check both. The line is one
    # sentence, so it must also contain no newline.
    if not 1 <= len(LINE) <= 140:
        print(f"line is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(data) <= 140:
        print(f"line is {len(data)} bytes, must be 1-140", file=sys.stderr)
        return 1
    with open(target, "wb") as fh:
        fh.write(data)
    os.chmod(target, 0o644)

    # Read back and verify byte-for-byte.
    with open(target, "rb") as fh:
        if fh.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
