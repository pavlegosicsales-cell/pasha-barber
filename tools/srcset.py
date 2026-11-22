"""Add srcset/sizes to <img> tags that point at images/web/*.jpg with 800/1200 variants.
Phone sizes come from measuring each image's rendered cover width at 390x844
(cover crops make some images need more than 100vw). Desktop keeps 100vw, so
large screens still get the 2000px original."""
import os, re

PHONE_SIZES = {  # context class -> phone slot width
    "sw__img": "95vw", "slide__img": "215vw", "acc__media": "120vw",
    "marquee__item": "92vw", "svc__": "136vw", "tick__img": "100vw",
    "cat__media": "100vw", "vipx__media": "100vw", "letter__media": "100vw", "cta-band__bg": "100vw",
}
SKIP = ("about__img", "hero__bg", "page-hero__bg")  # tall cover crops: need the full 2000px anyway

def add_srcset(html, web_dir):
    def repl(m):
        tag, name = m.group(0), m.group(1)
        if "srcset=" in tag:
            return tag
        ctx = html[max(0, m.start() - 240):m.start()] + tag
        last_cls = re.findall(r'class="([^"]+)"', ctx)
        ctx_cls = " ".join(last_cls[-2:])
        if any(k in ctx_cls for k in SKIP):
            return tag
        widths = [w for w in (800, 1200) if os.path.exists(os.path.join(web_dir, f"{name}-{w}.jpg"))]
        if not widths:
            return tag
        phone = next((v for k, v in PHONE_SIZES.items() if k in ctx_cls), "100vw")
        cands = ", ".join(f"images/web/{name}-{w}.jpg {w}w" for w in widths)
        try:
            from PIL import Image
            full_w = Image.open(os.path.join(web_dir, f"{name}.jpg")).width
        except Exception:
            full_w = 2000
        srcset = f'srcset="{cands}, images/web/{name}.jpg {full_w}w" sizes="(max-width: 809px) {phone}, 100vw"'
        return tag.replace("<img ", f"<img {srcset} ", 1)
    html = re.sub(r'<img [^>]*src="images/web/([a-z0-9-]+)\.jpg"[^>]*>', repl, html)
    return add_dims(html, web_dir)


_DIMS = {}
def add_dims(html, web_dir):
    """width/height on every <img> from images/web, so the browser reserves the space (no layout shift)."""
    def repl(m):
        tag, fname = m.group(0), m.group(1)
        if re.search(r'width=', tag):
            return tag
        if fname not in _DIMS:
            try:
                from PIL import Image
                _DIMS[fname] = Image.open(os.path.join(web_dir, fname)).size
            except Exception:
                _DIMS[fname] = None
        if not _DIMS[fname]:
            return tag
        w, h = _DIMS[fname]
        return tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
    return re.sub(r'<img [^>]*src="images/web/([a-z0-9-]+\.(?:jpg|png))"[^>]*>', repl, html)
