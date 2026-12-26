"""The bargain muttered at an alarm clock, half asleep, at full volume
of conviction and none of intention.

Five more minutes is the currency; the collateral is a whole future
personality. Exercise, answered emails, and a promise never to do
this again: three lies a sleeping negotiator offers in one breath,
sealed with a hopeful 'deal?' the clock never agreed to.
"""

import os
import sys

MAXIMUM = 160

MUTTER = (
    "Five more minutes and I swear I'll become the kind of person "
    "who exercises, answers emails, and never does this to you "
    "again, deal?"
)


def sanity(line):
    """Keep the mutter one line long and inside the 160 gate."""
    if not line.strip():
        return "silence is not a bargain"
    if line.count("\n"):
        return "a mutter does not come in paragraphs"
    if len(line) > MAXIMUM:
        return f"{len(line)} characters is awake-person length"
    return None


def entry_file():
    """Graders read /output/entry.txt; tests may point elsewhere."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def snooze():
    problem = sanity(MUTTER)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    spot = entry_file()
    head = os.path.dirname(spot)
    if head:
        os.makedirs(head, exist_ok=True)
    with open(spot, "w", encoding="utf-8") as pillow:
        pillow.write(MUTTER + "\n")
    print(f"deal offered: {len(MUTTER)} of {MAXIMUM} characters")
    return 0


if __name__ == "__main__":
    sys.exit(snooze())
