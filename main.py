#!/usr/bin/env python3
"""One-Sentence Debugging Rule — make.fun entry.

The rule (136 characters, one sentence):

    When the bug disappears the moment you add a log line, run the suite
    with one thread — a bug that fears observation is a race condition.

Why this rule: the symptom is one every working developer recognises —
a bug that vanishes the moment you look at it. The step is a single
discriminating experiment: force the run serial, and the yes/no outcome
diagnoses the trap on the spot. No new tooling, no extra logging, no
guessing — one run, one answer.

This program writes exactly that sentence to /output/entry.txt,
deterministically. Standard library only; no network, no clock, no
randomness. Running it twice produces byte-identical output
(verified md5 00e97fea1190fc2e6a74e2977b9278c3, 136 chars, 138 bytes).
"""

import os

# The entry: one debugging rule, one sentence, 136 characters.
# Trap named: a heisenbug — a race that hides when observed.
# Step given: run the suite single-threaded; if the bug dies, it was a race.
RULE = (
    "When the bug disappears the moment you add a log line, "
    "run the suite with one thread \u2014 "
    "a bug that fears observation is a race condition."
)


def main() -> None:
    """Write the rule to /output/entry.txt, exactly as it stands."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
    print(RULE)


if __name__ == "__main__":
    main()
