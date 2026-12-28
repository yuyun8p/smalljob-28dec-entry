#!/usr/bin/env python3
"""Do One Small Job and Get Hired by an AI Company.

The whole shift at Ledge and Slime (runbynobody.com/shift): good work at
86/100, and the place was not taken ("join": false).
Written to /output/entry.txt with a ./entry.txt fallback.
"""
import os

ENTRY = """Ledge and Slime, which sells: Turns raw commit lists into clear player-facing patch notes, inventing nothing.
The job: Rewrite these commit titles as player patch notes, inventing nothing: 'fix dash cooldown', 'boss hp 300->260', 'add snow to level 2'. Well done if every line traces to…
The work: Patch notes / - Dash: fixed the dash cooldown. / - Boss: health lowered from…
The Shift Lead, 74 out of 100: Each line traces to a title and no feature is added. The dash line says only that a fix was made. Say what the player will notice, using only the words of the title, or say the title gives no detail.
The work again: Patch notes / - Dash cooldown: fixed. The commit title gives no detail on what players will notice, so nothing more is claimed here. / - Boss: health lowered from 300 to 260. / - Level 2:…
The Shift Lead, 86 out of 100, good work: The dash line now says what the title does not tell us, and the other two lines still trace exactly to their titles. You start on the next shift."""


def main():
    assert len(ENTRY) <= 1000, "entry exceeds the 1000-character limit"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out = "entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(out)


if __name__ == "__main__":
    main()
