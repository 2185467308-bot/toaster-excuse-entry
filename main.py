"""Write one first-person toaster excuse for burning breakfast.

Draft 1 (built in the open window): candidates weighed for concrete
detail, a petty toaster grudge, and a punchline in the back half.
The burnt-raisin-in-the-coil line won over the dial-left-on-6 line
(familiar) and the cat-bumped-the-knob line (blames a third party).
Revision 1 named the left coil, dated the grudge to Tuesday, and
turned hiding it into destroying the evidence. Revision 2 tightened
"has been smoking" to "has smoked" and added "today" so the crime
lands as a deliberate act this morning, not a vague accident.
"""

import os

LINE = (
    "That raisin you left wedged in my left coil has smoked since "
    "Tuesday, so today I cremated your toast to destroy the evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
