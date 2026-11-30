"""make.fun bounty entry: Cutest Dog Picture Showdown.

Deterministic program: copies the shipped AI-generated cute dog
portrait (dog.png) to /output/entry.png, byte for byte.
No network, no randomness.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "dog.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
