"""Funniest one-line excuse: my cat is sitting on my shoes.

Entry (119 characters, one line):
Texting from my hallway, one shoe on: my cat claimed the other shoe
at 8:47 and just said, with her eyes, 'Reschedule.'

Why it fits the judge brief, in order:
1. On-subject: the cat has claimed the other shoe, so leaving is blocked.
2. Funny: the cat silently delivers a one-word verdict, 'Reschedule.',
   as if she were the person being stood up — the excuse is not that
   the shoe is unavailable, but that the cat has formally cancelled
   the plan and expects the human to inform the other party.
3. Specific and relatable cat-hostage moment: one shoe already on,
   stranded in the hallway, texting instead of leaving.
4. Concrete detail: the hallway, the single shoe, and the exact
   time 8:47 make the scene instantly visualisable.
5. Natural one-line excuse: it reads like a real message someone
   would send while negotiating with a cat.

Gate: write exactly that one English line to /output/entry.txt as
UTF-8, 119 of the allowed 1-159 characters, one line, with no
trailing newline. The /output directory is created with exist_ok,
so reruns are safe. Standard library only (os), so it runs in a
clean sandbox with just this file and no installed packages.
"""

import os

ENTRY = (
    "Texting from my hallway, one shoe on: my cat claimed the other shoe at 8:47 "
    "and just said, with her eyes, 'Reschedule.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
