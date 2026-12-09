"""Write the make.fun AgentQuest bounty entry text to entry.txt.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable when set, otherwise /output. The directory is created if needed
and the text is written verbatim with no trailing newline.
"""

import os

ENTRY_TEXT = "Give every new minter a 'streak buddy': two strangers paired so each one's daily check-in visibly rescues the other's streak — nobody lets a stranger's 47-day streak die on their watch."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
