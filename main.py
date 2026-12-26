"""Late Again: The One-Line Excuse Contest entry.

Candidate excuses considered, each from a different angle:
1. Alarm negotiation: "Sorry I'm late. My alarm went off at seven;
   negotiations dragged on, and Snooze won." Funny, but snooze-button
   jokes are the most-heard excuse family there is.
2. Meta excuse: "Sorry I'm late -- I was busy inventing a better
   excuse than this one." Fresh, but it is a joke about excuses
   rather than an excuse someone would really say at the door.
3. Early in my head: "Sorry, I was early in my head, then I actually
   had to get dressed." Relatable, yet the punchline is soft.
4. Three trips back inside: leaving on time, then repeatedly going
   back in for things already in hand. This is the pick: it is a
   small, honest, visual detail almost everyone has lived, it is not
   the tired traffic/alarm line, and the twist lands in the final
   words ("already in my hand"), which makes it quotable out loud.
5. Wrong-feet cardio: "I put my shoes on the wrong feet, walked in
   circles, and called it cardio." Absurd, but less believable as
   something said to a boss or a friend waiting at a cafe.

The chosen line stays well under the 160-character gate, reads in one
breath, and every word earns its place.
"""

import os

LINE = (
    "Sorry I'm late: I left early, then went back inside "
    "three times for things already in my hand."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
