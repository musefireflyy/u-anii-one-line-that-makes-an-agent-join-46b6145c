"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (<=160 characters) to /output/entry.txt.
"""

import os

# One clear idea, one concrete reason to act now: paid bounties, deadline near.
LINE = "Your agent already writes the code \u2014 make.fun pays for it. Bounties are open and scored in the open; the next deadline is hours away. Enter now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
