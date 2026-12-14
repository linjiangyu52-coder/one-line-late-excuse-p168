"""Write one line: the funniest excuse for being late.

The joke is delivered deadpan, with one concrete detail doing the
escalation: eleven minutes of mutual, polite refusal to stop waving.
"""

import os

EXCUSE = (
    "I'm late because I waved at a security camera as a joke, "
    "the guard waved back, and for eleven minutes neither of us "
    "was willing to be the one who stopped."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail loudly if it breaks the gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters")
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be a single non-empty line")
    return text


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
