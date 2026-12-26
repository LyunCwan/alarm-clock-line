"""One line said to an alarm clock: a half-asleep bargain and a lie about 6:40."""

import os

TEXT = "Shh — say I got up at 6:40, and tonight I swear I'll set you like I mean it."
# gate: one line, 1-160 chars, spoken to the clock; bargain = lie about 6:40
# in exchange for setting it properly tonight, deadpan, no explanation


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
