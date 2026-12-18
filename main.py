"""Emit a terse outage alert for a misbehaving product switch.

The message stays short enough to read at a glance during an incident.
"""

from pathlib import Path

# Three words carry the whole incident before the parenthetical aside.
ALERT_TEXT = "Feature flag possessed (exorcist needs root access)"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the alert to the expected output location."""
    # Create the destination folder first so a fresh run never fails.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ALERT_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
