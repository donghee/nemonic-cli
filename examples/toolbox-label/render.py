#!/usr/bin/env python3
"""Render a toolbox/parts-bin label PNG for nemonic-cli.

Defaults: 78mm roll, label 72mm (576px printable width) x 24mm, 8 dots/mm,
48pt Noto Sans CJK KR Bold, text centered. Requires Pillow.
"""
import argparse
import sys

from PIL import Image, ImageDraw, ImageFont

DOTS_PER_MM = 8
WIDTH_PX = 576  # MIP-001 print width (72mm)
DEFAULT_FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_INDEX_KR = 1  # "Noto Sans CJK KR" face inside the .ttc
MARGIN_PX = 16


def pt_to_px(pt: float) -> int:
    return round(pt * 25.4 / 72 * DOTS_PER_MM)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("text", help="label text")
    ap.add_argument("-o", "--output", required=True, help="output PNG path")
    ap.add_argument("--pt", type=float, default=48, help="font size in points (default 48)")
    ap.add_argument("--height-mm", type=float, default=24, help="label height in mm (default 24)")
    ap.add_argument("--font", default=DEFAULT_FONT)
    ap.add_argument("--font-index", type=int, default=FONT_INDEX_KR)
    args = ap.parse_args()

    height_px = round(args.height_mm * DOTS_PER_MM)
    size_px = pt_to_px(args.pt)
    font = ImageFont.truetype(args.font, size_px, index=args.font_index)

    img = Image.new("L", (WIDTH_PX, height_px), 255)
    draw = ImageDraw.Draw(img)
    left, top, right, bottom = draw.textbbox((0, 0), args.text, font=font)
    tw, th = right - left, bottom - top
    if tw > WIDTH_PX - 2 * MARGIN_PX or th > height_px - 2 * MARGIN_PX:
        print(
            f"warning: text {tw}x{th}px exceeds label {WIDTH_PX}x{height_px}px "
            f"minus {MARGIN_PX}px margins; lower --pt",
            file=sys.stderr,
        )
    draw.text(((WIDTH_PX - tw) / 2 - left, (height_px - th) / 2 - top), args.text, font=font, fill=0)
    img.save(args.output)
    print(
        f"{args.output}: {WIDTH_PX}x{height_px}px ({WIDTH_PX / DOTS_PER_MM:g}x{args.height_mm:g}mm), "
        f"{args.pt:g}pt={size_px}px, text {tw / DOTS_PER_MM:.1f}x{th / DOTS_PER_MM:.1f}mm",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
