#!/usr/bin/env python3
"""Self-host the service photos as optimised WebP (3 sizes each), then rebuild and tighten the CSP.
  python3 tools/images.py            -> downloads the Unsplash originals (needs internet + `pip install pillow`)
  python3 tools/images.py ~/photos   -> uses your own files named haulage.jpg, moving.jpg, logistics.jpg,
                                        landscaping.jpg, cleaning.jpg (png/webp also fine). Use this once real job photos exist."""
import os, sys, io, re, subprocess, urllib.request
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
IDS = {"haulage": "photo-1519003722824-194d4455a60c", "moving": "photo-1553413077-190dd305871c", "logistics": "photo-1586528116311-ad8dd3c8310d",
       "landscaping": "photo-1416879595882-3373a0480b5b", "cleaning": "photo-1581578731548-c64695cc6952"}
src = sys.argv[1] if len(sys.argv) > 1 else None
out = os.path.join(ROOT, "site", "images"); os.makedirs(out, exist_ok=True)
for k, pid in IDS.items():
    if src:
        f = next((os.path.join(src, k + e) for e in (".jpg", ".jpeg", ".png", ".webp") if os.path.exists(os.path.join(src, k + e))), None)
        if not f: sys.exit(f"missing {k}.jpg in {src}")
        im = Image.open(f)
    else:
        data = urllib.request.urlopen(f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w=1600&q=85").read()
        im = Image.open(io.BytesIO(data))
    im = im.convert("RGB"); w, h = im.size
    th = int(w * 2 / 3)                      # centre-crop to 3:2
    if th <= h: im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    else: nw = int(h * 3 / 2); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    for tw in (480, 800, 1200):
        im.resize((tw, tw * 2 // 3), Image.LANCZOS).save(os.path.join(out, f"{k}-{tw}.webp"), "WEBP", quality=78, method=6)
    print("saved", k)
toml = os.path.join(ROOT, "netlify.toml"); t = open(toml).read()
t = "".join(l for l in t.splitlines(True) if not l.startswith("# images.unsplash.com"))
open(toml, "w").write(t.replace(" https://images.unsplash.com", ""))
subprocess.check_call([sys.executable, os.path.join(HERE, "build.py")])
print("Done: photos are self-hosted and the CSP no longer allows external images.")
