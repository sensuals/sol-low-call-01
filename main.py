"""SOL 24h Low Call: one exact lowest-price call for the next 24 hours.

The call commits to a single cent-precise SOL low and ties it to a
concrete market level, so a trader can check it against the tape
and act on it without hedging.
"""

import os

ENTRY = (
    "$121.40: SOL retests its weekly low as the last bounce "
    "failed below resistance and sellers press the breakdown."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
