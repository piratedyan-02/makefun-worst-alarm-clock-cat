#!/usr/bin/env python3
"""Copy the entry image to /output/entry.jpg.

Entry for the make.fun bounty "World's Worst Alarm Clock: Wake the Cat"
($2, https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3),
by @piratedyan-02. Deterministic: the same bytes are written on every run.
"""
import os, shutil
from pathlib import Path
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).resolve().parent / "entry.jpg", output_dir / "entry.jpg")
if __name__ == "__main__":
    main()
