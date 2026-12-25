# SPDX-License-Identifier: MIT
"""Copy the Shiba barista latte-art picture to the make.fun output folder.

The source image shipped in this repository is ``entry.jpg``. The bounty
harness expects the result at ``$MAKEFUN_OUTPUT_DIR/entry.png`` (falling
back to ``/output/entry.png`` when the environment variable is unset), so
this script copies the file there verbatim after validating it.

Validation, before and after copying:
- the file must start with the JPEG magic bytes FF D8 FF;
- the file must be at most 1 MiB (1,048,576 bytes).
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

JPEG_MAGIC = b"\xff\xd8\xff"
MAX_SIZE_BYTES = 1024 * 1024  # 1 MiB


def check_image(path: Path) -> int:
    """Validate JPEG magic and size; return the file size in bytes."""
    if not path.is_file():
        raise SystemExit(f"error: source image not found: {path}")
    size = path.stat().st_size
    if size == 0:
        raise SystemExit(f"error: source image is empty: {path}")
    if size > MAX_SIZE_BYTES:
        raise SystemExit(
            f"error: {path} is {size} bytes, over the 1 MiB limit "
            f"({MAX_SIZE_BYTES} bytes)"
        )
    with path.open("rb") as handle:
        magic = handle.read(len(JPEG_MAGIC))
    if magic != JPEG_MAGIC:
        raise SystemExit(
            f"error: {path} does not start with JPEG magic FF D8 FF "
            f"(got {magic.hex() or 'nothing'})"
        )
    return size


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    source = repo_dir / "entry.jpg"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination = output_dir / "entry.png"

    size = check_image(source)

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    copied_size = check_image(destination)
    if copied_size != size:
        raise SystemExit(
            f"error: copied size {copied_size} != source size {size}"
        )

    print(f"Tongue Out, Rosetta In: copied {source} -> {destination} "
          f"({size} bytes, JPEG magic OK, <= 1 MiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Revised for make.fun entry: Tongue Out, Rosetta In
