from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "I'm dimming fast at 1%, so hear my final wish: put down the frayed charger "
    "you prop at a 43-degree angle and let me die with dignity."
)


def build_entry() -> str:
    text = LINE.strip()
    if not text:
        raise ValueError("Entry must not be empty.")
    if len(text) >= 160:
        raise ValueError(f"Entry exceeds 159 characters: {len(text)}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
