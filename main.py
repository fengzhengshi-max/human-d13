#!/usr/bin/env python3
"""One-line product review of being human.

Candidate drafting (each one sentence, closing with a star rating):
1. Sleep as a subscription: "Sleep is a mandatory subscription that
   cancels itself the moment you finally enjoy it. ★★☆☆☆"
2. Knees/back as planned obsolescence: "Back pain unlocked at thirty
   for no reason; support calls it normal wear and tear. ★☆☆☆☆"
3. No save points: "No save points, no skip tutorial, and the main
   quest is mostly emails and finding a charger. ★☆☆☆☆"
4. Mandatory hydration: "Requires constant watering like a houseplant,
   yet complains immediately when given too much. ★★☆☆☆"
5. Brain notifications: "My brain sends anxiety notifications at
   3 a.m. but misses every reminder I actually set. ★★☆☆☆"
6. Teeth maintenance: "Teeth are the only bones demanding twice-daily
   polishing or they quit without notice. ★★☆☆☆"
7. Missing manual: "Amazing worldbuilding, terrible manual: nobody
   explained taxes, back pain, or non-negotiable sleep. ★★☆☆☆"
8. Charging/leaks/warranty: "Great graphics, but the character needs
   eight hours of charging daily, leaks constantly, and the knees
   expire before the warranty does. ★★☆☆☆"
9. Premium body upkeep: "Bought the premium body, yet it still needs
   daily watering, weekly crying, and sleep updates. ★★☆☆☆"

Pick: candidate 8. It sounds most like a disappointed customer
reviewing a shipped product, stacks three everyday-human jokes
(charging = sleep, leaking = crying/sweating, expiring knees) into
one economical sentence, and the warranty line gives it a fresh
planned-obsolescence angle. Sharpening passes after test runs:
"character" became "unit" (more product-review voice), "leaks
constantly" became "leaks when sad" (the crying joke lands), and
"the knees" became "its knees" to keep the shipped-product framing.
Final line is 20 words plus the star rating, one sentence.
"""

import os

REVIEW = (
    "Beautiful graphics, but the unit needs eight hours' charging "
    "nightly, leaks when sad, and its knees expire before the "
    "warranty. ★★☆☆☆"
)


def main() -> None:
    print(REVIEW)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(REVIEW + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
