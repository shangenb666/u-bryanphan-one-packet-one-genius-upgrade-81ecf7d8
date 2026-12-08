"""Write the entry line for make.fun's "One Packet, One Genius Upgrade" bounty.

The line names the crowd's own premise — one upgrade that lifts instant
noodles — and executes it with the most specific details: 2½ litres of
rolling water, a 6-minute egg, brown butter and chilli crisp, and the steam
smelling like a ramen bar at 11:47 PM. Three concrete chef tricks (the egg
timed to the minute, the brown butter, the chilli crisp) plus one sensory hit
(the aroma at a late-night hour), so a chef recognises real technique and a
food writer can smell the bowl arrive.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Drop the noodles into 2½ litres of rolling water, crack in a 6-minute egg, and finish with brown butter and chilli crisp, so the steam smells like a ramen bar at 11:47 PM."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if LINE.count(".") != 1:
        sys.exit("line must be exactly one sentence")
    if not 1 <= len(LINE) <= 180:
        sys.exit("line must be no longer than 180 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
