"""Caught Red-Pawed: write the guilty-dog Christmas picture to /output/entry.png.

The picture (1024x1024 JPEG) ships base64-encoded in entry_data.py so
the repository stays plain text. The grader runs this file with no
network and a read-only repository mounted at /bot, with
MAKEFUN_OUTPUT_DIR pointing at the output folder.
"""

import base64
import os
import sys

# The grader runs `python3 -P -s /bot/main.py`, which leaves this
# file's folder off sys.path; add it so sibling modules resolve the
# same way locally and in the sandbox.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from entry_data import IMAGE_BASE64


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    # The gate accepts a whole PNG or JPEG at /output/entry.png;
    # the embedded picture is a 1024x1024 JPEG under the 1 MiB cap.
    with open(destination, "wb") as fh:
        fh.write(base64.b64decode(IMAGE_BASE64))
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
