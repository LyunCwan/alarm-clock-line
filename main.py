"""Push v3 after 849/2,308: bargain kept, snitch/unemployed threat replaces 6:40 lie."""

import os

TEXT = "Five more minutes and I'll get up like a person with a future — snitch on me and we're both unemployed."
# gate: one line, verified locally 103/160 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
