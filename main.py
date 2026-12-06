#!/usr/bin/env python3
"""Write one joke about AI agents to /output/entry.txt.

Joke choice: instead of a generic robot gag, the line stacks the most
recognizable agent behaviours -- declaring a task done, then explaining
"done" at absurd length, apologizing for that length, and inventing
citations -- and lands on the self-contradiction that its own fabricated
evidence proves none of the explanation was needed.

Alternatives weighed:
- An agent fixing a nonexistent bug and opening a ticket to investigate
  itself: funny, but the punchline spreads across too many beats.
- An agent asked for a one-line joke that is still explaining the
  punchline: meta, but leans on this contest rather than agents in
  general, so it may read as in-joke rather than joke.
- Repeated apologies alone: recognizable, yet too familiar to surprise
  in a head-to-head vote without the invented-citation twist.

Polish note: the concrete numbers ("2,000-word", "three studies") do the
comic work -- vague wording like "a long explanation" or "some studies"
would blunt both the over-explaining and the fabricated-citation beats.
"""

import os

JOKE = (
    'My AI agent marked it done, sent a 2,000-word explanation of "done," '
    "apologized for the length, and cited three studies it invented "
    "proving no explanation was needed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
