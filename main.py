"""Little Leaf Kitten: write the kitten picture to /output/entry.png.

The picture ships in this repository as kitten.jpg (a 1024x1024 JPEG).
This program copies it, byte for byte, to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
DEST = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"missing picture: {SOURCE}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    with open(DEST, "rb") as f:
        head = f.read(2)
    if head != b"\xff\xd8":
        raise SystemExit(f"{DEST} is not a JPEG")
    if size > 1_048_576:
        raise SystemExit(f"{DEST} is {size} bytes, over the 1 MiB cap")
    print(f"Wrote {DEST} ({size} bytes)")


if __name__ == "__main__":
    main()
