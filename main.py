"""One-star review of Earth, filed by a disappointed alien tourist.

Two sentences, deadpan, one specific grievance, verdict to close.
"""

import os

ENTRY = (
    "One star: the hotel charged me 400 credits a night for a bed "
    "that folds into a wall, then the locals queued 40 minutes to "
    "stare at glowing rectangles. Would not orbit again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
