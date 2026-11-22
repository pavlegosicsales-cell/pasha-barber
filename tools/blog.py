# ==========================================================================
# BLOG: index (blog.html) + one page per post (blog-<slug>.html)
# Layout recreated from barbershop.framer.website /blog and /blog/<post>:
# pattern page hero, black title bar, topic filter chips, 3-column cards;
# post: centred title, boxed meta, full-width photo, sticky table of contents
# with share links, body with Staatliches subheads, booking box, related posts.
# Copy: only facts from the client's price list (prices, durations, VIP steps)
# and the client's own text. No invented claims, no named staff.
# ==========================================================================
import os, json, re
from urllib.parse import quote

DATE_ISO = "2026-11-22"
DATE_TXT = "22. novembar 2026."

POSTS = [
    {
        "slug": "vip-pasha-spa-ritual",
        "title": "Šta sve uključuje VIP Pasha spa ritual",
        "seo_title": "VIP Pasha spa ritual: šta uključuje | Paša Berber",
        "desc": "VIP Pasha spa ritual traje od 90 do 120 minuta i košta 6.000 RSD. Pogledajte šta sve uključuje, od pranja kose i šišanja do pare, maske i masaže.",
        "topic": "Usluge",
        "img": "towel-1", "alt": "Crni peškir sa zlatnim logom Pasha pored lavaboa",
        "cta": ("usluga", "VIP Pasha spa ritual"), "cta_label": "Zakaži VIP ritual",
        "intro": "VIP Pasha spa ritual je najduža i najpotpunija usluga u našem cenovniku. Traje okvirno od 90 do 120 minuta i košta 6.000 RSD. Evo šta se dešava od trenutka kada sednete u stolicu do završnog mirisa.",
        "sections": [
            ("Prvo kosa i brada", ["Ritual počinje pranjem kose. Zatim sledi šišanje po vašoj meri, uz razgovor o tome kako volite da nosite kosu, i sređivanje brade."]),
            ("Para i maska", ["Petnaest minuta pare za lice, a zatim maska za lice. Ovo je trenutak da se zavalite u stolicu i odmorite."]),
            ("Topli i hladni peškir", ["Topao peškir opušta, a hladan osvežava. Smena jednog i drugog je klasičan berberski detalj koji se pamti."]),
            ("Masaža lica i ramena", ["Sledi masaža lica, a zatim masaža ramena masažnim pištoljem, za napetost koja se skupi posle dugog dana."]),
            ("Završni detalji", ["Krema za lice, stilizovanje kose i završni miris. Ustajete iz stolice sređeni i odmorni."]),
            ("Za koga je", ["Za dane kada želite više od šišanja: pre važnog događaja, posle napornog perioda ili jednostavno kada želite sat i po samo za sebe."]),
        ],
    },
    {
        "slug": "royal-brijanje-topli-peskir-i-para",
        "title": "Royal brijanje: zašto topli peškir i para pre britve",
        "seo_title": "Royal brijanje uz topli peškir | Paša Berber",
        "desc": "Royal brijanje je klasično brijanje britvom uz topli peškir i paru za lice. Saznajte zašto je toplota pre britve važna i kako se razlikuje od običnog.",
        "topic": "Saveti",
        "img": "hero", "alt": "Berberska stolica sa logom Paša Berber ispred ogledala i lavaboa",
        "cta": ("usluga", "Royal brijanje"), "cta_label": "Zakaži royal brijanje",
        "intro": "Royal brijanje je klasično brijanje britvom uz topli peškir i paru za lice. Kod nas traje okvirno od 35 do 45 minuta i košta 2.400 RSD. Zašto je toplota pre britve toliko važna?",
        "sections": [
            ("Toplota omekšava dlaku", ["Topao peškir i para omekšavaju dlaku i kožu, pa britva lakše klizi. Brijanje je zato glatkije i prijatnije, sa manje povlačenja."]),
            ("Britva, ne mašinica", ["Britva skida dlaku tik uz kožu i ostavlja čiste linije. Za to su potrebni mirna ruka i vreme, zato royal brijanje ne radimo na brzinu."]),
            ("Razlika u odnosu na obično brijanje", ["Brijanje brade britvom traje okvirno 30 minuta i košta 1.600 RSD. Fokus je na obliku i linijama. Royal brijanje dodaje topli peškir i paru, pa je više ritual nego usputna usluga."]),
            ("Kada ga izabrati", ["Pre važnog događaja, kada želite potpuno glatko lice, ili kada vam je potreban predah od svakodnevne žurbe."]),
        ],
    },
    {
        "slug": "fade-makaze-ili-klasika",
        "title": "Fade, makaze ili klasika: kako da izaberete šišanje",
        "seo_title": "Fade, makaze ili klasično šišanje | Paša Berber",
        "desc": "Fade, šišanje makazama ili klasično muško šišanje? Pogledajte razlike, okvirno trajanje i cene, i kako da zajedno sa berberom izaberete pravu tehniku.",
        "topic": "Saveti",
        "img": "fade-cut", "alt": "Fade šišanje iz salona Paša Berber, pogled sa strane",
        "cta": ("kategorija", "kosa"), "cta_label": "Zakaži šišanje",
        "intro": "U cenovniku imamo tri vrste šišanja: muško šišanje, fade i šišanje makazama. Sva tri traju okvirno od 30 do 45 minuta. Razlika je u tehnici i u izgledu koji želite.",
        "sections": [
            ("Fade šišanje", ["Kosa sa strane i pozadi postepeno prelazi od kože ka dužini. Fade može biti nizak, srednji ili visok, zavisno od toga koliko visoko počinje prelaz. Izgleda čisto i moderno.", "Cena: 1.800 RSD, okvirno 30 do 45 minuta."]),
            ("Šišanje makazama", ["Makaze daju mekši i prirodniji oblik, posebno kod duže kose i kose koja ima volumen.", "Cena: 2.700 RSD, okvirno 35 do 45 minuta."]),
            ("Muško šišanje", ["Kompletno muško šišanje, prilagođeno obliku glave i načinu na koji nosite kosu.", "Cena: 3.200 RSD, okvirno 30 do 45 minuta."]),
            ("Ne morate da znate unapred", ["Svako šišanje kod nas počinje razgovorom. Recite nam kako nosite kosu, koliko vremena odvajate za styling i šta vam smeta, pa zajedno izaberemo pravu tehniku."]),
            ("Pranje i styling", ["Ako želite da izađete potpuno sređeni, dodajte pranje i stilizovanje kose: 800 RSD, okvirno 15 do 20 minuta."]),
        ],
    },
    {
        "slug": "kako-odrzavati-bradu",
        "title": "Kako da održavate bradu između dva termina",
        "seo_title": "Kako održavati bradu između termina | Paša Berber",
        "desc": "Nekoliko jednostavnih navika za uredniju bradu između dva termina: pranje, češljanje, nega kože i zašto linije na obrazima i vratu treba ostaviti berberu.",
        "topic": "Saveti",
        "img": "chair-closeup", "alt": "Berberska stolica sa zlatnim logom u salonu Paša Berber",
        "cta": ("kategorija", "brada"), "cta_label": "Zakaži sređivanje brade",
        "intro": "Dobro oblikovana brada izgleda najbolje prvih dana posle sređivanja. Uz nekoliko jednostavnih navika, taj izgled možete da zadržite i do sledećeg termina.",
        "sections": [
            ("Perite bradu redovno", ["Brada skuplja prašinu i masnoću kao i kosa. Operite je blagim šamponom ili sredstvom za bradu nekoliko puta nedeljno, dobro isperite i osušite peškirom."]),
            ("Češljajte je svaki dan", ["Češalj ili četka raspoređuju prirodne masnoće, sprečavaju zaplitanje i drže dlaku u pravcu u kome raste."]),
            ("Ne dirajte linije sami", ["Najčešća greška je skraćivanje linija na obrazima i vratu kod kuće. Malo pomeranje linije menja ceo oblik brade, zato je liniju bolje ostaviti berberu."]),
            ("Negujte kožu ispod brade", ["Koža ispod brade se lako isuši. Ulje ili balzam za bradu neguju i dlaku i kožu. Uskoro i naši proizvodi za bradu, u salonu."]),
            ("Kada doći na sređivanje", ["Zavisi od toga koliko brzo vam brada raste i koliko precizne linije volite. Za uredan izgled obično je dovoljno sređivanje na dve do četiri nedelje.", "Ako vam smetaju sede dlake, farbanje brade traje okvirno 20 do 30 minuta i košta 1.800 RSD."]),
        ],
    },
]


def read_min(p):
    words = len((p["intro"] + " " + " ".join(" ".join(ps) for _, ps in p["sections"])).split())
    return max(1, round(words / 200))


def build_blog(b):
    ic, head, nav, footer, SPRITE, SCRIPTS, SITE, IG = b.ic, b.head, b.nav, b.footer, b.SPRITE, b.SCRIPTS, b.SITE, b.IG

    def write(name, html):
        open(os.path.join(b.OUT, name), "w", encoding="utf-8").write(b.add_srcset(html, os.path.join(b.OUT, "images", "web")))

    def card(p, i=0):
        return f'''<a class="bcard" href="blog-{p["slug"]}.html" data-topic="{p["topic"]}" data-reveal style="--d:{(i % 3) * 0.07:.2f}s">
          <div class="bcard__media"><img src="images/web/{p["img"]}.jpg" alt="{p["alt"]}" loading="lazy"></div>
          <p class="bcard__meta"><span>{p["topic"]}</span><span>{DATE_TXT}</span></p>
          <h3 class="bcard__title">{p["title"]}</h3>
        </a>'''

    # ---------------------------------------------------------------- index
    topics = {}
    for p in POSTS:
        topics[p["topic"]] = topics.get(p["topic"], 0) + 1
    chips = f'<button class="chip is-active" type="button" data-filter="all">Sve <span>{len(POSTS)}</span></button>' + "".join(
        f'<button class="chip" type="button" data-filter="{t}">{t} <span>{n}</span></button>' for t, n in topics.items())

    html = head("Blog | Paša Berber, berber salon na Voždovcu",
                "Saveti o šišanju, bradi i nezi lica iz salona Paša Berber na Voždovcu: kako izabrati šišanje, održavati bradu i šta uključuje VIP Pasha spa ritual.",
                SITE + "blog.html")
    html += f'''<body>
{SPRITE}
{nav("blog")}
<main>
  <section class="phero">
    <div class="phero__inner" data-reveal>
      <p class="phero__crumb"><a href="index.html">Početna</a><span aria-hidden="true">/</span>Blog</p>
      <h1 class="phero__title">Blog</h1>
      <p class="phero__sub">Saveti o kosi, bradi i nezi lica iz salona na Vojvode Stepe 232.</p>
    </div>
  </section>

  <section class="section bg-light blog">
    <div class="wrap blog__wrap">
      <h2 class="tbar">Vredi pročitati</h2>
      <div class="chips" role="group" aria-label="Teme">{chips}</div>
      <div class="bgrid" data-bgrid>
        {"".join(card(p, i) for i, p in enumerate(POSTS))}
      </div>
    </div>
  </section>
</main>
{footer()}
{SCRIPTS}'''
    write("blog.html", html)

    # ---------------------------------------------------------------- posts
    for p in POSTS:
        url = SITE + f'blog-{p["slug"]}.html'
        mins = read_min(p)
        toc = "".join(f'<a class="toc__link{" is-active" if i == 0 else ""}" href="#deo-{i+1}" data-toc="deo-{i+1}"><span>{i+1:02d}</span>{t}</a>'
                      for i, (t, _ps) in enumerate(p["sections"]))
        body = f'<p class="post__intro">{p["intro"]}</p>' + "".join(
            f'<h2 class="post__h" id="deo-{i+1}">{t}:</h2>' + "".join(f"<p>{x}</p>" for x in ps)
            for i, (t, ps) in enumerate(p["sections"]))
        kind, val = p["cta"]
        cta_href = b.wa_service(val) if kind == "usluga" else b.wa(f"Zdravo! Želim da zakažem termin, kategorija: {val.capitalize()}.")
        related = [q for q in POSTS if q is not p][:3]
        share_u = quote(url, safe="")
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
              "image": SITE + f'images/web/{p["img"]}.jpg', "datePublished": DATE_ISO, "dateModified": DATE_ISO,
              "author": {"@type": "Organization", "name": "Paša Berber"},
              "publisher": {"@type": "Organization", "name": "Paša Berber", "logo": {"@type": "ImageObject", "url": SITE + "images/web/logo-400.png"}},
              "mainEntityOfPage": url, "inLanguage": "sr-Latn"}
        extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'

        html = head(p["seo_title"], p["desc"], url, extra)
        html += f'''<body>
{SPRITE}
{nav("blog")}
<main>
  <article class="post">
    <header class="post__head">
      <a class="post__back" href="blog.html">{ic("caret", "icon post__back-ico")}Svi tekstovi</a>
      <h1 class="post__title">{p["title"]}</h1>
      <ul class="post__meta">
        <li><span>Autor</span>Paša Berber</li>
        <li><span>Tema</span>{p["topic"]}</li>
        <li><span>Datum</span><time datetime="{DATE_ISO}">{DATE_TXT}</time></li>
        <li><span>Čitanje</span>{mins} min</li>
      </ul>
    </header>
    <div class="post__hero"><img src="images/web/{p["img"]}.jpg" alt="{p["alt"]}" fetchpriority="high"></div>
    <div class="post__grid">
      <aside class="post__side">
        <nav class="toc" aria-label="U ovom tekstu">
          <p class="toc__title">U ovom tekstu</p>
          {toc}
        </nav>
        <div class="share">
          <p class="toc__title">Podelite tekst</p>
          <div class="share__row">
            <a class="share__btn" href="https://wa.me/?text={share_u}" target="_blank" rel="noopener">WhatsApp</a>
            <a class="share__btn" href="viber://forward?text={share_u}">Viber</a>
            <a class="share__btn" href="https://www.facebook.com/sharer/sharer.php?u={share_u}" target="_blank" rel="noopener">Facebook</a>
          </div>
          <button class="share__copy" type="button" data-copy="{url}"><span data-copy-label>Kopiraj link</span></button>
        </div>
      </aside>
      <div class="post__body" data-post-body>
        {body}
        <div class="post__cta">
          <p class="tag">Rezervacije</p>
          <p class="h3">Spremni za svoj termin?</p>
          <p>Pišite nam na WhatsApp i dogovorite termin. Poruka sa uslugom je već napisana.</p>
          {b.wa_btn(cta_href, "Pišite na WhatsApp", "btn btn--solid")}
        </div>
      </div>
    </div>
  </article>

  <section class="section bg-light more">
    <div class="wrap">
      <div class="more__head" data-reveal><p class="tag">Još tekstova</p><h2 class="h2">Čitajte dalje</h2></div>
      <div class="bgrid">{"".join(card(q, i) for i, q in enumerate(related))}</div>
    </div>
  </section>
</main>
{footer()}
{SCRIPTS}'''
        write(f'blog-{p["slug"]}.html', html)
