# Run: python tools/build.py  (regenerates the pages in the repo root)
# Generates index.html, contact.html, privacy.html for Paša Berber (shared nav/footer/sprite/wizard)
import os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srcset import add_srcset

QUOTE_PATH = open(os.path.join(os.path.dirname(__file__), "quote_path.txt"), encoding="utf-8").read().strip()

# ---------- Placeholders (TBC in context.md) ----------
PHONE_TXT = "+381 62 9781 660"
PHONE_TEL = "+381629781660"
EMAIL = "pashaberberin@gmail.com"
EMAIL_HREF = "mailto:pashaberberin@gmail.com"
HOURS = ["Ponedeljak: Ne radimo", "Utorak–Nedelja: 10:00–19:00"]
# Same hours in schema.org form (Google): days open, opens, closes
OPENING = [(["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "10:00", "19:00")]
MAPS = "https://www.google.com/maps/search/?api=1&query=Vojvode+Stepe+232+Beograd"
WA_NUMBER = "381629781660"           # salon WhatsApp (same number as the phone)
WA_DEFAULT = "Zdravo! Želim da zakažem termin u salonu Paša Berber."

def wa(text=WA_DEFAULT):
    """WhatsApp chat link with a prefilled message (main call to action)."""
    from urllib.parse import quote as _q
    return f"https://wa.me/{WA_NUMBER}?text={_q(text)}"

def wa_service(name):
    return wa(f"Zdravo! Želim da zakažem: {name}.")

def wa_btn(href=None, label="Pišite na WhatsApp", cls="btn", extra=""):
    return (f'<a class="{cls} btn--wa" href="{href or wa()}" target="_blank" rel="noopener"{extra}>'
            f'{ic("whatsapp", "icon icon--wa")}<span>{label}</span>{ic("dcaret")}</a>')

IG = "https://www.instagram.com/pashaberberin/"
TT = "https://www.tiktok.com/@the.pasha.barbers"

# ---------- Phosphor icons (exact paths from the inspo) ----------
ICONS = {
 "phone": '<path opacity="0.2" d="M215.94,182.08A48.33,48.33,0,0,1,168,224,136,136,0,0,1,32,88,48.33,48.33,0,0,1,73.92,40.06a8,8,0,0,1,8.3,4.8l21.13,47.2a8,8,0,0,1-.66,7.53L81.32,125a7.93,7.93,0,0,0-.54,7.81c8.27,16.93,25.77,34.22,42.75,42.41a7.92,7.92,0,0,0,7.83-.59l25-21.3a8,8,0,0,1,7.59-.69l47.16,21.13A8,8,0,0,1,215.94,182.08Z"/><path d="M144.27,45.93a8,8,0,0,1,9.8-5.66,86.22,86.22,0,0,1,61.66,61.66,8,8,0,0,1-5.66,9.8A8.23,8.23,0,0,1,208,112a8,8,0,0,1-7.73-5.94,70.35,70.35,0,0,0-50.33-50.33A8,8,0,0,1,144.27,45.93Zm-2.33,41.8c13.79,3.68,22.650,12.54,26.330,26.33A8,8,0,0,0,176,120a8.23,8.23,0,0,0,2.07-.27,8,8,0,0,0,5.66-9.8c-5.12-19.16-18.5-32.54-37.66-37.66a8,8,0,1,0-4.13,15.46Zm81.94,95.35A56.26,56.26,0,0,1,168,232C88.6,232,24,167.4,24,88A56.26,56.26,0,0,1,72.92,32.12a16,16,0,0,1,16.62,9.52l21.12,47.15,0,.12A16,16,0,0,1,109.39,104c-.18.27-.37.52-.57.77L88,129.45c7.49,15.22,23.41,31,38.83,38.51l24.34-20.71a8.12,8.12,0,0,1,.75-.56,16,16,0,0,1,15.17-1.4l.13.06,47.11,21.11A16,16,0,0,1,223.88,183.08Zm-15.88-2s-.07,0-.11,0h0l-47-21.05-24.35,20.71a8.44,8.44,0,0,1-.74.56,16,16,0,0,1-15.75,1.14c-18.73-9.050-37.4-27.58-46.46-46.11a16,16,0,0,1,1-15.7,6.13,6.13,0,0,1,.57-.77L96,95.15l-21-47a.61.61,0,0,1,0-.12A40.2,40.2,0,0,0,40,88,128.14,128.14,0,0,0,168,216,40.21,40.21,0,0,0,208,181.07Z"/>',
 "phone2": '<path opacity="0.2" d="M223.94,174.08A48.33,48.33,0,0,1,176,216,136,136,0,0,1,40,80,48.33,48.33,0,0,1,81.92,32.06a8,8,0,0,1,8.3,4.8l21.13,47.2a8,8,0,0,1-.66,7.53L89.32,117a7.93,7.93,0,0,0-.54,7.81c8.27,16.93,25.77,34.22,42.75,42.41a7.92,7.92,0,0,0,7.83-.59l25-21.3a8,8,0,0,1,7.59-.69l47.16,21.13A8,8,0,0,1,223.94,174.08Z"/><path d="M222.37,158.46l-47.11-21.11-.13-.06a16,16,0,0,0-15.17,1.4,8.12,8.12,0,0,0-.75.56L134.87,160c-15.42-7.49-31.34-23.29-38.83-38.51l20.78-24.71c.2-.25.39-.5.57-.77a16,16,0,0,0,1.32-15.06l0-.12L97.54,33.64a16,16,0,0,0-16.62-9.52A56.26,56.26,0,0,0,32,80c0,79.4,64.6,144,144,144a56.26,56.26,0,0,0,55.88-48.92A16,16,0,0,0,222.37,158.46ZM176,208A128.14,128.14,0,0,1,48,80,40.2,40.2,0,0,1,82.870,40a.61.61,0,0,0,0,.12l21,47L83.2,111.86a6.13,6.13,0,0,0-.57.77,16,16,0,0,0-1,15.7c9.06,18.53,27.73,37.06,46.46,46.11a16,16,0,0,0,15.75-1.14,8.44,8.44,0,0,0,.74-.56L168.89,152l47,21.050h0s.08,0,.11,0A40.21,40.21,0,0,1,176,208Z"/>',
 "dcaret": '<path d="M144.49,136.49l-80,80a12,12,0,0,1-17-17L119,128,47.51,56.49a12,12,0,0,1,17-17l80,80A12,12,0,0,1,144.49,136.49Zm80-17-80-80a12,12,0,1,0-17,17L199,128l-71.52,71.51a12,12,0,0,0,17,17l80-80A12,12,0,0,0,224.49,119.51Z"/>',
 "pin": '<path opacity="0.2" d="M128,24a80,80,0,0,0-80,80c0,72,80,128,80,128s80-56,80-128A80,80,0,0,0,128,24Zm0,112a32,32,0,1,1,32-32A32,32,0,0,1,128,136Z"/><path d="M128,64a40,40,0,1,0,40,40A40,40,0,0,0,128,64Zm0,64a24,24,0,1,1,24-24A24,24,0,0,1,128,128Zm0-112a88.1,88.1,0,0,0-88,88c0,31.4,14.51,64.68,42,96.25a254.19,254.19,0,0,0,41.45,38.3,8,8,0,0,0,9.18,0A254.19,254.19,0,0,0,174,200.25c27.45-31.57,42-64.85,42-96.25A88.1,88.1,0,0,0,128,16Zm0,206c-16.53-13-72-60.75-72-118a72,72,0,0,1,144,0C200,161.23,144.53,209,128,222Z"/>',
 "caret": '<path d="M181.66,133.66l-80,80a8,8,0,0,1-11.32-11.32L164.69,128,90.34,53.66a8,8,0,0,1,11.32-11.32l80,80A8,8,0,0,1,181.66,133.66Z"/>',
 "clock": '<path opacity="0.2" d="M224,128a96,96,0,1,1-96-96A96,96,0,0,1,224,128Z"/><path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm0,192a88,88,0,1,1,88-88A88.1,88.1,0,0,1,128,216Zm64-88a8,8,0,0,1-8,8H128a8,8,0,0,1-8-8V72a8,8,0,0,1,16,0v48h48A8,8,0,0,1,192,128Z"/>',
 "arrow": '<path d="M200,64V168a8,8,0,0,1-16,0V83.31L69.66,197.66a8,8,0,0,1-11.32-11.32L172.69,72H88a8,8,0,0,1,0-16H192A8,8,0,0,1,200,64Z"/>',
 "scissors": '<path d="M236.52,187.09l-143-97.87a36,36,0,1,0-14.38,17.27l21.39,21.69L79.15,149.54l0,0a35.91,35.91,0,1,0,14.38,17.27l26.91-18.41L170,198.64a32.26,32.26,0,0,0,22.7,9.37,31.52,31.52,0,0,0,4.11-.27l.28,0,36.27-6.11a8,8,0,0,0,3.19-14.5Zm-162.38-97A20,20,0,1,1,80,76,20,20,0,0,1,74.14,90.13Zm0,104A20,20,0,1,1,80,180,20,20,0,0,1,74.14,194.15Zm61-101.5L169.94,57.4a32.19,32.19,0,0,1,26.84-9.14l.28,0,36,6.07a8.21,8.21,0,0,1,6.090,4.42,8,8,0,0,1-2.67,10.12l-69.93,47.85a4,4,0,0,1-4.51,0l-26.31-18A4,4,0,0,1,135.18,92.65Z"/>',
 "caretup": '<path d="M216.49,168.49a12,12,0,0,1-17,0L128,97,56.49,168.49a12,12,0,0,1-17-17l80-80a12,12,0,0,1,17,0l80,80A12,12,0,0,1,216.49,168.49Z"/>',
 "couch": '<path d="M16,100V72A16,16,0,0,1,32,56h84a4,4,0,0,1,4,4v76H64a32,32,0,0,0-32-32H20A4,4,0,0,1,16,100Zm208,4h12a4,4,0,0,0,4-4V72a16,16,0,0,0-16-16H140a4,4,0,0,0-4,4v76h56A32,32,0,0,1,224,104Zm8,16h-8a16,16,0,0,0-16,16v8a8,8,0,0,1-8,8H56a8,8,0,0,1-8-8v-8a16,16,0,0,0-16-16H24A16,16,0,0,0,8,136v32a16,16,0,0,0,16,16h8v15.73A8.18,8.18,0,0,0,39.47,208,8,8,0,0,0,48,200V184H208v15.73a8.17,8.17,0,0,0,7.47,8.25,8,8,0,0,0,8.53-8V184h8a16,16,0,0,0,16-16V136A16,16,0,0,0,232,120Z"/>',
 "flask": '<path d="M221.69,199.77,160,96.92V40h8a8,8,0,0,0,0-16H88a8,8,0,0,0,0,16h8V96.92L34.31,199.77A16,16,0,0,0,48,224H208a16,16,0,0,0,13.72-24.23Zm-90.08-42.91c-15.91-8.05-31.05-12.32-45.22-12.81l24.47-40.8A7.93,7.93,0,0,0,112,99.14V40h32V99.14a7.93,7.93,0,0,0,1.14,4.11L183.36,167C171.4,169.34,154.29,168.34,131.61,156.86Z"/>',
 "search": '<path d="M168,112a56,56,0,1,1-56-56A56,56,0,0,1,168,112Zm61.66,117.66a8,8,0,0,1-11.32,0l-50.06-50.07a88,88,0,1,1,11.32-11.31l50.060,50.06A8,8,0,0,1,229.66,229.66ZM112,184a72,72,0,1,0-72-72A72.08,72.08,0,0,0,112,184Z"/>',
 "sparkle": '<path opacity="0.2" d="M194.82,151.43l-55.09,20.3-20.3,55.09a7.92,7.92,0,0,1-14.86,0l-20.3-55.09-55.09-20.3a7.92,7.92,0,0,1,0-14.86l55.09-20.3,20.3-55.09a7.92,7.92,0,0,1,14.86,0l20.3,55.09,55.09,20.3A7.92,7.92,0,0,1,194.82,151.43Z"/><path d="M197.58,129.06,146,110l-19-51.62a15.92,15.92,0,0,0-29.88,0L78,110l-51.62,19a15.92,15.92,0,0,0,0,29.88L78,178l19,51.62a15.92,15.92,0,0,0,29.88,0L146,178l51.62-19a15.92,15.92,0,0,0,0-29.88ZM137,164.22a8,8,0,0,0-4.74,4.74L112,223.85,91.78,169A8,8,0,0,0,87,164.22L32.15,144,87,123.78A8,8,0,0,0,91.78,119L112,64.15,132.22,119a8,8,0,0,0,4.74,4.74L191.85,144ZM144,40a8,8,0,0,1,8-8h16V16a8,8,0,0,1,16,0V32h16a8,8,0,0,1,0,16H184V64a8,8,0,0,1-16,0V48H152A8,8,0,0,1,144,40ZM248,88a8,8,0,0,1-8,8h-8v8a8,8,0,0,1-16,0V96h-8a8,8,0,0,1,0-16h8V72a8,8,0,0,1,16,0v8h8A8,8,0,0,1,248,88Z"/>',
 "mail": '<path opacity="0.2" d="M224,56l-96,88L32,56Z"/><path d="M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48Zm-96,85.15L52.57,64H203.43ZM98.71,128,40,181.81V74.19Zm11.84,10.85,12,11.05a8,8,0,0,0,10.82,0l12-11.05,58,53.15H52.57ZM157.29,128,216,74.18V181.82Z"/>',
 "instagram": '<path d="M176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24ZM128,176a48,48,0,1,1,48-48A48.05,48.05,0,0,1,128,176Zm60-96a12,12,0,1,1,12-12A12,12,0,0,1,188,80Zm-28,48a32,32,0,1,1-32-32A32,32,0,0,1,160,128Z"/>',
 "tiktok": '<path d="M232,80v40a8,8,0,0,1-8,8,103.25,103.25,0,0,1-48-11.71V156a76,76,0,0,1-152,0c0-36.9,26.91-69.52,62.6-75.88A8,8,0,0,1,96,88v42.69a8,8,0,0,1-4.57,7.23A20,20,0,1,0,120,156V24a8,8,0,0,1,8-8h40a8,8,0,0,1,8,8,48.05,48.05,0,0,0,48,48A8,8,0,0,1,232,80Z"/>',
 "money": '<path d="M128,88a40,40,0,1,0,40,40A40,40,0,0,0,128,88Zm0,64a24,24,0,1,1,24-24A24,24,0,0,1,128,152ZM240,56H16a8,8,0,0,0-8,8V192a8,8,0,0,0,8,8H240a8,8,0,0,0,8-8V64A8,8,0,0,0,240,56ZM193.65,184H62.35A56.78,56.78,0,0,0,24,145.65v-35.3A56.78,56.78,0,0,0,62.35,72h131.3A56.78,56.78,0,0,0,232,110.35v35.3A56.78,56.78,0,0,0,193.65,184ZM232,93.37A40.81,40.81,0,0,1,210.63,72H232ZM45.37,72A40.81,40.81,0,0,1,24,93.37V72ZM24,162.63A40.81,40.81,0,0,1,45.37,184H24ZM210.63,184A40.81,40.81,0,0,1,232,162.63V184Z"/>',
 "whatsapp": '<path d="M187.58,144.84l-32-16a8,8,0,0,0-8,.5l-14.69,9.8a40.55,40.55,0,0,1-16-16l9.8-14.69a8,8,0,0,0,.5-8l-16-32A8,8,0,0,0,104,64a40,40,0,0,0-40,40,88.1,88.1,0,0,0,88,88,40,40,0,0,0,40-40A8,8,0,0,0,187.58,144.84ZM152,176a72.08,72.08,0,0,1-72-72A24,24,0,0,1,99.29,80.46l11.48,23L101,118a8,8,0,0,0-.73,7.51,56.47,56.47,0,0,0,30.15,30.15A8,8,0,0,0,138,155l14.61-9.74,23,11.48A24,24,0,0,1,152,176ZM128,24A104,104,0,0,0,36.18,176.88L24.83,210.93a16,16,0,0,0,20.24,20.24l34.05-11.35A104,104,0,1,0,128,24Zm0,192a87.87,87.87,0,0,1-44.06-11.81,8,8,0,0,0-6.54-.67L40,216,52.47,178.6a8,8,0,0,0-.66-6.54A88,88,0,1,1,128,216Z"/>',
 # Phosphor check (bold) for the wizard success state
 "check": '<path d="M232.49,80.49l-128,128a12,12,0,0,1-17,0l-56-56a12,12,0,1,1,17-17L96,183,215.51,63.51a12,12,0,0,1,17,17Z"/>',
 # Phosphor circle-notch (bold) for the loading state
 "spinner": '<path d="M236,128a108,108,0,0,1-216,0c0-42.52,24.73-81.34,63-98.9A12,12,0,1,1,93,50.91C63.24,64.57,44,94.83,44,128a84,84,0,0,0,168,0c0-33.17-19.24-63.43-49-77.09A12,12,0,1,1,173,29.1C211.27,46.66,236,85.48,236,128Z"/>',
}
# Overwrite with the byte-exact paths extracted from the rendered inspo page
import re as _re
_src = open(os.path.join(os.path.dirname(__file__), "inspo", "icons.txt"), encoding="utf-8").read()
_map = {0: "phone", 14: "phone2", 1: "dcaret", 2: "pin", 3: "caret", 4: "clock", 5: "arrow", 6: "scissors", 7: "caretup",
        8: "couch", 9: "flask", 10: "search", 11: "sparkle", 15: "mail", 18: "instagram", 20: "tiktok"}
for _blk in _src.split("### ICON ")[1:]:
    _i = int(_blk.split()[0])
    if _i in _map:
        _body = _blk.split("\n", 1)[1].strip()
        _body = _re.sub(r"<g[^>]*>", "", _body).replace("</g>", "").replace("></path>", "/>")
        ICONS[_map[_i]] = _body

SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 256 256">{v}</symbol>' for k, v in ICONS.items()) + \
    '<symbol id="i-star" viewBox="0 0 90 90"><path d="M 45 0 L 57.154 32.846 L 90 45 L 57.154 57.154 L 45 90 L 32.846 57.154 L 0 45 L 32.846 32.846 Z"/></symbol></svg>'

# Page loader (honeycomb), shown until window load
SPRITE += '\n<div class="loader" role="status" aria-label="Učitavanje"><div class="loader__scale"><div class="honeycomb" aria-hidden="true"><div></div><div></div><div></div><div></div><div></div><div></div><div></div></div></div></div>'

def ic(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

# ---------- Shared head ----------
def head(title, desc, canonical, extra=""):
    return f'''<!DOCTYPE html>
<html lang="sr-Latn" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Paša Berber">
<meta property="og:locale" content="sr_RS">
<meta property="og:image" content="{SITE}images/web/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Paša Berber logo, zlatna kruna i slovo P na crnoj pozadini">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}images/web/og-image.jpg">
<meta name="theme-color" content="#0a0a0a">
<link rel="icon" type="image/png" href="images/web/favicon.png">
<link rel="apple-touch-icon" href="images/web/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inspiration&family=Inter:wght@400;500;600&family=Staatliches&display=swap&subset=latin-ext" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}<script>document.documentElement.classList.remove('no-js');document.documentElement.classList.add('is-loading')</script>
</head>
'''

SITE = "https://www.pashaberber.rs/"   # own domain (www is primary, pashaberber.rs redirects to it)

NAV_ITEMS = [("Početna", "index.html#top", "top"), ("Usluge", "usluge.html", "usluge"), ("Cenovnik", "usluge.html#cenovnik", "cenovnik"),
             ("O nama", "o-nama.html", "o-nama"), ("Blog", "blog.html", "blog"), ("Rezervacije", "rezervacije.html", "rezervacije"), ("Kontakt", "kontakt.html", "kontakt")]

KM_SHAPES = """<div class="kmenu__shapes" aria-hidden="true">
  <svg class="kshape kshape-1" viewBox="0 0 400 400" fill="none"><circle class="kshape__el" cx="80" cy="120" r="40" fill="rgba(255,203,33,0.16)"/><circle class="kshape__el" cx="300" cy="80" r="60" fill="rgba(255,203,33,0.10)"/><circle class="kshape__el" cx="200" cy="300" r="80" fill="rgba(246,242,234,0.06)"/><circle class="kshape__el" cx="350" cy="280" r="30" fill="rgba(255,203,33,0.16)"/></svg>
  <svg class="kshape kshape-2" viewBox="0 0 400 400" fill="none"><path class="kshape__el" d="M0 200 Q100 100, 200 200 T 400 200" stroke="rgba(255,203,33,0.16)" stroke-width="60"/><path class="kshape__el" d="M0 280 Q100 180, 200 280 T 400 280" stroke="rgba(246,242,234,0.06)" stroke-width="40"/></svg>
  <svg class="kshape kshape-3" viewBox="0 0 400 400" fill="none">""" + "".join(f'<circle class="kshape__el" cx="{x}" cy="{y}" r="{r}" fill="rgba(255,203,33,{a})"/>' for x, y, r, a in [(50,50,8,.3),(150,50,8,.22),(250,50,8,.3),(350,50,8,.22),(100,150,12,.25),(200,150,12,.18),(300,150,12,.25),(50,250,10,.3),(150,250,10,.22),(250,250,10,.3),(350,250,10,.22),(100,350,6,.3),(200,350,6,.22),(300,350,6,.3)]) + """</svg>
  <svg class="kshape kshape-4" viewBox="0 0 400 400" fill="none"><path class="kshape__el" d="M100 100 Q150 50, 200 100 Q250 150, 200 200 Q150 250, 100 200 Q50 150, 100 100" fill="rgba(255,203,33,0.12)"/><path class="kshape__el" d="M250 200 Q300 150, 350 200 Q400 250, 350 300 Q300 350, 250 300 Q200 250, 250 200" fill="rgba(246,242,234,0.06)"/></svg>
  <svg class="kshape kshape-5" viewBox="0 0 400 400" fill="none"><line class="kshape__el" x1="0" y1="100" x2="300" y2="400" stroke="rgba(255,203,33,0.14)" stroke-width="30"/><line class="kshape__el" x1="100" y1="0" x2="400" y2="300" stroke="rgba(246,242,234,0.06)" stroke-width="25"/><line class="kshape__el" x1="200" y1="0" x2="400" y2="200" stroke="rgba(255,203,33,0.10)" stroke-width="20"/></svg>
</div>"""

MENU_ICON = '<svg class="menu-btn__icon" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M7.33333 16L7.33333 -3.2055e-07L8.66667 -3.78832e-07L8.66667 16L7.33333 16Z" fill="currentColor"/><path d="M16 8.66667L-2.62269e-07 8.66667L-3.78832e-07 7.33333L16 7.33333L16 8.66667Z" fill="currentColor"/><path d="M6 7.33333L7.33333 7.33333L7.33333 6C7.33333 6.73637 6.73638 7.33333 6 7.33333Z" fill="currentColor"/><path d="M10 7.33333L8.66667 7.33333L8.66667 6C8.66667 6.73638 9.26362 7.33333 10 7.33333Z" fill="currentColor"/><path d="M6 8.66667L7.33333 8.66667L7.33333 10C7.33333 9.26362 6.73638 8.66667 6 8.66667Z" fill="currentColor"/><path d="M10 8.66667L8.66667 8.66667L8.66667 10C8.66667 9.26362 9.26362 8.66667 10 8.66667Z" fill="currentColor"/></svg>'

def nav(active):
    links = "".join(f'<a class="nav__link{" is-active" if key == active else ""}" href="{href}" data-spy="{key}">{label}</a>' for label, href, key in NAV_ITEMS)
    mlinks = "".join(f'<li class="kmenu__item" data-shape="{(i % 5) + 1}" style="--i:{i}"><a class="kmenu__link{" is-active" if key == active else ""}" href="{href}"><span class="kmenu__num">{i+1:02d}</span><span class="kmenu__text">{label}</span></a></li>' for i, (label, href, key) in enumerate(NAV_ITEMS))
    phone = f'<a class="nav__phone nav__wa" href="{wa()}" target="_blank" rel="noopener">{ic("whatsapp")}<span>WhatsApp</span></a>'
    return f'''<header class="nav" id="nav">
  <div class="nav__inner">
    <a class="nav__logo" href="index.html#top" aria-label="Paša Berber, početna">
      <img src="images/web/logo-200.png" alt="Paša Berber logo" width="46" height="46">
    </a>
    <nav class="nav__links" aria-label="Glavna navigacija">{links}</nav>
    {phone}
    <button class="menu-btn" type="button" aria-label="Otvori meni" aria-expanded="false" aria-controls="mobile-menu">
      <span class="menu-btn__text" aria-hidden="true"><span>Meni</span><span>Zatvori</span></span>
      <span class="menu-btn__icon-wrap">{MENU_ICON}</span>
    </button>
  </div>
  <div class="kmenu" id="mobile-menu">
    <div class="kmenu__overlay" data-menu-close></div>
    <nav class="kmenu__panel" aria-label="Mobilna navigacija">
      <div class="kmenu__bg" aria-hidden="true"><span class="kmenu__layer"></span><span class="kmenu__layer"></span><span class="kmenu__layer"></span></div>
      {KM_SHAPES}
      <div class="kmenu__content">
        <ul class="kmenu__list">{mlinks}</ul>
        <div class="kmenu__foot">
          {wa_btn(cls="btn btn--solid kmenu__fade", extra=' style="--f:0"')}
          <a class="kmenu__meta kmenu__fade" style="--f:1" href="tel:{PHONE_TEL}">{PHONE_TXT}</a>
          <p class="kmenu__meta kmenu__fade" style="--f:2">Vojvode Stepe 232, Voždovac</p>
          <p class="kmenu__social kmenu__fade" style="--f:3"><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{TT}" target="_blank" rel="noopener">TikTok</a></p>
        </div>
      </div>
    </nav>
  </div>
</header>
'''

def footer():
    hours = "".join(f"<span>{h}</span>" for h in HOURS)
    return f'''<footer class="footer">
  <div class="footer__top">
    <div class="footer__about">
      <a class="footer__logo" href="index.html#top"><img src="images/web/logo-200.png" alt="Paša Berber logo" width="64" height="64" loading="lazy"><span>Paša Berber</span></a>
      <p>Stil, nega i trenutak samo za vas. Berber salon za muškarce koji cene kvalitet i vole da odvoje vreme za sebe, u Vojvode Stepe 232 na Voždovcu.</p>
    </div>
    <div class="footer__cols">
      <div class="fcol">
        <h3 class="h4">Brzi linkovi</h3>
        <a href="index.html#top">Početna</a><a href="usluge.html">Usluge i cene</a><a href="o-nama.html">O nama</a><a href="blog.html">Blog</a><a href="rezervacije.html">Rezervacije</a><a href="kontakt.html">Kontakt</a>
      </div>
      <div class="fcol">
        <h3 class="h4">Usluge</h3>
        <a href="usluge.html#kosa">Šišanje i stilizovanje</a><a href="usluge.html#brada">Brada i brijanje</a><a href="usluge.html#lice">Dodatne usluge</a><a href="usluge.html#vip-ritual">Pasha VIP Facial Grooming</a><a href="cenovnik.html">Cenovnik za TV</a>
      </div>
      <div class="fcol">
        <h3 class="h4">Pravno</h3>
        <a href="privacy.html">Politika privatnosti</a>
      </div>
    </div>
  </div>
  <div class="footer__social">
    <p class="h4">Pratite nas</p>
    <div class="socials">
      <a class="social" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{ic("instagram")}</a>
      <a class="social" href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{ic("tiktok")}</a>
    </div>
  </div>
  <div class="footer__word" aria-hidden="true"><span data-fit>Paša Berber</span></div>
  <div class="footer__credits">
    <p>© <span data-year>2026</span> Paša Berber</p>
    <a href="{MAPS}" target="_blank" rel="noopener">Vojvode Stepe 232, Beograd</a>
  </div>
</footer>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Pišite nam na WhatsApp">{ic("whatsapp")}<span class="wa-float__label">Pišite na WhatsApp</span></a>
'''

SCRIPTS = '''<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="main.js"></script>
</body>
</html>
'''

# ---------- Wizard ----------
# Every service from the client's price list (PDF), grouped by category.
# Step 1 picks categories (multi, VIP is exclusive), step 2 picks the services
# from those categories (multi), then day, time of day and contact details.
WIZ_CATS = [
    ("kosa", "Šišanje", "Klasično i fade, kraljevsko šišanje"),
    ("brada", "Brijanje", "Klasično i Royal Pasha brijanje"),
    ("lice", "Dodatne usluge", "Vosak, maske, topli i hladni peškir"),
    ("vip", "Pasha VIP Facial Grooming Treatment", "Sve u jednom: kosa, brada i nega lica"),
]
WIZ_SERVICES = {
    "kosa": [("Klasično šišanje i fade", "30–45 min", "1.900 RSD"), ("Kraljevsko šišanje", "60–75 min", "3.600 RSD")],
    "brada": [("Klasično brijanje", "30 min", "1.800 RSD"), ("Royal Pasha brijanje", "45–60 min", "2.800 RSD")],
    "lice": [("Vosak za uši", "5–10 min", "400 RSD"), ("Vosak za nos", "5–10 min", "350 RSD"),
             ("Maska za lice", "15–20 min", "500 RSD"), ("Topli peškir", "5 min", "400 RSD"),
             ("Hladni peškir", "5 min", "400 RSD"), ("Maska za nos", "10–15 min", "300 RSD")],
    "vip": [("Pasha VIP Facial Grooming Treatment", "90–120 min", "8.800 RSD")],
}
# Promo prices (client: valid for the first 100 customers). Regular price stays in WIZ_SERVICES.
PROMO = {"Klasično brijanje": "1.700 RSD", "Pasha VIP Facial Grooming Treatment": "6.000 RSD"}
PROMO_NOTE = "Akcijska cena za prvih 100 mušterija."
PROMO_BADGE = '<span class="promo-badge">Akcija</span>'
def promo_note(cls):
    return f'<span class="promo-note {cls}"><svg class="icon" aria-hidden="true"><use href="#i-star"/></svg>{PROMO_NOTE}</span>'
VIP_INCLUDES = "15 koraka: šišanje i brada, čišćenje i piling lica, ultrazvučni vakuum, para, maska za lice i nos, topli i hladni peškir, vosak za uši i nos, masaža lica i ramena, ulja i serumi, krema, aftershave, parfem i styling."

def promo_price(name, price, old_cls):
    """'8.800 RSD' -> '<s>8.800</s> 6.000 RSD' when the service has a promo price."""
    p = PROMO.get(name)
    return f'<s class="{old_cls}">{price.replace(" RSD", "")}</s> {p}' if p else price

def choice(name, value, sub="", extra=""):
    s = f'<span class="choice__sub">{sub}</span>' if sub else ""
    return (f'<button type="button" class="choice" data-name="{name}" data-value="{value}" aria-pressed="false"{extra}>'
            f'<span class="choice__check"></span><span class="choice__label">{value}</span>{s}</button>')

def wizard():
    cats = "".join(choice("kategorija", label, sub, f' data-cat="{cid}"' + (' data-exclusive' if cid == "vip" else ""))
                   for cid, label, sub in WIZ_CATS)
    groups = ""
    for cid, label, _sub in WIZ_CATS:
        opts = ""
        for name, dur, price in WIZ_SERVICES[cid]:
            pr = f'AKCIJA {PROMO[name]} (redovno {price})' if name in PROMO else price
            sub = f'{dur} · {pr}' + (f'<span class="choice__incl">{VIP_INCLUDES}</span>' if cid == "vip" else "")
            opts += choice("usluge", name, sub, f' data-price="{price}" data-dur="{dur}" data-cat="{cid}"')
        groups += f'<div class="svc-group" data-cat="{cid}" hidden><p class="svc-group__title">{label}</p><div class="choices choices--svc">{opts}</div></div>'
    return f'''<form class="wizard" data-wizard data-wa="{WA_NUMBER}" novalidate>
  <div class="wizard__progress" aria-hidden="true"><span class="wizard__count">Korak <span data-step-num>1</span> / 5</span><div class="wizard__bar"><i></i></div></div>
  <input type="hidden" name="kategorija"><input type="hidden" name="usluge"><input type="hidden" name="dan"><input type="hidden" name="vreme">
  <input type="hidden" name="okvirna_cena"><input type="hidden" name="okvirno_trajanje">
  <div class="wsum" data-wsum hidden aria-live="polite"></div>
  <div class="wizard__viewport">
    <fieldset class="wizard__step is-active" data-step="1" data-field="kategorija" data-multi>
      <legend class="h3 wizard__q">Šta vam je potrebno?</legend>
      <p class="small wizard__hint">Možete izabrati više kategorija.</p>
      <div class="choices">{cats}</div>
    </fieldset>
    <fieldset class="wizard__step" data-step="2" data-field="usluge" data-multi>
      <legend class="h3 wizard__q">Izaberite usluge</legend>
      <p class="small wizard__hint">Označite sve što želite da uradite u istom terminu.</p>
      <div class="svc-groups">{groups}</div>
      <p class="wtotal" data-wtotal hidden></p>
    </fieldset>
    <fieldset class="wizard__step" data-step="3" data-field="dan">
      <legend class="h3 wizard__q">Kada želite da dođete?</legend>
      <div class="choices">
        {choice("dan", "Danas ili sutra")}
        {choice("dan", "Ove nedelje")}
        {choice("dan", "Sledeće nedelje")}
        {choice("dan", "Svejedno mi je")}
      </div>
    </fieldset>
    <fieldset class="wizard__step" data-step="4" data-field="vreme">
      <legend class="h3 wizard__q">Koje doba dana vam odgovara?</legend>
      <div class="choices">
        {choice("vreme", "Pre podne")}
        {choice("vreme", "Popodne")}
        {choice("vreme", "Uveče")}
        {choice("vreme", "Svejedno mi je")}
      </div>
    </fieldset>
    <fieldset class="wizard__step" data-step="5">
      <legend class="h3 wizard__q">Vaši podaci</legend>
      <p class="small wizard__hint">Sastavićemo poruku za WhatsApp. Pošaljite je, a mi odgovaramo i potvrđujemo tačan termin.</p>
      <div class="fields">
        <label class="field" data-required>
          <span class="field__label">Ime i prezime</span>
          <input type="text" name="ime" autocomplete="name" placeholder="Marko Marković">
          <span class="field__err">Upišite vaše ime.</span>
        </label>
        <label class="field" data-required data-type="tel">
          <span class="field__label">Telefon</span>
          <input type="tel" name="telefon" autocomplete="tel" inputmode="tel" placeholder="06x xxx xxxx">
          <span class="field__err">Upišite ispravan broj telefona.</span>
        </label>
        <label class="field">
          <span class="field__label">Poruka <small>opciono</small></span>
          <textarea name="poruka" rows="3" placeholder="Npr. želim fade sa makazama gore"></textarea>
        </label>
      </div>
      <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    </fieldset>
  </div>
  <div class="wizard__nav">
    <button type="button" class="wizard__back" hidden>{ic("caret")}<span>Nazad</span></button>
    <button type="button" class="wizard__next" disabled><span data-next-label>Dalje</span>{ic("caret")}</button>
  </div>
  <p class="wizard__error" role="alert"></p>
  <div class="wizard__done" role="status" aria-live="polite">
    <div class="wizard__done-ico">{ic("check")}</div>
    <p class="h3">Poruka je spremna u WhatsApp-u</p>
    <p>Pošaljite je, a mi vam odgovaramo da potvrdimo dan i vreme. <a href="#" data-wa-again>Otvori WhatsApp ponovo</a></p>
    <div class="wsum wsum--done" data-wsum-done></div>
  </div>
</form>'''

def contact_section(heading_level="h2", head_title="Zakažite termin", sec_id="kontakt", tag="Kontakt"):
    hours = "".join(f"<span>{h}</span>" for h in HOURS)
    return f'''<section class="contact" id="{sec_id}">
  <div class="sec-head" data-reveal>
    <div class="sec-head__title"><p class="tag">{tag}</p><{heading_level} class="h2">{head_title}</{heading_level}></div>
    <p class="sec-head__text">Izaberite uslugu i vreme koje vam odgovara i pošaljite nam poruku na WhatsApp. Odgovaramo i potvrđujemo termin.</p>
  </div>
  <div class="contact__box">
    <div class="contact__form-card" data-reveal>
      {wizard()}
    </div>
    <div class="contact__info" data-reveal>
      <h3 class="h3">Kontakt informacije</h3>
      <div class="contact__info-list">
        <div class="cinfo"><span class="cinfo__ico">{ic("pin")}</span><div class="cinfo__text"><a href="{MAPS}" target="_blank" rel="noopener">Vojvode Stepe 232, Voždovac, Beograd</a></div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("whatsapp")}</span><div class="cinfo__text"><a href="{wa()}" target="_blank" rel="noopener">Pišite na WhatsApp</a></div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("phone2")}</span><div class="cinfo__text"><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("mail")}</span><div class="cinfo__text"><a href="{EMAIL_HREF}">{EMAIL}</a></div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("instagram")}</span><div class="cinfo__text"><a href="{IG}" target="_blank" rel="noopener">@pashaberberin</a></div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("clock")}</span><div class="cinfo__text"><span>Radno vreme:</span>{hours}</div></div>
        <div class="cinfo"><span class="cinfo__ico">{ic("money")}</span><div class="cinfo__text"><span>Plaćanje: za sada samo gotovina</span></div></div>
      </div>
    </div>
  </div>
</section>
'''

# ==========================================================================
# INDEX
# ==========================================================================
PRICES_1 = [("Klasično šišanje i fade", "1.900 RSD", "Sa aftershave-om i kolonjskom vodom."), ("Kraljevsko šišanje", "3.600 RSD", "Šišanje, para, maska za lice i nos, peškiri, masaža lica i ramena, krema, aftershave, styling i parfem."),
            ("Klasično brijanje", "1.800 RSD", "Topli i hladni peškir, aftershave, kolonjska voda, parfem i krema za lice."), ("Royal Pasha brijanje", "2.800 RSD", "Pranje brade lux šamponom, brijanje, para, maska za lice i nos, peškiri, ulja i serum, masaža lica i ramena, parfem."),
            ("Pasha VIP Facial Grooming Treatment", "8.800 RSD", "15 koraka: šišanje i brada, čišćenje i piling lica, ultrazvučni vakuum, para, maska za lice i nos, topli i hladni peškir, vosak za uši i nos, masaža lica i ramena, ulja i serumi, krema, aftershave, parfem i styling.")]
PRICES_2 = [("Vosak za uši", "400 RSD", ""), ("Vosak za nos", "350 RSD", ""), ("Maska za lice", "500 RSD", ""),
            ("Topli peškir", "400 RSD", ""), ("Hladni peškir", "400 RSD", ""), ("Maska za nos", "300 RSD", "")]

def price(name, val, desc="", i=0):
    badge = note = ""
    if name in PROMO:
        val = promo_price(name, val, "price__old")
        badge, note = PROMO_BADGE, promo_note("price__promo")
    d = f'<p class="small price__desc">{desc}</p>' if desc else ""
    return f'<div class="price" data-reveal style="--d:{i*0.05:.2f}s"><div class="price__row"><h3 class="h4 price__name">{name}{badge}</h3><span class="price__rule"></span><span class="h4 price__val">{val}</span></div>{d}{note}</div>'

GALLERY = [("interior-1", "Crno-zlatne berberske stolice u salonu Paša Berber"), ("chair-closeup", "Berberska stolica sa zlatnim logom na naslonu"),
           ("interior-2", "Radna mesta sa lavaboima i ogledalima"), ("towel-2", "Crni peškir sa zlatnim vezenim logom Pasha"),
           ("interior-3", "Stolica i radno mesto u crno-zlatnom enterijeru"), ("stairway", "Stepenište sa svetlećim logom i Chesterfield sofom"),
           ("interior-4", "Pogled na salon sa zlatnim detaljima"), ("towel-footrest", "Peškir sa logom na stolici i zlatni oslonac za noge"),
           ("entrance-sign", "Svetleći logo Paša Berber na prugastom zidu")]

def gallery_items():
    one = "".join(f'<div class="marquee__item"><img src="images/web/{f}.jpg" alt="{a}" loading="lazy" width="443" height="300"></div>' for f, a in GALLERY)
    dup = "".join(f'<div class="marquee__item" aria-hidden="true"><img src="images/web/{f}.jpg" alt="" loading="lazy" width="443" height="300"></div>' for f, a in GALLERY)
    return one + dup

ACC = [
 ("scissors", "Kosa i brada u sigurnim rukama", "Od fade i klasičnog šišanja do kraljevskog šišanja i brijanja britvom. Svaki rez radimo pažljivo i bez žurbe, dok ne bude tačno kako treba.",
  f'<video src="images/web/fade-video-1.mp4" poster="images/web/fade-video-1-poster.jpg" muted loop playsinline preload="none" aria-label="Fade šišanje iz salona Paša Berber"></video>'),
 ("couch", "Prostor za predah", "Crno-zlatni salon, udobne berberske stolice i mirna atmosfera. Kod nas je vreme samo za vas, bez gužve i bez žurbe.",
  '<img src="images/web/interior-1.jpg" alt="Enterijer salona sa crno-zlatnim stolicama" loading="lazy">'),
 ("flask", "Savremeni aparati i odabrani tretmani", "Para za lice, maske, topli i hladni peškiri i masaža. Radimo sa savremenim aparatima i pažljivo odabranim tretmanima za kožu i bradu.",
  '<img src="images/web/towel-1.jpg" alt="Crni peškir sa zlatnim logom pored lavaboa" loading="lazy">'),
 ("search", "Pažnja prema detaljima", "Od prvog pranja do završnog stylinga i mirisa, svaki korak ima svoje mesto. Izlazite sređeni, odmorni i spremni.",
  '<img src="images/web/towel-footrest.jpg" alt="Detalj stolice sa peškirom i zlatnim osloncem" loading="lazy">'),
]

def acc():
    out = []
    for i, (icon, title, text, media) in enumerate(ACC):
        out.append(f'''<div class="acc__item" data-reveal style="--d:{i*0.06:.2f}s">
        <button class="acc__btn" type="button" aria-expanded="false" aria-controls="acc-{i}">
          <span class="acc__ico">{ic(icon)}</span><h3 class="h3">{title}</h3>{ic("caretup", "icon acc__chev")}
        </button>
        <div class="acc__panel" id="acc-{i}"><div class="acc__panel-inner"><div class="acc__content"><p>{text}</p><div class="acc__media">{media}</div></div></div></div>
      </div>''')
    return "\n      ".join(out)

TICK_WORDS = ["Šišanje", "Fade", "Kraljevsko šišanje", "Royal Pasha brijanje", "Nega lica", "VIP tretman"]
def tick_words():
    w = "".join(f'<span class="tick__word">{t}<svg aria-hidden="true"><use href="#i-star"/></svg></span>' for t in TICK_WORDS)
    return w + w

SLIDES = [
 ("towel-1", "Crni peškir sa zlatnim logom Pasha", "Pasha VIP Facial Grooming Treatment (akcija 6.000 RSD)", "Petnaest koraka nege, od šišanja i brade do čišćenja lica, maski, masaže i parfema. Redovna cena 8.800 RSD, akcija za prvih 100 mušterija.", "Zakaži VIP tretman"),
 ("towel-2", "Peškir sa vezenim zlatnim logom", "Royal Pasha brijanje (2.800 RSD)", "Pranje brade lux šamponom, brijanje, para i maska za lice i nos, topli i hladni peškir, ulja, masaža i parfem.", "Zakaži brijanje"),
 ("interior-2", "Lavaboi i ogledala u salonu", "Kraljevsko šišanje (3.600 RSD)", "Šišanje uz paru i lux masku za lice i nos, tople i hladne peškire, masažu lica i ramena, kremu, styling i parfem.", "Zakaži šišanje"),
]
def slides():
    s = "".join(f'''<article class="slide" aria-roledescription="slajd" aria-label="{i+1} od {len(SLIDES)}">
          <img class="slide__img" src="images/web/{img}.jpg" alt="{alt}" loading="lazy">
          <div class="slide__overlay"></div>
          <div class="slide__text"><h3 class="slide__title">{t}</h3><p class="slide__desc">{d}</p></div>
          {wa_btn(wa_service(t.split(" (")[0]), "Pišite na WhatsApp")}
        </article>''' for i, (img, alt, t, d, btn) in enumerate(SLIDES))
    dots = "".join(f'<button class="slides__dot{" is-active" if i == 0 else ""}" type="button" aria-label="Slajd {i+1}"><span></span></button>' for i in range(len(SLIDES)))
    return s, dots

# ---------- Stopwatch ritual section (Taper "K Cut" inspo) ----------
import math as _m
# Which of the 15 VIP steps (client's list) each of the 5 phases covers
RITUAL_STEPS = ["korak 1 od 15", "koraci 2–4 od 15", "koraci 5–7 od 15", "koraci 8–11 od 15", "koraci 12–15 od 15"]
RITUAL = [
 ("fade-cut", "Fade šišanje iz salona Paša Berber", "Šišanje i brada", "Šišanje i sređivanje brade po vašoj meri. Prvo razgovor, onda makaze."),
 ("chair-closeup", "Berberska stolica sa zlatnim logom", "Čišćenje lica", "Profesionalno čišćenje, električna četka i piling, pa ultrazvučni vakuum za kožu."),
 ("towel-1", "Crni peškir sa zlatnim logom", "Para i maske", "Topla para na lice, piling tretman, zatim profesionalna maska za lice i nos."),
 ("towel-chair", "Peškir sa logom na berberskoj stolici", "Peškiri, vosak i masaža", "Topli pa hladni peškir, vosak za uši i nos, masaža lica i masaža ramena pištoljem."),
 ("interior-1", "Crno-zlatni enterijer salona", "Ulja, krema i parfem", "Ulje i serum za bradu i kosu, hidratantna krema, aftershave, parfem i styling."),
]

def stopwatch_svg():
    cx = cy = 220
    parts = [f'<circle cx="220" cy="220" r="216" class="sw__face"/>']
    ticks = 40
    for i in range(ticks):
        a = _m.radians(i * 360 / ticks)
        major = i % (ticks // len(RITUAL)) == 0
        r1 = 178 if major else 186
        x1, y1 = cx + r1 * _m.sin(a), cy - r1 * _m.cos(a)
        x2, y2 = cx + 200 * _m.sin(a), cy - 200 * _m.cos(a)
        cls = "sw__tick sw__tick--major" if major else "sw__tick"
        if i == 0: cls += " sw__tick--zero"
        parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" class="{cls}"/>')
    parts.append('<circle cx="220" cy="220" r="164" class="sw__track"/>')
    parts.append('<circle cx="220" cy="220" r="164" class="sw__arc" transform="rotate(-90 220 220)"/>')
    for k in range(len(RITUAL)):
        a = _m.radians(k * 360 / len(RITUAL))
        x, y = cx + 164 * _m.sin(a), cy - 164 * _m.cos(a)
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7" class="sw__dot" data-dot="{k}"/>')
    parts.append('<g class="sw__hand"><line x1="220" y1="242" x2="220" y2="36"/></g>')
    parts.append('<circle cx="220" cy="220" r="9" class="sw__hub"/>')
    return '<svg class="sw__svg" viewBox="0 0 440 440" aria-hidden="true">' + "".join(parts) + '</svg>'

def stopwatch_section():
    imgs = "".join(f'<img class="sw__img{" is-active" if k == 0 else ""}" src="images/web/{f}.jpg" alt="{alt}" loading="lazy" data-img="{k}">' for k, (f, alt, t, d) in enumerate(RITUAL))
    steps = "".join(f'''<div class="sw__step{" is-active" if k == 0 else ""}" data-step="{k}">
              <span class="sw__step-num">Faza {k+1:02d} / {len(RITUAL):02d} · {RITUAL_STEPS[k]}</span>
              <h3 class="sw__step-title">{t}</h3>
              <p class="sw__step-desc">{d}</p>
            </div>''' for k, (f, alt, t, d) in enumerate(RITUAL))
    return f'''<section class="sw" data-sw aria-label="Pasha VIP tretman, korak po korak">
    <div class="sw__sticky">
      <div class="sw__head">
        <p class="tag">Pasha VIP Facial Grooming</p>
        <h2 class="sw__title">VIP tretman, <span class="gold">bez žurbe.</span></h2>
      </div>
      <div class="sw__row">
        <div class="sw__watch">
          <span class="sw__crown"></span><span class="sw__stem"></span>
          {stopwatch_svg()}
          <div class="sw__readout" aria-hidden="true"><span data-sw-count>01</span> / {len(RITUAL):02d}</div>
        </div>
        <div class="sw__info">
          <div class="sw__media">{imgs}</div>
          <div class="sw__steps" aria-live="polite">{steps}</div>
        </div>
      </div>
    </div>
  </section>'''

def build_index():
    hours = "".join(f"<span>{h}</span>" for h in HOURS)
    sl, dots = slides()
    html = head("Berber salon Voždovac | Paša Berber",
                "Paša Berber, berber salon u Vojvode Stepe 232 na Voždovcu. Šišanje i fade, kraljevsko šišanje, klasično i Royal Pasha brijanje i Pasha VIP Facial Grooming tretman. Zakažite termin.",
                SITE)
    html += f'''<body id="top">
{SPRITE}
{nav("top")}
<main>
  <!-- HERO -->
  <section class="hero">
    <div class="hero__bg" data-parallax="0.35"><img src="images/web/hero.jpg" alt="Crno-zlatna berberska stolica sa logom Paša Berber ispred ogledala" fetchpriority="high"></div>
    <div class="hero__grad"></div>
    <div class="hero__content">
      <div class="hero__inner">
        <div class="hero__text">
          <p class="tag hero__in" style="--i:0">Berber salon · Vojvode Stepe 232, Voždovac</p>
          <h1 class="h1 hero__title"><span class="hero__w hero__w--inv" style="--i:1">Stil,</span> <span class="hero__w hero__w--inv" style="--i:2">nega</span> <span class="hero__w hero__w--inv" style="--i:3">i</span> <span class="hero__w hero__w--inv" style="--i:4">trenutak</span> <span class="hero__w gold" style="--i:5">samo</span> <span class="hero__w gold" style="--i:6">za</span> <span class="hero__w gold" style="--i:7">vas</span></h1>
        </div>
        {wa_btn(cls="btn btn--solid hero__in", extra=' style="--i:8"', label="Pišite nam na WhatsApp")}
      </div>
    </div>
    <div class="scroll-ind" aria-hidden="true"><span class="scroll-ind__label">Skroluj</span><span class="scroll-ind__line"></span></div>
  </section>

  <!-- WALKING TEXT (scroll reveal, from the Forma inspo) -->
  <div class="walk" data-walk>
    <section class="walk__section" aria-label="O salonu Paša Berber">
      <div class="walk__container">
        <div class="walk__block">
          <div class="walk__text"><p class="walk__lead">Smešten u srcu Voždovca, Paša Berber spaja berberski zanat i negu za muškarce koji cene kvalitet. Kod nas nije reč samo o šišanju, već o stilu, nezi i trenutku samo za vas.</p></div>
          <div class="walk__inner">
            <p class="walk__sub">Za one koji žele potpuni predah, tu je naš Pasha VIP Facial Grooming tretman: čišćenje lica, para, maske, topli i hladni peškiri i opuštajuća masaža lica i ramena.</p>
            <a class="walk__btn" href="#vip"><span>Pogledaj VIP tretman</span><svg class="walk__btn-ico" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M1 18.5L18.5 1" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M1 1L18.5 1L18.5 18.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
          </div>
        </div>
      </div>
    </section>
  </div>

  <!-- CONTACT STRIP -->
  <section class="strip" aria-label="Lokacija, kontakt i radno vreme">
    <div class="strip__grid">
      <div class="strip__col" data-reveal>
        {ic("pin")}
        <div class="strip__body">
          <h2 class="h3">Lokacija</h2>
          <div class="strip__lines"><p>Vojvode Stepe 232, Voždovac, Beograd</p></div>
          <a class="link-arrow" href="{MAPS}" target="_blank" rel="noopener">Pogledaj na mapi{ic("caret")}</a>
        </div>
      </div>
      <div class="strip__divider"></div>
      <div class="strip__col" data-reveal style="--d:.08s">
        {ic("phone")}
        <div class="strip__body">
          <h2 class="h3">Kontakt</h2>
          <div class="strip__lines"><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a><a href="{EMAIL_HREF}">{EMAIL}</a></div>
        </div>
      </div>
      <div class="strip__divider"></div>
      <div class="strip__col" data-reveal style="--d:.16s">
        {ic("clock")}
        <div class="strip__body">
          <h2 class="h3">Radno vreme</h2>
          <div class="strip__lines">{hours}</div>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICES -->
  <section class="section bg-dark-2 services" id="usluge">
    <div class="sec-head" data-reveal>
      <div class="sec-head__title"><p class="tag">Naše usluge</p><h2 class="h2">Kosa, brada i nega lica</h2></div>
      <p class="sec-head__text">Dobar izgled počinje šišanjem, ali se ne završava tu. Posvećujemo pažnju kosi, bradi i nezi lica, uz usluge osmišljene za muškarce koji cene kvalitet.</p>
    </div>
    <div class="services__grid">
      <a class="svc" href="usluge.html#kosa" data-reveal>
        <div class="svc__img"><img src="images/web/fade-cut.jpg" alt="Fade šišanje, pogled sa strane" loading="lazy"></div>
        <div class="svc__title"><h3 class="h4">Šišanje i stilizovanje</h3>{ic("arrow", "icon svc__arrow")}</div>
      </a>
      <a class="svc" href="usluge.html#brada" data-reveal style="--d:.08s">
        <div class="svc__img"><img src="images/web/chair-closeup.jpg" alt="Berberska stolica sa zlatnim logom" loading="lazy"></div>
        <div class="svc__title"><h3 class="h4">Brada i brijanje</h3>{ic("arrow", "icon svc__arrow")}</div>
      </a>
      <a class="svc" href="usluge.html#lice" data-reveal>
        <div class="svc__img"><img src="images/web/towel-chair.jpg" alt="Peškir sa logom na berberskoj stolici" loading="lazy"></div>
        <div class="svc__title"><h3 class="h4">Tretmani lica</h3>{ic("arrow", "icon svc__arrow")}</div>
      </a>
      <a class="svc" href="usluge.html#vip-ritual" data-reveal style="--d:.08s">
        <div class="svc__img"><img src="images/web/entrance-sign.jpg" alt="Svetleći logo Paša Berber na zidu" loading="lazy"></div>
        <div class="svc__title"><h3 class="h4">VIP Pasha ritual</h3>{ic("arrow", "icon svc__arrow")}</div>
      </a>
    </div>
    <a class="btn" href="usluge.html" data-reveal>Sve usluge i trajanje{ic("dcaret")}</a>
  </section>

  <!-- PRICING -->
  <section class="section bg-dark pricing" id="cenovnik">
    <div class="sec-head" data-reveal>
      <div class="sec-head__title"><p class="tag">Cenovnik</p><h2 class="h2">Naše cene</h2></div>
      <p class="sec-head__text">Sve usluge i cene na jednom mestu, izražene u dinarima. Za VIP tretman izdvojite od 90 do 120 minuta.</p>
    </div>
    <div class="pricing__cols">
      <div class="pricing__list">
        {"".join(price(n, v, d, i=i) for i, (n, v, d) in enumerate(PRICES_1))}
      </div>
      <div class="pricing__list">
        {"".join(price(n, v, d, i=i) for i, (n, v, d) in enumerate(PRICES_2))}
      </div>
    </div>
    {wa_btn(extra=" data-reveal")}
  </section>

  <!-- GALLERY -->
  <section class="gallery" id="galerija">
    <div class="gallery__head" data-reveal>
      <div class="gallery__head-inner">
        <div class="sec-head"><div class="sec-head__title"><p class="tag">Galerija</p><h2 class="h2">Naš salon</h2></div></div>
        <a class="btn gallery__btn-desktop" href="{IG}" target="_blank" rel="noopener">Instagram{ic("dcaret")}</a>
      </div>
    </div>
    <div class="marquee" data-reveal><div class="marquee__track">{gallery_items()}</div></div>
    <div class="gallery__btn-mobile"><a class="btn" href="{IG}" target="_blank" rel="noopener">Instagram{ic("dcaret")}</a></div>
  </section>

  <!-- WHY -->
  <section class="section bg-dark why">
    <div class="sec-head sec-head--center" data-reveal>
      <div class="sec-head__title"><p class="tag">Zašto Paša Berber</p><h2 class="h2">Više od šišanja</h2></div>
      <p class="sec-head__text">Precizan berberski zanat i pravi predah na jednom mestu. Svaka poseta postaje mali ritual uživanja.</p>
    </div>
    <div class="acc" data-acc>
      {acc()}
    </div>
    <div class="benefits" data-reveal>
      <div class="benefit"><span class="benefit__ico">{ic("sparkle")}</span><span>Topli i hladni peškiri</span></div>
      <div class="benefit"><span class="benefit__ico">{ic("sparkle")}</span><span>Para za lice</span></div>
      <div class="benefit"><span class="benefit__ico">{ic("sparkle")}</span><span>Masaža lica i ramena</span></div>
    </div>
  </section>

  <!-- STOPWATCH RITUAL (scroll scene, Taper inspo) -->
  {stopwatch_section()}

  <!-- ABOUT -->
  <section class="about" id="o-nama">
    <div class="about__frame">
      <div class="about__media"><img class="about__img" data-fixed-bg src="images/web/stairway.jpg" alt="Stepenište salona sa svetlećim logom Paša Berber" loading="lazy"></div>
      <div class="about__grad"></div>
      <div class="about__blur" aria-hidden="true"></div>
      <div class="about__top">
        <div class="sec-head__title" style="width:auto"><p class="tag" data-reveal>O nama</p><h2 class="h2 about__title" data-reveal style="--d:.06s">Paša Berber</h2></div>
        <p class="about__est" data-reveal style="--d:.1s">Vojvode Stepe 232</p>
      </div>
      <div class="about__texts">
        <div class="about__cols">
          <p class="about__col" data-reveal>Paša Berber je mesto za muškarce koji cene kvalitet i vole da odvoje vreme za sebe. Dobar izgled počinje šišanjem, ali se ne završava tu.</p>
          <p class="about__col" data-reveal style="--d:.08s">Posvećujemo pažnju kosi, bradi i nezi lica. Uz savremene aparate i pažljivo odabrane tretmane, svaka poseta postaje mali ritual uživanja.</p>
        </div>
        <div class="about__sign" data-reveal><span class="about__sign-name">Paša Berber</span><span class="about__sign-role">Voždovac, Beograd</span></div>
        <a class="btn" href="o-nama.html" data-reveal>Više o nama{ic("dcaret")}</a>
      </div>
    </div>
  </section>

  <!-- QUOTE (scroll scene) -->
  <section class="quote" data-quote aria-label="Citat">
    <div class="quote__sticky">
      <div class="quote__text">
        <blockquote>„Dobar izgled <em>počinje šišanjem,</em> ali se ne završava tu.“</blockquote>
        <cite class="h4">Paša Berber</cite>
      </div>
      <div class="quote__graphic" aria-hidden="true"><svg viewBox="0 0 124 124"><path d="{QUOTE_PATH}"/></svg></div>
      <div class="quote__shape" aria-hidden="true"></div>
    </div>
  </section>

  <!-- STATS -->
  <section class="section bg-dark stats" aria-label="Paša Berber u brojevima">
    <div class="stats__grid">
      <div class="stat" data-reveal><span class="stat__num"><span data-count="1900">1.900</span><small>RSD</small></span><span class="stat__label">Klasično šišanje i fade, sa aftershave-om i kolonjskom vodom.</span></div>
      <div class="stat" data-reveal style="--d:.06s"><span class="stat__num">30–45<small>min</small></span><span class="stat__label">Koliko okvirno traje jedno šišanje.</span></div>
      <div class="stat" data-reveal style="--d:.12s"><span class="stat__num">90–120<small>min</small></span><span class="stat__label">Koliko traje Pasha VIP Facial Grooming tretman.</span></div>
      <div class="stat" data-reveal style="--d:.18s"><span class="stat__num"><span data-count="15">15</span><small>koraka</small></span><span class="stat__label">Nege u VIP tretmanu, od šišanja do parfema.</span></div>
    </div>
  </section>

  <!-- TEXT TICKER (scroll scene) -->
  <section class="tick" data-tick aria-hidden="true">
    <div class="tick__sticky">
      <div class="tick__band"><div class="tick__track">{tick_words()}</div></div>
      <div class="tick__img"><img src="images/web/interior-3.jpg" alt="" loading="lazy"></div>
    </div>
  </section>

  <!-- VIP SLIDESHOW -->
  <section class="vip" id="vip" aria-label="VIP tretman i izdvojene usluge">
    <div class="slides" data-slides data-reveal>
      <div class="slides__track">
        {sl}
      </div>
      <div class="slides__dots">{dots}</div>
    </div>
  </section>

  {contact_section()}
</main>
{footer()}
{SCRIPTS}'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(add_srcset(html, os.path.join(OUT, "images", "web")))

def build_privacy():
    html = head("Politika privatnosti | Paša Berber",
                "Politika privatnosti salona Paša Berber: koje podatke prikupljamo putem forme za zakazivanje, kako ih koristimo i kako možete tražiti njihovo brisanje.",
                SITE + "privacy.html")
    html += f'''<body>
{SPRITE}
{nav("")}
<main>
  <section class="phero">
    <div class="phero__inner" data-reveal>
      <p class="phero__crumb"><a href="index.html">Početna</a><span aria-hidden="true">/</span>Pravno</p>
      <h1 class="phero__title">Politika privatnosti</h1>
      <p class="phero__sub">Koje podatke prikupljamo, kako ih koristimo i kako možete tražiti njihovo brisanje.</p>
    </div>
  </section>
  <section class="legal bg-light">
    <div class="legal__body">
      <p class="legal__meta small">Poslednje ažuriranje: 20. novembar 2026.</p>
      <p>Ova politika objašnjava kako Paša Berber, Vojvode Stepe 232, Beograd, prikuplja i koristi lične podatke koje nam ostavite putem sajta. Podatke obrađujemo u skladu sa Zakonom o zaštiti podataka o ličnosti Republike Srbije.</p>
      <h2 class="h3">Koje podatke prikupljamo</h2>
      <p>Kada pošaljete formu za zakazivanje ili formu za poruku na stranici Kontakt, prikupljamo:</p>
      <ul><li>ime i prezime,</li><li>broj telefona,</li><li>izabrane usluge, željeni dan i doba dana (forma za zakazivanje),</li><li>vašu poruku, ako je napišete.</li></ul>
      <p>Ovi podaci stižu nam na email i upisuju se u našu tabelu (Google), a sajt vam istovremeno otvara WhatsApp sa istom porukom. Na poruke poslate preko WhatsApp-a primenjuju se i pravila privatnosti servisa WhatsApp.</p>
      <h2 class="h3">Kako koristimo podatke</h2>
      <p>Podatke koristimo isključivo da bismo odgovorili na vaš upit i potvrdili termin. Ne šaljemo reklamne poruke bez vaše saglasnosti.</p>
      <h2 class="h3">Čuvanje i deljenje</h2>
      <p>Podatke ne prodajemo i ne delimo sa trećim licima. Čuvamo ih samo onoliko dugo koliko je potrebno da obradimo vaš zahtev, a zatim ih brišemo.</p>
      <h2 class="h3">Vaša prava</h2>
      <p>Imate pravo da zatražite uvid, ispravku ili brisanje svojih podataka. Pišite nam na <a href="{EMAIL_HREF}">{EMAIL}</a> ili nas pozovite na <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> i obrisaćemo ih bez odlaganja.</p>
      <h2 class="h3">Kolačići</h2>
      <p>Sajt ne koristi kolačiće za praćenje ili oglašavanje. Fontove učitavamo preko Google Fonts servisa, a na stranici Kontakt prikazujemo mapu Google Maps servisa. Oba servisa mogu zabeležiti vašu IP adresu.</p>
      <h2 class="h3">Kontakt</h2>
      <p>Paša Berber, Vojvode Stepe 232, Voždovac, Beograd. Email: <a href="{EMAIL_HREF}">{EMAIL}</a>.</p>
    </div>
  </section>
</main>
{footer()}
{SCRIPTS}'''
    open(os.path.join(OUT, "privacy.html"), "w", encoding="utf-8").write(add_srcset(html, os.path.join(OUT, "images", "web")))

import pages as _pages, blog as _blog, seo as _seo
build_index(); build_privacy(); _pages.build_pages(_sys.modules[__name__]); _blog.build_blog(_sys.modules[__name__])
_n = _seo.finalize(_sys.modules[__name__]); print("sitemap urls:", _n)
print("built")
