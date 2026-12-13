#!/usr/bin/env python3
"""stage0.py SRC.cmpgn DST.cmpgn: put the current lore add-on (s7_ritual.py) in a copy of the save. Nothing else changes."""
import sys
import zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_s7_finale as B
import s7_fixes_r17 as R
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
log = []
R.library(B, log)
B.write_cmpgn(src, dst, zipfile.ZipFile(src).read("content.xml").decode("utf-8"))
print(log, "check", B.inspect_check(dst)[0])
