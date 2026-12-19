"""Write the entry picture to /output/entry.png.

The picture is entry.jpg beside this file: a square 1024x1024 JPEG
(the gate accepts PNG or JPEG) of a tiny, earnest kitchen robot
dusted in flour, proudly holding a hilariously lopsided loaf of
sourdough bread.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        raise FileNotFoundError(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
