"""Entry for make.fun: The Funniest Three-Word Production Outage Alert.

Format: a three-word outage alert, plus one parenthetical aside.
The joke escalates twice: production is down, the rollback is down
too, and the only backup is a screenshot of this very alert — a
perfect record of the disaster, and no way out of it.
"""

ENTRY = "Rollback Also Down (only backup: screenshot of this alert)"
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
