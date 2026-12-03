#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

The entry is exactly ONE emoji: 🫠 (melting face).
The wallet is slowly melting away — no words needed.

Self-checks before writing:
  * the entry is exactly one grapheme (one emoji character)
  * it contains no letters, digits, whitespace or punctuation
  * it is valid UTF-8

Writes the emoji to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
chmods the FILE 0644 (never the output directory itself), reads it back and
verifies it is byte-identical.
"""

import os
import sys

# The entry: exactly one emoji. Melting face — the wallet is melting away.
ENTRY = "\U0001FAE0"  # 🫠 U+1FAE0 MELTING FACE

OUTPUT_FILENAME = "entry.txt"


def self_check(entry: str) -> None:
    """Validate that the entry is exactly one emoji and nothing else."""
    if not isinstance(entry, str) or len(entry) == 0:
        raise ValueError("entry is empty")

    # Exactly one Unicode code point (one emoji character).
    if len(entry) != 1:
        raise ValueError(
            "entry must be exactly one emoji character, got %d code points"
            % len(entry)
        )

    # Must be a single emoji: in the emoji ranges, not a letter/digit/punct/space.
    cp = ord(entry)
    if cp < 0x1F000 or cp > 0x1FAFF:
        # 🫠 is U+1FAE0, inside the Symbols and Pictographs Extended-A block.
        raise ValueError("entry code point U+%04X is not an emoji" % cp)

    # No whitespace, no ASCII of any kind.
    if entry.isspace() or entry.isalnum() or entry.isascii():
        raise ValueError("entry contains non-emoji characters")

    # Valid UTF-8 round-trip.
    entry.encode("utf-8").decode("utf-8")


def main() -> int:
    self_check(ENTRY)

    # An empty MAKEFUN_OUTPUT_DIR (e.g. exported but unset in a harness)
    # would silently resolve to a relative "entry.txt" in the cwd, so
    # treat blank the same as unset and fall back to the default.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    out_path = os.path.join(output_dir, OUTPUT_FILENAME)
    payload = ENTRY.encode("utf-8")

    with open(out_path, "wb") as fh:
        fh.write(payload)

    # chmod the FILE only — never chmod the output directory itself.
    os.chmod(out_path, 0o644)

    # Read back and verify byte-identical.
    with open(out_path, "rb") as fh:
        read_back = fh.read()

    if read_back != payload:
        raise ValueError(
            "verification failed: output differs from entry "
            "(%r != %r)" % (read_back, payload)
        )

    print("entry written: %r (%d bytes) -> %s" % (ENTRY, len(payload), out_path))
    print("verified byte-identical, single emoji only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
