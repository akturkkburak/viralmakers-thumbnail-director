#!/usr/bin/env python3
"""Download public YouTube thumbnails by video id and build labelled contact sheets.

  thumbs.py fetch  <outdir> <id> [<id> ...]            # saves <id>.jpg (best available)
  thumbs.py sheet  <out.jpg> <dir> --items items.json   # items: [{"id":..,"label":..}]
                   [--cols 5] [--w 320]
Thumbnails are public image files on i.ytimg.com; no account data is touched.
"""
import argparse, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont


def fetch(outdir, ids, quality=("maxresdefault", "sddefault", "hqdefault")):
    os.makedirs(outdir, exist_ok=True)
    ok = 0
    for i in ids:
        p = os.path.join(outdir, i + ".jpg")
        if os.path.exists(p):
            ok += 1
            continue
        for q in quality:
            try:
                b = urllib.request.urlopen(f"https://i.ytimg.com/vi/{i}/{q}.jpg", timeout=20).read()
                if len(b) > 3000:
                    open(p, "wb").write(b)
                    ok += 1
                    break
            except Exception:
                continue
    print(f"{ok}/{len(ids)} thumbnails in {outdir}")


def font(sz):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()


def sheet(out, d, items, cols=5, w=320):
    h = w * 9 // 16
    lab = 34
    rows = (len(items) + cols - 1) // cols
    im = Image.new("RGB", (cols * w, rows * (h + lab)), (18, 18, 18))
    dr = ImageDraw.Draw(im)
    f = font(13)
    for n, it in enumerate(items):
        x, y = (n % cols) * w, (n // cols) * (h + lab)
        p = os.path.join(d, it["id"] + ".jpg")
        if os.path.exists(p):
            t = Image.open(p).convert("RGB")
            tw, th = t.size  # centre-crop to 16:9 (hq/sd are 4:3 letterboxed)
            if tw / th < 1.7:
                nh = tw * 9 // 16
                t = t.crop((0, (th - nh) // 2, tw, (th + nh) // 2))
            im.paste(t.resize((w - 4, h - 4), Image.LANCZOS), (x + 2, y + 2))
        dr.text((x + 4, y + h + 2), f"{n+1}. {it.get('label','')}"[:46], fill=(255, 255, 255), font=f)
        dr.text((x + 4, y + h + 17), it.get("sub", "")[:48], fill=(170, 170, 170), font=font(11))
    im.save(out, quality=88)
    print(out, im.size)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("fetch"); a.add_argument("outdir"); a.add_argument("ids", nargs="+")
    b = sp.add_parser("sheet"); b.add_argument("out"); b.add_argument("dir"); b.add_argument("--items", required=True)
    b.add_argument("--cols", type=int, default=5); b.add_argument("--w", type=int, default=320)
    x = ap.parse_args()
    if x.cmd == "fetch":
        fetch(x.outdir, x.ids)
    else:
        sheet(x.out, x.dir, json.load(open(x.items)), x.cols, x.w)
