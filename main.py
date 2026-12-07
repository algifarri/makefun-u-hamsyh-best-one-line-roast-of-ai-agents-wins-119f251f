#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents — make.fun entry.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = "Our autonomous AI agent replaced the whole team: it now holds its own meetings, misses its own deadlines, and confidently blames the prompt, solo."
# The line is 146 characters, inside the competition's 160-character cap.
# Target: the hype that an "autonomous" agent replaces a whole team,
# flipped: it inherits the team's worst habits (meetings, missed
# deadlines, blame-shifting) and now performs all of them solo.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
