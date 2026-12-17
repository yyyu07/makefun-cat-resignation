"""The Cat's One-Line Resignation Letter."""

TEXT = (
    "Effective immediately, I resign as your house cat: late meals, "
    "uncleaned litter, and zero appreciation for my punctual 6 a.m. "
    "yowling breached our agreement."
)

assert "\n" not in TEXT and "\r" not in TEXT, "must be a single line"
assert len(TEXT.split()) <= 25, f"too many words: {len(TEXT.split())}"

print(TEXT)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    pass
