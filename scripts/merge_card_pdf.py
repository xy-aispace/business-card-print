#!/usr/bin/env python3
"""Merge front and back single-page PDFs into one two-sided print PDF.

Page 1 = front, page 2 = back. Requires pypdf.

Example:
    python merge_card_pdf.py --front front.pdf --back back.pdf --out business-card-tech.pdf
"""
import argparse
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description="Merge front/back card PDFs")
    ap.add_argument("--front", required=True)
    ap.add_argument("--back", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        sys.exit("Missing dependency: run `pip install pypdf`")

    writer = PdfWriter()
    for src in (args.front, args.back):
        p = Path(src)
        if not p.exists():
            sys.exit(f"PDF not found: {p}")
        for page in PdfReader(str(p)).pages:
            writer.add_page(page)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as f:
        writer.write(f)
    print(f"Two-sided PDF saved: {out.resolve()} ({len(writer.pages)} pages)")


if __name__ == "__main__":
    main()
