"""The Funniest Text Your Dog Would Send You: one line, at most 160 characters.

Pure dog priorities in texting voice: vacuum threat, escaped mailman, a hostage shoe, and cheese-plus-lawyer demands.
"""

import os

ENTRY = 'emergency update: vacuum awake, mailman escaped, one shoe taken hostage. send cheese and a lawyer, I regret nothing'


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
