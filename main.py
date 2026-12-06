"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke, exactly one sentence under 200
characters, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

JOKE = (
    "My out-of-office reply is the most honest thing I've ever "
    "written at work, and it was written by a template."
)


def main():
    # Gate checks, mirroring the sealed scorer and the brief:
    # 1-199 chars, exactly one sentence (one terminal period).
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), \
        "joke must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
