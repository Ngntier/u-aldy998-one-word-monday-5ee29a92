"""Mondaze — one word for Monday.

Monday doesn't just tire you; it puts you in a daze. The alarm, the
commute, the first meeting — everything arrives half a beat late, as if
the weekend left a fog behind and Monday is the only day that makes you
walk through it. "Mondaze" names that specific fog: not exhaustion in
general, but the glazed, slow-start stupor that belongs to Mondays
alone. It is a little surprising, a little playful, and it lands the
feeling in a single breath — the Monday haze you can almost see hanging
over the whole morning, lifting only once the coffee finally kicks in.
"""

import os

WORD = "Mondaze"

# The entry is a single word, so guard the shape before writing: it must
# be one token (no spaces or newlines) and fit the competition's length cap.
# Either failure here means the word itself is wrong, not the output path.
assert 1 <= len(WORD) <= 16
assert WORD.split() == [WORD]

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD)
