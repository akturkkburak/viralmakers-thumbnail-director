#!/usr/bin/env python3
"""QC helper for thumbnail candidates.

  qc_preview.py finalize <in> <out.jpg>            # centre-crop to 16:9, resize to 1920x1080, JPEG <2MB
  qc_preview.py board <out.jpg> <img> [<img> ...]  # each candidate at 960 / 320x180 / 160x90 on one board
  qc_preview.py feed <out.jpg> <candidate> <dir>   # candidate placed among other thumbnails at 320x180
                                                   # (dir = competitor/reference jpgs) on dark + light UI

The board/feed images are what the director must actually open and look at before scoring.
"""
import os, sys, glob, random
from PIL import Image, ImageDraw, ImageFont


def to169(im):
    w, h = im.size
    if abs(w / h - 16 / 9) > 0.01:
        if w / h > 16 / 9:
            nw = int(h * 16 / 9); im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
        else:
            nh = int(w * 9 / 16); im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    return im


def finalize(src, out):
    im = to169(Image.open(src).convert("RGB")).resize((1920, 1080), Image.LANCZOS)
    q = 93
    while True:
        im.save(out, quality=q, optimize=True)
        if os.path.getsize(out) < 2_000_000 or q <= 70:
            break
        q -= 4
    print(out, im.size, f"{os.path.getsize(out)/1e6:.2f}MB q={q}")


def font(s):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()


def board(out, imgs):
    rowh = 540 + 40
    bd = Image.new("RGB", (960 + 20 + 320 + 20 + 160 + 20, rowh * len(imgs)), (15, 15, 15))
    d = ImageDraw.Draw(bd)
    for n, p in enumerate(imgs):
        im = to169(Image.open(p).convert("RGB")); y = n * rowh
        bd.paste(im.resize((960, 540), Image.LANCZOS), (0, y + 30))
        bd.paste(im.resize((320, 180), Image.LANCZOS), (980, y + 30))
        bd.paste(im.resize((160, 90), Image.LANCZOS), (1320, y + 30))
        d.text((4, y + 6), f"{n+1}. {os.path.basename(p)}   | 960 | 320x180 | 160x90", fill="white", font=font(16))
    bd.save(out, quality=90); print(out, bd.size)


def feed(out, cand, d, n=11, seed=7):
    others = sorted(glob.glob(os.path.join(d, "*.jpg")))
    random.Random(seed).shuffle(others)
    tiles = others[:n]; tiles.insert(5, cand)
    W, H, cols = 320, 180, 4
    rows = (len(tiles) + cols - 1) // cols
    bd = Image.new("RGB", (cols * (W + 16) + 16, rows * (H + 16) + 16), (15, 15, 15))
    for i, p in enumerate(tiles):
        im = to169(Image.open(p).convert("RGB")).resize((W, H), Image.LANCZOS)
        bd.paste(im, (16 + (i % cols) * (W + 16), 16 + (i // cols) * (H + 16)))
    bd.save(out, quality=90); print(out, bd.size, "candidate is tile #6 (row 2, col 2)")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "finalize": finalize(sys.argv[2], sys.argv[3])
    elif c == "board": board(sys.argv[2], sys.argv[3:])
    elif c == "feed": feed(sys.argv[2], sys.argv[3], sys.argv[4])
    else: sys.exit(__doc__)
