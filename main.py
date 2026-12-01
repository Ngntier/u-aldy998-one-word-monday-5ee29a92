import os

word = "Alarmxiety"

assert 1 <= len(word) <= 16
assert word.strip() == word and word

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(word)
