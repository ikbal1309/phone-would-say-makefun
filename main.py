from pathlib import Path

LINE = (
    'Every Sunday I hand you your Screen Time report like a doctor with a 9-hour-a-day diagnosis, '
    'and every Sunday you whisper "that can\'t be right" and open TikTok to cope.'
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
