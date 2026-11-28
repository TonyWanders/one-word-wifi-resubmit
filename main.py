"""One Word for Your Wi-Fi resubmit.

The word is "Cliffhanger": home Wi-Fi never drops at a dull moment,
it freezes mid-sentence, mid-scene, right at the reveal, so every
connection ends on a cliffhanger. One word, no newline, exactly what
the gate expects (1-20 UTF-8 characters).
"""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("Cliffhanger")


if __name__ == "__main__":
    main()
