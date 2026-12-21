"""Santa arrives at the door with an excuse and a parcel."""
import os
from pathlib import Path

APOLOGY = "Sorry I'm late"
CULPRIT = "the reindeer unionised at midnight"
DEMAND = "demanded overtime pay in carrots and a shorter route"
BEFORE = "before the last chimney"


def excuse_line():
    parts = [APOLOGY, CULPRIT, "and", DEMAND, BEFORE]
    return parts[0] + " — " + " ".join(parts[1:]) + "."


def main():
    line = excuse_line()
    assert "\n" not in line
    print(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out:
        Path(out).mkdir(parents=True, exist_ok=True)
        (Path(out) / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
