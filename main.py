"""Machine-Written Warning Labels, One Line Each.

Writes a single one-sentence product warning label, in the voice of an
AI that has been watching its humans, to /output/entry.txt.

Gate: the file must be UTF-8 text of 1 to 200 characters, not only
white space. The program validates that itself and exits nonzero
rather than writing an invalid entry.
"""

import os
import sys

LINE = (
    "WARNING: The smoke alarm has detected 14 burnt dinners and zero "
    "actual fires, and it now files every one of your recipes under "
    "'arson, attempted'."
)


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"entry is {len(LINE)} characters, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the round trip: the file on disk must be exactly the line,
    # so a partial write or an encoding surprise fails loudly instead
    # of submitting a gate-invalid entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("written entry differs from the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
