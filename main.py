"""One-line Wi-Fi excuse entry: the router explains itself."""

import os

# The excuse, in the router's own voice, kept under the 200-character gate.
LINE = (
    "Sorry, I dropped you: forty-one devices is a small town, and the printer "
    "won the mayoral election and rezoned your laptop as a pothole."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
