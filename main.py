from pathlib import Path

ENTRY = "I kept backups for one day to cut costs; the corruption ran for two, so every restore point for 2.1 million accounts restores the corruption. Restore success: 100%."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
