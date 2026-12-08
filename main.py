#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for make.fun competition
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Prints one warm, witty sentence for a complete stranger, then writes
it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: same output on every run, always exits 0.
"""

import os
import sys

# The sentence, built from two halves so each half stays readable.
TEXT = (
    "Stranger, if your morning is going as badly as your left shoelace suggests, "
)
TEXT += (
    "take this as official permission to blame the shoes, laugh at the knot, "
    "and restart the whole day from this very sentence."
)


def output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Print first, exactly as the entry reads.
    print(TEXT, flush=True)

    # Then write best-effort to the output file.
    try:
        path = output_path()
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        # A failed write must not change the exit code: the printed
        # sentence is the entry, and the run still succeeds.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
