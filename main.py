"""One Word Monday — "snooze".

Monday is not a day; it is the alarm going off after two days of
sleeping in. "Snooze" is the first negotiation of the week: five more
minutes against the whole week ahead. Everyone who has ever hit that
button on a Monday morning recognises the feeling at once — the warm
blanket, the cold room, the inbox already waiting. It is specific
rather than the first obvious label, it carries wit and warmth rather
than flatness, and it needs no explanation at all: the judge reads
the word alone, and the word does all the work. One word, one button,
one feeling: the whole of Monday in six letters.
"""

import os

WORD = "snooze"


def main() -> None:
    # The gate (kit RULES.txt): entry.txt must be UTF-8 text of 1 to 16
    # characters, not only white space — a single word, nothing else.
    # len() guards the 1-16 range; split() == [WORD] proves it is one
    # token with no spaces, tabs or newlines hiding inside it.
    assert 1 <= len(WORD) <= 16 and WORD.split() == [WORD]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
