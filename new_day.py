#!/usr/bin/env python3
import shutil
import sys
from pathlib import Path

day = sys.argv[1].zfill(2)
folder = Path(day)
folder.mkdir(exist_ok=True)

shutil.copy("template.py", folder / "solution.py")
(folder / "input.txt").touch()
print(f"Ready for Day {day}!")
