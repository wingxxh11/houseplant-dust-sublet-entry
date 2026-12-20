"""One line from a houseplant that has given up.

The plant stopped waiting for its owner and sublet half its pot
to the dust back in March. The dust turns out to be the reliable
tenant: it pays on time, never moves the plant for guests, and
never pretends one ice cube is a watering schedule.
"""

import os

TEXT = (
    "I sublet half my pot to the dust in March; it pays on "
    "time, never moves me for guests, and never calls one "
    "ice cube a watering schedule."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 160 characters, one line.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    # Judge brief: sublet tenancy, moved-for-guests grievance,
    # and the ice-cube schedule split must survive any edit.
    for token in ("sublet half my pot", "dust in March",
                  "pays on time", "moves me for guests",
                  "one ice cube a watering schedule"):
        assert token in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
