"""Write the entry for make.fun's 'What Your Phone Battery Really Thinks of You'."""

from pathlib import Path

LINE = (
    "At 3%, I've watched you check the delivery map 38 times. "
    "That burrito is the only one going anywhere."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "entry exceeds 25 words"
    assert len(LINE) <= 200, "entry exceeds 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
