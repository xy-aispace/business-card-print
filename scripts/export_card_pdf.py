#!/usr/bin/env python3
"""Render a card HTML to a vector PDF (and optional 300dpi PNG) via headless browser.

The PDF keeps native text objects and vector paths; the PNG is only a backup
preview, not the print master. Card size is declared in the HTML @page rule.

Example:
    python export_card_pdf.py --html front.html --pdf front.pdf --png front-300dpi.png
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

CANDIDATE_BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


def find_browser():
    for p in CANDIDATE_BROWSERS:
        if Path(p).exists():
            return p
    for name in ("chrome", "google-chrome", "chromium", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("No Chrome/Edge/Chromium found. Install one, or export the HTML from a desktop vector app.")


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stdout, file=sys.stderr)
        print(proc.stderr, file=sys.stderr)
        sys.exit(f"Browser render failed (exit {proc.returncode})")


def main():
    ap = argparse.ArgumentParser(description="Export card HTML to vector PDF / PNG")
    ap.add_argument("--html", required=True, help="Input HTML file")
    ap.add_argument("--pdf", help="Output vector PDF path")
    ap.add_argument("--png", help="Optional output 300dpi PNG preview")
    ap.add_argument("--width-mm", type=float, default=96.0, help="Canvas width incl. bleed")
    ap.add_argument("--height-mm", type=float, default=60.0, help="Canvas height incl. bleed")
    ap.add_argument("--dpi", type=int, default=300)
    args = ap.parse_args()

    html = Path(args.html).resolve()
    if not html.exists():
        sys.exit(f"HTML not found: {html}")
    uri = html.as_uri()
    browser = find_browser()

    if args.pdf:
        pdf = Path(args.pdf).resolve()
        pdf.parent.mkdir(parents=True, exist_ok=True)
        run([
            browser, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", f"--print-to-pdf={pdf}", uri,
        ])
        print(f"Vector PDF saved: {pdf}")

    if args.png:
        png = Path(args.png).resolve()
        png.parent.mkdir(parents=True, exist_ok=True)
        w = round(args.width_mm / 25.4 * args.dpi)
        h = round(args.height_mm / 25.4 * args.dpi)
        run([
            browser, "--headless=new", "--disable-gpu", "--no-sandbox",
            f"--screenshot={png}", f"--window-size={w},{h}",
            "--force-device-scale-factor=1", uri,
        ])
        print(f"300dpi PNG saved: {png} ({w}x{h})")


if __name__ == "__main__":
    main()
