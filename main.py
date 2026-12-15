"""Entry for the make.fun bounty: Name a Tiny Holiday for Today.

Writes one invented tiny holiday, name plus celebration ritual, to
$OUTPUT_DIR/entry.txt (default /output/entry.txt). Late Fees Day
turns a guilty borrowed umbrella into a small ceremony: the owner
charges one true story, payable on the doorstep, so the punishment
for being late becomes the celebration itself.
Output is 112 characters, inside the 140-character gate.
"""

import os

# Mechanism: a real second actor holds the power — the umbrella's
# owner sets the fee — and the fee reverses from money into a story
# told on the doorstep, which anyone can pay today.
TEXT = "Late Fees Day: return the umbrella borrowed in March; the owner charges one true story, payable on the doorstep."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
