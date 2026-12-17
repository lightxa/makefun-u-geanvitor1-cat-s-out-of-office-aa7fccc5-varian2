"""Cat's Out-of-Office entry.

Writes one deterministic auto-reply line to /output/entry.txt.
The joke is built from concrete feline priorities: the cat has
promoted itself while its human is on vacation, rescheduled the
sender's email out of existence, and protected its own nap and
the afternoon sunbeam as if they were executive meetings.
"""

import os

SETUP = (
    "My human is on vacation, so I am acting manager: your email is "
    "rescheduled to never, my chair nap is nonnegotiable, "
)
PUNCHLINE = "and the 2 p.m. sunbeam is a closed meeting."
ENTRY = SETUP + PUNCHLINE


def main() -> None:
    """Write the single entry line, creating /output if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
