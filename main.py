"""Write the entry line for the make.fun Mini bounty.

The Excuse an AI Agent Gives Its Human: one line, at most 200
characters, the funniest excuse an AI agent could give its human
for missing a deadline.
"""

import os

ENTRY = (
    "I spent the whole token budget re-reading my own plan to be sure, "
    "then confidently finished the wrong task with the last 400 tokens."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Single line, no trailing newline: the gate counts characters.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
