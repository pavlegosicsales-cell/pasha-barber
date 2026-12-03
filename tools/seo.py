# ==========================================================================
# SEO pass, run after every page is generated (idempotent: pages are rebuilt
# from scratch on each build, then this pass adds to them).
#   - BarberShop (LocalBusiness) structured data: home + Kontakt
#   - BreadcrumbList on every sub-page and blog post
#   - FAQPage on Rezervacije (from the FAQ markup on the page)
#   - hero image preload on the home page (LCP)
#   - web manifest link on every page
#   - sitemap.xml, robots.txt, site.webmanifest, 404.html
# Phone and opening hours enter the schema automatically once they are real
# (no placeholder digits / brackets).
# ==========================================================================
import os, re, json, html as H
from datetime import date

PAGE_NAMES = {
    "usluge.html": "Usluge", "o-nama.html": "O nama", "rezervacije.html": "Rezervacije",
    "kontakt.html": "Kontakt", "blog.html": "Blog", "privacy.html": "Politika privatnosti",
}
SITEMAP_PRIORITY = {
    "index.html": "1.0", "usluge.html": "0.9", "rezervacije.html": "0.9", "kontakt.html": "0.8",
    "o-nama.html": "0.7", "blog.html": "0.6", "privacy.html": "0.2",
}


def _price_num(p):
    return re.sub(r"\D", "", p)


def business_ld(b):
    site = b.SITE
    offers = []
    for cid, label, _sub in b.WIZ_CATS:
        for name, dur, price in b.WIZ_SERVICES[cid]:
            offers.append({"@type": "Offer", "itemOffered": {"@type": "Service", "name": name, "description": f"{label}, okvirno {dur}"},
                           "price": _price_num(price), "priceCurrency": "RSD"})
    ld = {
        "@context": "https://schema.org", "@type": "BarberShop", "@id": site + "#salon",
        "name": "Paša Berber", "url": site,
        "description": "Berber salon na Voždovcu: klasično šišanje i fade, kraljevsko šišanje, klasično i Royal Pasha brijanje i Pasha VIP Facial Grooming tretman.",
        "image": [site + "images/web/og-image.jpg", site + "images/web/hero.jpg", site + "images/web/interior-1.jpg"],
        "logo": site + "images/web/logo-400.png",
        "email": b.EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Vojvode Stepe 232", "addressLocality": "Beograd",
                    "addressRegion": "Voždovac", "addressCountry": "RS"},
        "geo": {"@type": "GeoCoordinates", "latitude": 44.7708107, "longitude": 20.4778534},  # OpenStreetMap, Vojvode Stepe 232
        "areaServed": [{"@type": "Place", "name": "Voždovac"}, {"@type": "City", "name": "Beograd"}],
        "priceRange": "300–8.800 RSD", "currenciesAccepted": "RSD", "paymentAccepted": "Gotovina",
        "sameAs": [b.IG, b.TT],
        "hasMap": b.MAPS,
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Cenovnik", "itemListElement": offers},
    }
    if "000000" not in b.PHONE_TEL:
        ld["telephone"] = b.PHONE_TEL
    if getattr(b, "OPENING", None):
        ld["openingHoursSpecification"] = [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": days, "opens": o, "closes": cl} for days, o, cl in b.OPENING]
    return ld


def breadcrumb_ld(site, trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": site + u} for i, (n, u) in enumerate(trail)]}


def _strip(s):
    return H.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def faq_ld(page_html):
    qs = re.findall(r'<span class="qa__q">(.*?)</span>.*?<p class="qa__a">(.*?)</p>', page_html, re.S)
    if not qs:
        return None
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _strip(q), "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in qs]}


def _script(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def _inject_head(html, snippet):
    return html.replace("</head>", snippet + "</head>", 1)


def write_404(b):
    ic = b.ic
    html = b.head("Stranica nije pronađena | Paša Berber",
                  "Stranica koju tražite ne postoji ili je premeštena. Vratite se na početnu, pogledajte usluge i cene ili nam pišite na WhatsApp da zakažete termin.",
                  b.SITE + "404.html", '<meta name="robots" content="noindex">\n')
    html += f'''<body>
{b.SPRITE}
{b.nav("")}
<main>
  <section class="phero phero--404">
    <div class="phero__inner" data-reveal>
      <p class="phero__crumb"><a href="index.html">Početna</a><span aria-hidden="true">/</span>404</p>
      <h1 class="phero__title">Stranica nije pronađena</h1>
      <p class="phero__sub">Ova stranica ne postoji ili je premeštena. Evo gde možete dalje:</p>
      <div class="e404__actions">
        <a class="btn" href="index.html">Početna{ic("dcaret")}</a>
        <a class="btn" href="usluge.html">Usluge i cene{ic("dcaret")}</a>
        {b.wa_btn(cls="btn btn--solid")}
      </div>
    </div>
  </section>
</main>
{b.footer()}
{b.SCRIPTS}'''
    open(os.path.join(b.OUT, "404.html"), "w", encoding="utf-8").write(html)


def finalize(b):
    out, site = b.OUT, b.SITE
    write_404(b)
    pages = sorted(f for f in os.listdir(out) if f.endswith(".html") and not f.startswith("_"))
    for f in pages:
        path = os.path.join(out, f)
        s = open(path, encoding="utf-8").read()
        add = ""
        if "site.webmanifest" not in s:
            add += '<link rel="manifest" href="site.webmanifest">\n'
        if f == "index.html":
            add += '<link rel="preload" as="image" href="images/web/hero.jpg" fetchpriority="high">\n'
            add += _script(business_ld(b))
        elif f in PAGE_NAMES:
            add += _script(breadcrumb_ld(site, [("Početna", ""), (PAGE_NAMES[f], f)]))
            if f == "kontakt.html":
                add += _script(business_ld(b))
            if f == "rezervacije.html":
                fq = faq_ld(s)
                if fq:
                    add += _script(fq)
        elif f.startswith("blog-"):
            m = re.search(r'<h1 class="post__title">(.*?)</h1>', s, re.S)
            title = _strip(m.group(1)) if m else f
            add += _script(breadcrumb_ld(site, [("Početna", ""), ("Blog", "blog.html"), (title, f)]))
        if add:
            open(path, "w", encoding="utf-8").write(_inject_head(s, add))

    # sitemap.xml + robots.txt + manifest
    today = date.today().isoformat()
    urls = []
    for f in pages:
        if f in ("404.html", "cenovnik.html"):  # cenovnik.html is the TV screen (noindex)
            continue
        loc = site if f == "index.html" else site + f
        pr = SITEMAP_PRIORITY.get(f, "0.5")
        urls.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>")
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /apps-script/\n\nSitemap: {site}sitemap.xml\n")
    manifest = {"name": "Paša Berber", "short_name": "Paša Berber", "start_url": "/", "display": "browser",
                "background_color": "#0a0a0a", "theme_color": "#0a0a0a", "lang": "sr-Latn",
                "icons": [{"src": "images/web/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
                          {"src": "images/web/logo-400.png", "sizes": "395x400", "type": "image/png"}]}
    open(os.path.join(out, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps(manifest, ensure_ascii=False, indent=2))
    return len(urls)
