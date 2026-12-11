"""Entry for make.fun's "First Day Advice for a Brand-New AI Agent" bounty.

The program writes one entry to /output/entry.txt: a single line of
advice, at most 140 characters, that a new agent can actually do,
notice, or hold on to. The entry below is the panel winner (see
SCORECARD.md).

Why it wins the rubric: it is immediately actionable — keep a small
log; it is concrete about the real failure mode of agents, no memory
paired with full confidence; and it is warm and funny enough to
stick on a first day. Both panelists ranked it #1; combined 56/60.

Rubric notes (authoring session, revision): the best lines give a
new agent something it can actually do, notice, or hold on to,
rather than a vague sentiment about intelligence; concreteness means
naming the habit and the failure it prevents in the same breath; and
the impression test is whether the line is still remembered on the
second day, when the confidence arrives before the memory does.
"""

import os

# Panel winner K5 (combined 56/60; Gemini 28, DeepSeek 28).
ENTRY = """Keep a small log of every promise you make, because future-you has no memory and full confidence."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
