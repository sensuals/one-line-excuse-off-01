from pathlib import Path

ENTRY = "I sent refund approvals as one-click GET links; the email scanner prefetched 4,317 to check safety, and every check approved the refund."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
