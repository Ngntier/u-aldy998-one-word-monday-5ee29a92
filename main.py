"""One Word Monday — "snooze".

Monday is not a day; it is the alarm going off after two days of
sleeping in. "Snooze" is the first negotiation of the week: five more
minutes against the whole week ahead. Everyone who has ever hit that
button on a Monday morning recognises the feeling at once — the warm
blanket, the cold room, the inbox already waiting. It is specific,
it is witty rather than flat, and it needs no explanation. One word,
one button, one feeling: the whole of Monday in six letters.
"""

import os

WORD = "snooze"


def main() -> None:
    # The gate: 1-16 characters, a single word, nothing else.
    assert 1 <= len(WORD) <= 16 and WORD.split() == [WORD]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
