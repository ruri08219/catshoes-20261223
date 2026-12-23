"""Cat Shoes: one-line excuse entry.

Writes the excuse (1-159 characters, per the gate) to
/output/entry.txt, falling back to ./output/entry.txt locally.
"""

import os

LINE = (
    "Texting from my hallway, one shoe on: my cat claimed the other "
    "shoe at 8:47 and just said, with her eyes, 'Reschedule.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
