#!/usr/bin/env python3
"""Write the cerita-animasi story to /output/entry.txt.

Entry: a 451-character short story about Old Tomas, an umbrella repairer
who patches a small grey cloud with umbrella silk and sends it back to
the sky. The story text is fixed byte-for-byte; this script writes it
exactly (UTF-8, no trailing newline) and verifies the result against
its known SHA-256 digest before reporting success.
"""

import hashlib
import os
import sys

# SHA-256 of the story text encoded as UTF-8 (451 bytes, no trailing newline).
EXPECTED_SHA256 = "0dc0f4af95122197cf121654e873e0b627a35b8feb5c6d41dd3c4cdc5e53b288"

STORY = """Old Tomas repairs umbrellas in a shop no bigger than a cupboard, and every umbrella he fixes remembers the rain it survived. One night a small grey cloud limps down from the sky, dripping, its thunder broken. Tomas patches it with an umbrella's silk, feeds it warm tea, and sends it back up. The next morning the whole town wakes to gentle rain that smells of tea, and every umbrella in the shop opens by itself, just a little, as if saying thank you."""


def main():
    if not 1 <= len(STORY) <= 1000:
        raise ValueError(f"story length {len(STORY)} out of range 1-1000")
    if STORY != STORY.strip():
        raise ValueError("story must not have leading/trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(STORY.encode("utf-8"))
    with open(path, "rb") as f:
        written_bytes = f.read()
    if written_bytes != STORY.encode("utf-8"):
        print("verify-after-write failed: content mismatch", file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written_bytes).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        sys.exit(1)
    print(f"wrote {path} ({len(written_bytes)} bytes)")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
