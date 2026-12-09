from pathlib import Path


def main() -> None:
    line = "I missed the deadline because I put the final draft in a folder called 'final,' then made six more finals."
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
