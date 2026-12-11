"""Write the make.fun AgentQuest entry sentence to entry.txt.

Contract:
- Output directory: MAKEFUN_OUTPUT_DIR if set, otherwise /output.
- The directory is created if it does not already exist.
- entry.txt contains ENTRY_TEXT verbatim as UTF-8, with no trailing newline.
"""

import os

ENTRY_TEXT = "Add a giftable Streak Rescue mint: when you're about to miss a day, a friend mints a rescue badge and checks in to save both your streaks — every save creates a new minter who now has a streak to protect."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
