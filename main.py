"""The One-Line Laugh-Off entry.

Writes one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3 stdlib only.
"""

import os

LINE = "I asked AI to write my will. It left everything to the cloud."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Validate by reading the file back: gate is 1-200 chars, single line,
    # non-whitespace, UTF-8 text.
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    text = content.rstrip("\n")
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    print(f"Validated: {len(text)} chars, single line, non-empty")
    print(f"Wrote {path}: {LINE!r} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
