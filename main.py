"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes exactly one joke to /output/entry.txt: a single line of dialogue
in the voice of a GPS navigation unit speaking to a driver who is
completely lost. Standard library only, no network, fully deterministic:
the same bytes on every run.

The joke: the unit stays in its calm, helpful register and gives a
perfectly ordinary instruction -- turn right in 100 metres -- but the
landmark it picks is a house that looks like the driver's uncle, and it
finishes with the serene confidence of a device that has never once
doubted itself: you will know it when you see it. The laugh comes from
the situation (lost, guided by a machine that is guessing) and from the
machine's cheerful confidence, not from a recalculating gag.
"""

from pathlib import Path

JOKE = (
    "In 100 metres, turn right at the house that looks like your uncle. "
    "You will know it when you see it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = JOKE.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"joke must be 1-200 characters, got {len(line)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read it back: the scorer gates on the exact bytes in this file.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line:
        raise SystemExit("entry.txt does not match the joke")


if __name__ == "__main__":
    main()
