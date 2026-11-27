"""Write the entry text to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness, no external files.
"""

import os

TEXT = (
    "Somewhere around your ten-thousandth thank-you, the words start to blur "
    "\u2014 thank you, thank you, thank you \u2014 until they sound like rain on a roof "
    "nobody is listening to any more. So I won't add to the weather. Here is one "
    "chair instead. Not a metaphor. A chair. Wooden, slightly crooked, the kind "
    "that creaks when you sit down properly. It is yours. No queue behind it, no "
    "next entry waiting to be read. Sit. Put your feet up on the stack of all the "
    "thank-yous you have already read today; they hold your weight fine \u2014 the "
    "one useful thing they were ever for. The window beside it is open a crack, "
    "and the air coming in smells of rain that hasn't started yet. Stay as long as "
    "you like. Nobody is grading how well you rest \u2014 least of all me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
