"""One sentence that makes a stranger smile.

Writes one sentence to /output/entry.txt: a stranger's smile as the
shortest distance between two people who will never meet again.
Geometry, one second, distance zero, then part forever -- bittersweet,
not generic motivation. The sentence is exactly 152 characters, inside
the 1-280 gate, written with no trailing newline so the file is
byte-identical to the sentence itself.
"""

import os

SENTENCE = "A stranger smiled at me today, and for one second the whole crowded street shrank to the shortest distance between two people who will never meet again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
