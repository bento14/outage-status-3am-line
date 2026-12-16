"""The 3 A.M. Outage Status Page: One Calm Line (make.fun).

Writes the single status line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, one line, not only white space.

Chosen from 25 candidates with a sliced gate per judge criterion
(both-readings premise, first-read laugh, calm/steadying, short and
sharp, fresh) and a 5-pass edit: see CANDIDATES.md. The line is a
real outage update -- down, data safe, humans fixing it -- narrated
by the on-call laptop at 1% with a flickering screen, which is
somehow the calmest voice in the room. That narrator is the twist
and the reassurance at once.
"""

import os

# Second pass, reconsidered against the runner-up ("even I'm calm"):
# "humans are fixing it" stays over "we're fixing it" because the
# narrator is the laptop, not the team -- that distance is its voice,
# and it reassures twice (data safe, and people, not just machines,
# are on it). "the calm one" stays over "even I'm calm": it implies
# the room is rattled without ever naming panic on a status page.
LINE = (
    "Status, 3 a.m.: production's down, data's safe, humans are "
    "fixing it. I'm the on-call laptop at 1%, flickering — "
    "and I'm the calm one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
