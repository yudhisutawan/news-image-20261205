#!/usr/bin/env python3
"""news-image-20261205 entry: copy the bundled image to /output/entry.png.

Standard library only. No network. Deterministic: the same bytes every run.
The image is a 1024x1024 broadsheet of 48 stories verified against reporting
first published on Saturday 5 December 2026; it was drawn at build time by
draw.py (see TOURNAMENT.md for the 7-candidate tournament it won). The
winner is candidate A: masthead + hero + UTC timeline + six region sections.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)

# Self-check the gate limits (PNG signature, size, dimensions), stdlib only.
with open(src, "rb") as fh:
    head = fh.read(33)
assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
width = int.from_bytes(head[16:20], "big")
height = int.from_bytes(head[20:24], "big")
size = os.path.getsize(src)
assert size <= 1048576, f"entry.png is {size} bytes, over the 1 MiB cap"
assert width <= 1024 and height <= 1024, f"entry.png is {width}x{height}"
print(f"wrote {dst} ({width}x{height}, {size} bytes)", file=sys.stderr)
