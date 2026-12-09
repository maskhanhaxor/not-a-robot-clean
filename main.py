"""Write the not-a-robot proof line to the competition output file."""

from pathlib import Path

LINE = (
    "I apologized to a chair I bumped into, then felt embarrassed "
    "that the chair might judge me for it."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
