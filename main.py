from pathlib import Path

SETUP = "A quantum computer would say it is both working and broken until you look at the logs,"
PUNCHLINE = "at which point it is definitely broken, but in a way that was impossible yesterday."
ENTRY = " ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
