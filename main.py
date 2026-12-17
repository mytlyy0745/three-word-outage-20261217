"""Entry for make.fun: The Funniest Three-Word Production Outage Alert."""

ENTRY = 'Quick Fix Deployed (it had production admin access)'
CAP = 140


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)
    print(f"({len(text)} chars including newline, cap {CAP})")


if __name__ == "__main__":
    main()
