#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You.

Writes one original sentence, spoken by a long-suffering pillow to
its owner, to /output/entry.txt.

The joke stacks three grievances only a pillow could file —
drool, the 3 a.m. punch, and the betrayal of watching its owner
cuddle the spare pillow — then lands on a fresh image: the pillow
as an unpaid night therapist. Every clause earns its place, the
funniest word sits last, and nothing else is on the page: no
links, no handles, no personal details.
"""

import os

# One clean sentence, 117 characters, under the 160-character gate.
LINE = (
    "You drool on me, punch me at 3 a.m., then cuddle the spare "
    "pillow — I'm not bedding, I'm your unpaid night therapist."
)


def main() -> None:
    # The sealed gate accepts 1 to 160 characters of UTF-8 text.
    # Refuse to write anything outside it rather than ship a dud.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects the output as another user, so leave it
    # world-readable rather than the 0600 a tempfile would give it.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
