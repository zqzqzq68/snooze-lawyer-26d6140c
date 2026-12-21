"""Write one short excuse for sleeping through an alarm.

The joke needs a setup and a payoff in a single muttered line: the
sleeper did hear the alarm, bargained with it inside the dream, and
the bargain somehow became binding. The dream lawyer is the specific,
believable-feeling detail that makes the lie land.
"""

import os

EXCUSE = (
    "I heard the alarm, negotiated a five-minute extension in my "
    "dream, and the dream lawyer made it binding until noon."
)


def main() -> None:
    """Write the excuse as the single line of /output/entry.txt."""
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
