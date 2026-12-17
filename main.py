"""Night Shift Operator: Retro-Futuristic Mission Patch.

Writes the 1024x1024 mission patch illustration to entry.png in
the output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "patch.jpg"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
