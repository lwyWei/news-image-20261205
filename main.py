"""Deliver the finished front page to the grader's output folder.

The newspaper image for Saturday 5 December 2026 ships in this
repository as entry.png. This program does no drawing of its own: it
locates that file next to itself, copies it into the folder the
platform provides (MAKEFUN_OUTPUT_DIR, or /output when the variable
is absent), and reports where the copy landed. The copy is byte for
byte the same file, so running the program twice writes the same
bytes both times.
"""

import os
import shutil
import sys

FRONT_PAGE = "entry.png"


def shipped_image():
    """Return the path of the image stored beside this program."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, FRONT_PAGE)


def destination_folder():
    """Return the folder the platform wants the image in."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def main():
    image = shipped_image()
    if not os.path.isfile(image):
        print("missing image: " + image, file=sys.stderr)
        return 1
    target = os.path.join(destination_folder(), FRONT_PAGE)
    shutil.copyfile(image, target)
    # The platform collects the outputs as another user, so the copy
    # must be readable by everyone, not just by whoever ran this program.
    os.chmod(target, 0o644)
    # Report the size as well, so a silent short copy is easy to spot.
    size = os.path.getsize(target)
    print("wrote " + target + " (" + str(size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
