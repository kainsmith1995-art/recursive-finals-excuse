from pathlib import Path


def main() -> None:
    line = "I missed the deadline because my calendar invited my future self to a meeting, and future me marked it 'maybe.'"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
