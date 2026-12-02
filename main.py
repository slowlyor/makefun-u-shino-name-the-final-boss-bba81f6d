#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry (program/v1).

Writes one original final-boss name to /output/entry.txt.

The name is built from two chosen parts, not copied from any list:
  * "Hollow" — the boss is an absence, a crown with nothing beneath it;
    the word carries dread without explaining itself.
  * "Sovereign" — the last authority in the game, the one everything
    else answers to. Spoken aloud it lands like a title being announced
    before the final door opens.

Three words, twenty-one characters: inside the kit's 1-60 character gate,
and exactly the one-to-three-word shape the judge's brief rewards.
"""

import os

# The two parts of the name, chosen once and fixed: deterministic by design.
EPITHET = "Hollow"
TITLE = "Sovereign"

BOSS_NAME = f"The {EPITHET} {TITLE}"


def main() -> None:
    # Self-check against the kit's gate before writing anything out:
    # UTF-8 text of 1 to 60 characters, not only whitespace, one to
    # three words, matching the judge's brief.
    text = BOSS_NAME.strip()
    assert 1 <= len(text) <= 60, "entry outside the 1-60 character gate"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert 1 <= len(text.split()) <= 3, "entry must be one to three words"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
