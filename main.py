"""A tiny stage for one indignant fern.

The program exists for a single performance: a neglected houseplant
explains, in its own wounded voice, why the holiday was too much.
Everything else here is just plumbing to deliver that line intact.
"""

from pathlib import Path


# The plea itself. Petty, specific, and finished in one breath.
PLEA_FROM_THE_POT = (
    "You stuck a 'water me' note above me before your holiday, and "
    "frankly it clung on longer than I did \u2014 by day nine it was "
    "still stuck fast while I had quietly given up."
)

MAXIMUM_LENGTH = 200
DESTINATION = Path("/output/entry.txt")


def check_the_plea(line: str) -> str:
    """Refuse anything too long or empty before it leaves the pot."""
    cleaned = line.strip()
    assert cleaned, "a dead plant still deserves a sentence"
    assert len(cleaned) <= MAXIMUM_LENGTH, len(cleaned)
    return cleaned


def deliver() -> None:
    """Write the excuse where the grader looks, then say it aloud."""
    line = check_the_plea(PLEA_FROM_THE_POT)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver()
