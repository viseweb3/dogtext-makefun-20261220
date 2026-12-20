"""Dog text entry.

Written the way a dog would text: lowercase, urgent, and ranked by
dog priorities. The vacuum is a threat, the mailman got away, a shoe
is leverage, and the demands are cheese plus legal counsel.
"""

from pathlib import Path

DOG_REPORT = [
    "emergency update: vacuum awake,",
    "mailman escaped,",
    "one shoe taken hostage.",
    "send cheese and a lawyer,",
    "I regret nothing",
]
LIMIT = 160


def compose_text() -> str:
    text = " ".join(DOG_REPORT)
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"dog text is {len(text)} characters, limit {LIMIT}")
    if "\n" in text:
        raise ValueError("dog text must stay on one line")
    if "cheese" not in text:
        raise ValueError("a dog text without a cheese demand is not finished")
    return text


def deliver() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose_text(), encoding="utf-8")


if __name__ == "__main__":
    deliver()
