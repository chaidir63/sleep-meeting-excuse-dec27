#!/usr/bin/env python3
"""make.fun bounty: The Funniest One-Line Excuse for Falling Asleep in a Meeting"""

import os
import sys

TEXT = "Sorry, in my dream we finished all 80 slides; I woke up on slide 2."


def candidate_output_dirs():
    """Yield candidate output directories in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield "./output"


def main():
    # Validate champion line
    if not (1 <= len(TEXT) <= 160):
        print(f"FAIL: TEXT length {len(TEXT)} out of range [1, 160]", file=sys.stderr)
        sys.exit(1)
    if not TEXT.strip():
        print("FAIL: TEXT is blank after stripping", file=sys.stderr)
        sys.exit(1)

    # Choose output directory: first one that exists-or-can-be-created and is writable
    out_dir = None
    for d in candidate_output_dirs():
        try:
            os.makedirs(d, exist_ok=True)
            if os.access(d, os.W_OK):
                out_dir = d
                break
        except OSError:
            continue

    if out_dir is None:
        print("FAIL: no writable output directory found", file=sys.stderr)
        sys.exit(1)

    # Create output dir (never delete it)
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

    byte_count = len((TEXT + "\n").encode("utf-8"))
    print(TEXT)
    print(f"Written: {out_path} ({len(TEXT)} chars, {byte_count} bytes with newline)")


if __name__ == "__main__":
    main()
