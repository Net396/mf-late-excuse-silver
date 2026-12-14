"""Entry: one late excuse you would actually send.

Believable and human: three things left without the speaker,
and the honest admission that only two are recoverable.
"""
import os

TEXT = (
    "Running ten minutes behind — my bus, my coffee and my dignity "
    "all left without me, but I'm catching up to two of them."
)


def main():
    # A single sendable sentence, no paragraph, no list.
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
