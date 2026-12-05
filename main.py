"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story (at most 1000 characters)
to /output/entry.txt, the file the grader reads.

The story lives in story.txt next to this file so it stays readable
and editable; this program only copies it verbatim to the output path,
so every run produces byte-identical output.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(os.path.join(HERE, "story.txt"), encoding="utf-8") as f:
        story = f.read()

    # The gate requires 1..1000 characters of UTF-8 text, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not story.strip():
        raise SystemExit("story.txt is empty")
    if len(story) > 1000:
        raise SystemExit(
            f"story is {len(story)} characters, over the 1000-character limit"
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(story)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
