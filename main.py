"""Ship the 5 December 2026 front page to the output directory.

This entry's program is deliberately small: the finished newspaper
front page is stored in this repository as entry.png, and the
program's only job is to place a copy of it where the platform
collects results. It reads the destination from MAKEFUN_OUTPUT_DIR
and falls back to /output, copies the image there, and leaves the
copy readable by every user. Because the copy is an exact duplicate
of the stored file, two runs always produce identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def stored_front_page():
    """Locate the front page stored next to this program."""
    return Path(__file__).resolve().parent / IMAGE_NAME


def results_folder():
    """Return the platform's output folder, creating it if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def deliver():
    """Copy the stored front page into the results folder."""
    source = stored_front_page()
    if not source.is_file():
        print("front page missing: " + str(source), file=sys.stderr)
        return 1
    target = results_folder() / IMAGE_NAME
    shutil.copyfile(source, target)
    # The platform gathers the outputs as a different user, so the
    # delivered copy has to be readable by everyone, not just the
    # user who ran this program.
    os.chmod(target, 0o644)
    # Show the delivered size too, so a truncated copy is obvious.
    delivered_bytes = os.path.getsize(target)
    print("delivered " + str(target) + " (" + str(delivered_bytes) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
