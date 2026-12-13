#!/usr/bin/env python3
"""book_html.py : rebuild gm_tools/s7_avondboek.html from the .md, keeping the existing <head> (styles)."""
import subprocess
from pathlib import Path
G = Path(__file__).resolve().parents[3] / "gm_tools"
old = (G / "s7_avondboek.html").read_text()
new = subprocess.run(["pandoc", "-s", str(G / "s7_avondboek.md"), "--metadata", "title=Sessie 7, zondag 13 dec 2026: het avondboek"], capture_output=True, text=True, check=True).stdout
(G / "s7_avondboek.html").write_text(old[:old.index("</head>")] + new[new.index("</head>"):])
