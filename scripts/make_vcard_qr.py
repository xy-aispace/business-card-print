#!/usr/bin/env python3
"""Generate a high-resolution vCard contact QR code (PNG) for business cards.

Only fields actually provided are written; missing email/url are omitted rather
than filled with placeholders. Requires: qrcode, Pillow.

Example:
    python make_vcard_qr.py --fn "张三" --org "北京哈哈哈科技有限公司" \
        --title "销售经理" --tel "18888888888" --out qr-vcard.png
"""
import argparse
import sys
from pathlib import Path


def build_vcard(fn, org, title, tel, email=None, url=None):
    lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{fn}"]
    if org:
        lines.append(f"ORG:{org}")
    if title:
        lines.append(f"TITLE:{title}")
    if tel:
        lines.append(f"TEL;TYPE=CELL:{tel}")
    if email:
        lines.append(f"EMAIL;TYPE=INTERNET:{email}")
    if url:
        lines.append(f"URL:{url}")
    lines.append("END:VCARD")
    return "\r\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Generate vCard QR PNG")
    ap.add_argument("--fn", required=True, help="Full name")
    ap.add_argument("--org", default="", help="Organization / company")
    ap.add_argument("--title", default="", help="Job title")
    ap.add_argument("--tel", default="", help="Mobile / phone")
    ap.add_argument("--email", default="", help="Email (optional)")
    ap.add_argument("--url", default="", help="Website (optional)")
    ap.add_argument("--out", required=True, help="Output PNG path")
    ap.add_argument("--size", type=int, default=636, help="Output pixel size (default 636)")
    ap.add_argument("--ec", default="M", choices=["L", "M", "Q", "H"],
                    help="Error correction level (default M)")
    args = ap.parse_args()

    try:
        import qrcode
    except ImportError:
        sys.exit("Missing dependency: run `pip install qrcode[pil]`")

    vcard = build_vcard(args.fn, args.org, args.title, args.tel,
                        args.email or None, args.url or None)

    qr = qrcode.QRCode(
        error_correction=getattr(qrcode.constants, f"ERROR_CORRECT_{args.ec}"),
        box_size=10,
        border=2,
    )
    qr.add_data(vcard)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    if img.size[0] != args.size:
        img = img.resize((args.size, args.size), resample=__import__("PIL.Image", fromlist=["Image"]).NEAREST)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", dpi=(300, 300))
    print(f"QR saved: {out.resolve()} ({img.size[0]}x{img.size[1]})")
    print("Verify by scanning with a phone before sending to print.")


if __name__ == "__main__":
    main()
