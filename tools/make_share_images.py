"""Build the link-preview image (1200x630, logo on black) and the 180px apple-touch-icon."""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, "images", "web")
BG = (10, 10, 10)
logo = Image.open(os.path.join(WEB, "logo.png")).convert("RGBA")

def place(canvas_size, logo_h):
    canvas = Image.new("RGB", canvas_size, BG)
    w = round(logo.width * logo_h / logo.height)
    lg = logo.resize((w, logo_h), Image.LANCZOS)
    canvas.paste(lg, ((canvas_size[0] - w) // 2, (canvas_size[1] - logo_h) // 2), lg)
    return canvas

place((1200, 630), 470).save(os.path.join(WEB, "og-image.jpg"), "JPEG", quality=88, optimize=True, progressive=True)
place((180, 180), 150).save(os.path.join(WEB, "apple-touch-icon.png"), "PNG", optimize=True)
print("ok")
