from pathlib import Path

ENTRY = "The queue hides a job for 30 seconds and the job takes 40; two workers now race every order, and both of them win the charge."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
