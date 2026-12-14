#!/usr/bin/env python3
"""Entry for make.fun bounty u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# The alarm clock's own defence: it filed the ring under dreams.

ENTRY = "'I did ring,' said my alarm clock, 'but you looked so peaceful I filed it under dreams and let the snooze button take the blame.'"
MAX_CHARS = 200

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
