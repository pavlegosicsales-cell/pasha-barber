"""Create 800w and 1200w JPEG variants of every large photo in images/web for phone srcset."""
import os, sys
from PIL import Image

web = sys.argv[1]
for f in sorted(os.listdir(web)):
    if not f.endswith(".jpg") or "-poster" in f or f.endswith(("-800.jpg", "-1200.jpg")):
        continue
    src = os.path.join(web, f)
    im = Image.open(src).convert("RGB")
    for w in (800, 1200):
        if im.width <= w:
            continue
        out = os.path.join(web, f[:-4] + f"-{w}.jpg")
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(out, "JPEG", quality=78, optimize=True, progressive=True)
        print(f"{os.path.basename(out):28} {os.path.getsize(out)//1024}KB")
