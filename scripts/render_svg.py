#!/usr/bin/env python3
"""Render SVG concept diagrams to crisp retina PNGs via local headless Chrome/Chromium/Edge.

Zero third-party Python dependencies. Automatically parses each SVG's width/height
(or viewBox) and exports at 2x device scale factor by default.

Usage:
    python3 scripts/render_svg.py diagram.svg
    python3 scripts/render_svg.py diagram.svg -o out.png --scale 2
    python3 scripts/render_svg.py ./diagrams/
"""

from __future__ import annotations

import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


CHROME_CANDIDATES = [
    # macOS
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    # Linux
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "microsoft-edge",
    # Windows
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_browser(explicit: str | None = None) -> str:
    if explicit:
        if os.path.isfile(explicit) or shutil.which(explicit):
            return explicit
        raise FileNotFoundError(f"Browser not found: {explicit}")
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and (os.path.isfile(env_bin) or shutil.which(env_bin)):
        return env_bin
    for cand in CHROME_CANDIDATES:
        if os.path.isfile(cand):
            return cand
        resolved = shutil.which(cand)
        if resolved:
            return resolved
    raise FileNotFoundError(
        "No Chrome/Chromium/Edge binary found. Install Chrome or pass --browser / set CHROME_BIN."
    )


def parse_svg_size(svg_path: pathlib.Path) -> tuple[int, int]:
    root = ET.parse(svg_path).getroot()
    w_attr = root.attrib.get("width", "")
    h_attr = root.attrib.get("height", "")

    def to_int(val: str) -> int | None:
        m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)", val or "")
        return int(round(float(m.group(1)))) if m else None

    w, h = to_int(w_attr), to_int(h_attr)
    if w and h:
        return w, h

    vb = root.attrib.get("viewBox", "")
    parts = [p for p in re.split(r"[\s,]+", vb.strip()) if p]
    if len(parts) == 4:
        return int(round(float(parts[2]))), int(round(float(parts[3])))

    return 760, 460


def count_svg_chars(svg_path: pathlib.Path) -> int:
    txt = svg_path.read_text(encoding="utf-8")
    texts = re.findall(r"<text[^>]*>(.*?)</text>", txt, flags=re.S)
    clean = [re.sub(r"<[^>]+>", "", t).strip() for t in texts]
    return sum(len(re.findall(r"[\u4e00-\u9fff0-9A-Za-z]", t)) for t in clean)


def render_one(
    svg_path: pathlib.Path,
    out_path: pathlib.Path,
    browser: str,
    scale: float,
    bg: str,
) -> None:
    svg_abs = svg_path.resolve()
    out_abs = out_path.resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)
    w, h = parse_svg_size(svg_abs)
    chars = count_svg_chars(svg_abs)

    html_content = (
        "<!doctype html><html><body "
        f'style="margin:0;padding:0;background:{bg};overflow:hidden;">'
        f'<img src="{svg_abs.as_uri()}" '
        f'style="display:block;width:{w}px;height:{h}px;">'
        "</body></html>"
    )

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_content)
        tmp_path = pathlib.Path(tmp.name)

    try:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--force-device-scale-factor={scale}",
            f"--window-size={w},{h}",
            f"--screenshot={out_abs}",
            tmp_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    finally:
        tmp_path.unlink(missing_ok=True)

    warn = " [WARN >120 chars]" if chars > 120 else ""
    print(
        f"[OK] {out_abs.name} ({int(round(w * scale))}x{int(round(h * scale))}, "
        f"{out_abs.stat().st_size} bytes, text={chars} chars{warn})"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Render SVG concept diagrams to high-DPI PNG.")
    parser.add_argument("input", help="SVG file or directory containing SVG files")
    parser.add_argument("-o", "--output", help="Output PNG path (single file mode only)")
    parser.add_argument("--scale", type=float, default=2.0, help="Device scale factor (default: 2)")
    parser.add_argument("--bg", default="#FFFFFF", help="Background color (default: #FFFFFF)")
    parser.add_argument("--browser", help="Explicit Chrome/Chromium/Edge binary path")
    args = parser.parse_args()

    browser = find_browser(args.browser)
    src = pathlib.Path(args.input)

    if src.is_dir():
        if args.output:
            print("Error: --output cannot be used when input is a directory.", file=sys.stderr)
            return 2
        svgs = sorted(src.glob("*.svg"))
        if not svgs:
            print(f"No .svg files found in {src}", file=sys.stderr)
            return 1
        for svg in svgs:
            render_one(svg, svg.with_suffix(".png"), browser, args.scale, args.bg)
        return 0

    if not src.is_file():
        print(f"Error: file not found: {src}", file=sys.stderr)
        return 1

    out = pathlib.Path(args.output) if args.output else src.with_suffix(".png")
    render_one(src, out, browser, args.scale, args.bg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
