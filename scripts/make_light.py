#!/usr/bin/env python3
"""Generate light-theme variants of the dark terminal SVGs.

Maps the dark palette to GitHub light-theme equivalents so every card
reads cleanly in both themes. The README references each pair via
<picture> with prefers-color-scheme, same as the contribution snake.

Usage: python3 scripts/make_light.py
Regenerates *-light.svg next to each dark source listed in PAIRS.
Brand traffic-light dots are unchanged (they read fine on white).
"""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Dark -> light. Targets never appear as sources, so sequential
# replacement is safe. All source hex is lowercase in these files.
COLOR_MAP = {
    "#0d1117": "#ffffff",
    "#161b22": "#f6f8fa",
    "#30363d": "#d0d7de",
    "#21262d": "#d8dee4",
    "#e6edf3": "#1f2328",
    "#8b949e": "#656d76",
    "#3fb950": "#1a7f37",
    "#00ff88": "#1a7f37",
}

PAIRS = [
    "banner.svg",
    "wave.svg",
    "neofetch.svg",
    "neural-stack.svg",
    "marquee.svg",
]


def convert(src: Path, dst: Path) -> int:
    text = src.read_text(encoding="utf-8")
    for dark, light in COLOR_MAP.items():
        text = text.replace(dark, light)
    dst.write_text(text, encoding="utf-8")
    # Must stay well-formed XML.
    ET.parse(dst)
    return dst.stat().st_size


def main():
    for name in PAIRS:
        src = ASSETS / name
        dst = ASSETS / name.replace(".svg", "-light.svg")
        if not src.exists():
            print(f"skip: {src} not found", file=sys.stderr)
            continue
        size = convert(src, dst)
        print(f"wrote {dst.relative_to(ROOT)} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
