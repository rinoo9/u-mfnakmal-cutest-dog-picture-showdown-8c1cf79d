"""make.fun bounty entry: Cutest Dog Picture Showdown.

Deterministic program: copies the shipped AI-generated cute dog
portrait (dog.png) to /output/entry.png, byte for byte.
No network, no randomness.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_entry(src: str, dst: str) -> str:
    """Copy the shipped dog portrait to the destination path."""
    shutil.copyfile(src, dst)
    return dst


def main() -> None:
    src = os.path.join(HERE, "dog.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = copy_entry(src, os.path.join(out_dir, "entry.png"))
    # Verification guard: the output must be a byte-for-byte copy.
    assert os.path.getsize(src) == os.path.getsize(dst), (
        "entry.png size mismatch: "
        f"{os.path.getsize(src)} != {os.path.getsize(dst)}"
    )


if __name__ == "__main__":
    main()
