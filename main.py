"""Build the make.fun news-image entry.

Copy entry.png (next to this script) to /output/entry.png.
No network, no randomness, no timestamps -- two runs give
byte-identical output.
"""

import hashlib
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_DIR = Path("/output")


def main() -> int:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    destination = OUTPUT_DIR / SOURCE_NAME
    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    destination.write_bytes(data)
    if destination.read_bytes() != data:
        print("error: verification failed, output differs from source",
              file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
