from pathlib import Path

ENTRY = "I let our email scanner pre-click every password-reset link to check it was safe; 3,800 users are now safe from their own accounts."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
