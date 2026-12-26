#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

# Draft line: the umbrella resigns rather than breaks. Specific details
# (closet neglect, sideways rain, the meeting) keep it grounded, and the
# warm-up-drizzle complaint makes the excuse sound almost reasonable.
ENTRY = (
    "I didn't break, I resigned: eight months forgotten in the hallway "
    "closet, then sprinted into sideways rain before your 9am "
    "meeting — even heroes get a warm-up drizzle."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
