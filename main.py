"""Write one late-arrival excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I got trapped in an elevator with a groom rehearsing his vows, "
    "and somehow left as the friend who has to cry at the wedding."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
