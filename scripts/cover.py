#!/usr/bin/env python3
"""Parameterized cover generator per SKILL.md.
Usage: python3 cover.py --spec vertical --ep EP.02 --series "术语系列 · DESIGN TERMS" \
  --title "叫不出名字|就提不出需求" --hook "12 个词，走一遍一家店" \
  --items "THRESHOLD:过渡点,DESIRE LINE:欲望线" --footer-left "《AI时代设计术语手册》" \
  --footer-right "NAME IT." --out cover.png
Specs: horizontal 1920x1080 (paper) / vertical 1080x1920 (ink) / xhs 1080x1440 (ink)."""
import argparse, os
from PIL import Image, ImageDraw, ImageFont

INK, PAPER, ORANGE, GREY = (10,10,10), (250,250,247), (255,77,0), (140,140,140)
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
if not os.path.exists(BOLD):
    BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def F(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, int(size))

def make(spec, ep, series, title_lines, hook, items, foot_l, foot_r, out):
    W, H = {"horizontal": (1920,1080), "vertical": (1080,1920), "xhs": (1080,1440)}[spec]
    dark = spec != "horizontal"
    M = 80 if spec == "horizontal" else 64
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    img = Image.new("RGB", (W,H), bg); d = ImageDraw.Draw(img)
    d.rectangle([0,0,W,14 if spec=="horizontal" else 12], fill=ORANGE)
    # header
    d.text((M,M), "ARCHINTERA 界构实验室", font=F(W*0.028), fill=fg)
    f = F(W*0.028); d.text((W-M-d.textlength(ep,font=f), M), ep, font=f, fill=ORANGE)
    y = M + int(W*0.045); d.line([(M,y),(W-M,y)], fill=fg, width=3)
    # series + title
    compact = spec == "horizontal"
    ty = y + (34 if compact else 50)
    if series:
        d.text((M,ty), series, font=F(34,False), fill=GREY); ty += 58 if compact else 70
    tsize = 128 if dark else (118 if len(title_lines) > 1 else 170)
    for line in title_lines:
        d.text((M,ty), line, font=F(tsize), fill=fg); ty += int(tsize*(1.12 if compact else 1.17))
    ty += 22 if compact else 24
    d.rectangle([M,ty,M+180,ty+16], fill=ORANGE); ty += 38 if compact else 60
    # hook bar
    hsize = 52 if dark else 44
    hook_h = hsize + (32 if compact else 44)
    d.rectangle([M,ty,W-M,ty+hook_h], fill=ORANGE)
    d.text((M+28,ty+(16 if compact else 22)), hook, font=F(hsize), fill=PAPER); ty += hook_h + (32 if compact else 70)
    # items grid 3 cols
    if items:
        rows = (len(items)+2)//3
        cell_w = (W-2*M-24)//3
        avail = H - M - int(W*0.04) - ty - 30
        cell_h = max(72, min(avail//rows - 12, 420))
        for i,(en,zh) in enumerate(items):
            cx = M + (i%3)*(cell_w+12); cy = ty + (i//3)*(cell_h+12)
            d.rectangle([cx,cy,cx+cell_w,cy+cell_h], outline=(90,90,90) if dark else (190,190,190), width=2)
            small = cell_h < 130
            d.text((cx+20,cy+(10 if small else 18)), f"{i+1:02d}", font=F(26 if small else 30), fill=ORANGE)
            size = 30 if small else 34
            while d.textlength(en,font=F(size)) > cell_w-36 and size > 20: size -= 2
            d.text((cx+20,cy+(42 if small else 58)), en, font=F(size), fill=fg)
            if zh and cell_h > 150:
                d.text((cx+20,cy+cell_h-56), zh, font=F(34,False), fill=(190,190,190) if dark else GREY)
    # footer
    fy = H - M - int(W*0.04)
    d.line([(M,fy),(W-M,fy)], fill=fg, width=3)
    d.text((M,fy+int(W*0.012)), foot_l, font=F(W*0.024,False), fill=fg)
    f = F(W*0.024); d.text((W-M-d.textlength(foot_r,font=f), fy+int(W*0.012)), foot_r, font=f, fill=ORANGE)
    img.save(out); print(out, img.size)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--spec", default="vertical", choices=["horizontal","vertical","xhs"])
    p.add_argument("--ep", default="EP.01"); p.add_argument("--series", default="")
    p.add_argument("--title", required=True, help="lines separated by |")
    p.add_argument("--hook", required=True)
    p.add_argument("--items", default="", help="EN:中文,EN:中文")
    p.add_argument("--footer-left", default=""); p.add_argument("--footer-right", default="")
    p.add_argument("--out", default="cover.png")
    a = p.parse_args()
    items = [tuple(x.split(":",1)) if ":" in x else (x,"") for x in a.items.split(",") if x]
    make(a.spec, a.ep, a.series, a.title.split("|"), a.hook, items, a.footer_left, a.footer_right, a.out)
