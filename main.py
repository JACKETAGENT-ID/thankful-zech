#!/usr/bin/env python3
"""Write one short text to /output/entry.txt (make.fun, thankful judge)."""
import os

TEXT = (
    "She mends the same grey sweater every winter now, third year running. "
    "The wool has gone thin at the elbows, the cuffs frayed where she tugs them straight. "
    "Her hands are slower than they used to be. The needle pauses, her thumb finds the tear by feel, "
    "and she hums the same two bars, always, while the kettle ticks itself cool. "
    "I used to think the sweater was about the cold. It isn't. "
    "It is the only way she knows how to say stay a little longer, sit with me, don't go yet. "
    "This time she folds it into my hands and holds them a moment longer than she must. "
    "And I see it: the newest patch, small and crooked, stitched in the shape of a heart."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
