#!/usr/bin/env python3
"""Capsule subtitle burner per SKILL.md: grey translucent pill hugging text,
floating above bottom edge. No full-width black band.
Library use: draw_capsule(draw_or_img, text, W, H, font_size)
CLI: python3 subtitle.py frame.png "字幕文字" out.png [font_size]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
if not os.path.exists(BOLD):
    BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def draw_capsule(img, text, font_size=52, bottom_margin=90):
    """Draw one capsule subtitle centered, floating bottom_margin px above bottom."""
    W, H = img.size
    overlay = Image.new("RGBA", (W,H), (0,0,0,0)); d = ImageDraw.Draw(overlay)
    # auto-shrink so the capsule never exceeds the side margins (64px each)
    while font_size > 28:
        font = ImageFont.truetype(BOLD, font_size)
        if d.textlength(text, font=font) + 56 <= W - 128: break
        font_size -= 2
    font = ImageFont.truetype(BOLD, font_size)
    tw = d.textlength(text, font=font)
    pad_x, pad_y = 28, 14
    x0 = (W - tw)/2 - pad_x; x1 = (W + tw)/2 + pad_x
    y1 = H - bottom_margin; y0 = y1 - font_size - pad_y*2
    d.rounded_rectangle([x0,y0,x1,y1], radius=(y1-y0)/2, fill=(60,60,60,170))
    d.text(((W-tw)/2, y0+pad_y-4), text, font=font, fill=(250,250,247,255))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")

if __name__ == "__main__":
    src, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
    size = int(sys.argv[4]) if len(sys.argv) > 4 else 52
    draw_capsule(Image.open(src), text, size).save(out)
    print(out)
