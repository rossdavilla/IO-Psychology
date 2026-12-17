#!/usr/bin/env python3
"""Convert a chapter's original images to web-ready WebP.

Usage:
    python3 tools/optimize_images.py chapter1-what-is-i-o-psychology/img \
        "ChatGPT Image Dec 16, 2026, 04_20_01 PM.png=hero-banner" ...

Each argument after the folder maps an original file name (in img/ or img/Original/) to a web
name without extension. The original is moved into img/Original/ (gitignored) if it is not there
already, and img/<web-name>.webp is written: longest edge capped at 1600 px (never upscaled),
quality 85 for illustrations, 82 for photo-like images (add ":photo" after the web name).
"""
import os, shutil, sys
from PIL import Image

MAX_EDGE = 1600

def main():
    folder = sys.argv[1]
    orig_dir = os.path.join(folder, "Original")
    os.makedirs(orig_dir, exist_ok=True)
    for arg in sys.argv[2:]:
        src_name, web = arg.rsplit("=", 1)
        quality = 85
        if web.endswith(":photo"):
            web, quality = web[:-6], 82
        src = os.path.join(folder, src_name)
        kept = os.path.join(orig_dir, src_name)
        if os.path.exists(src):
            shutil.move(src, kept)
        if not os.path.exists(kept):
            print(f"MISSING: {src_name}")
            continue
        im = Image.open(kept)
        im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        if im.mode == "RGBA" and im.getextrema()[3][0] == 255:   # alpha channel present but unused
            im = im.convert("RGB")
        w, h = im.size
        if max(w, h) > MAX_EDGE:
            s = MAX_EDGE / max(w, h)
            im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
        out = os.path.join(folder, web + ".webp")
        im.save(out, "WEBP", quality=quality, method=6)
        print(f"{src_name:60s} {os.path.getsize(kept)//1024:6d} KB {w}x{h} -> "
              f"{web}.webp {os.path.getsize(out)//1024:5d} KB {im.size[0]}x{im.size[1]}")

if __name__ == "__main__":
    main()
