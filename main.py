# The umbrella speaks for itself: no narrator, no weather report.
# Its excuse needs a motive, not just a location where it was left.
# Broken ribs give it a body; the wind gives it an enemy.
# A taxi back seat is the classic umbrella retirement home.
# The twist: vanishing was not carelessness, it was self-preservation.
# One line, well under 280 characters, quotable on first read.
import os

LINE = (
    "I didn't vanish when it rained, I'm in witness protection: the "
    "wind flipped me inside out, broke three of my ribs, and the taxi "
    "was the only getaway car that takes umbrellas."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
