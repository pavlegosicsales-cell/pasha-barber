# ==========================================================================
# SUB-PAGES: Usluge, O nama, Rezervacije, Kontakt (+ privacy hero)
# Layouts follow the inspo sub-pages:
#   barbershop.framer.website /services /about /contact  (page hero with tool
#   pattern, black title bars, cream price menu with sticky category nav,
#   gold-ruled headings, checklist, full-bleed photo band, team-style cards,
#   3-column contact strip, centred card over a split background)
#   taper-barbers.framer.website /book                    (split booking layout,
#   hours as rows, FAQ with plus icons, script accent in the heading)
# Copy: client price list PDF, the client's own welcome text (kept in their
# "ti" voice on O nama), client answers (cash only, own products coming,
# owner stays anonymous).
# ==========================================================================
import os


def build_pages(b):
    ic, head, nav, footer, SPRITE, SCRIPTS = b.ic, b.head, b.nav, b.footer, b.SPRITE, b.SCRIPTS
    SITE, IG, TT, MAPS = b.SITE, b.IG, b.TT, b.MAPS
    PHONE_TEL, PHONE_TXT, EMAIL, EMAIL_HREF, HOURS = b.PHONE_TEL, b.PHONE_TXT, b.EMAIL, b.EMAIL_HREF, b.HOURS

    write_pattern(b)

    def write(name, html):
        open(os.path.join(b.OUT, name), "w", encoding="utf-8").write(b.add_srcset(html, os.path.join(b.OUT, "images", "web")))

    def vid(name, label):
        return (f'<video src="images/web/{name}.mp4" poster="images/web/{name}-poster.jpg" muted loop playsinline '
                f'preload="none" data-inview aria-label="{label}"></video>')

    def phero(title, sub, crumb):
        return f'''<section class="phero">
    <div class="phero__inner" data-reveal>
      <p class="phero__crumb"><a href="index.html">Početna</a><span aria-hidden="true">/</span>{crumb}</p>
      <h1 class="phero__title">{title}</h1>
      <p class="phero__sub">{sub}</p>
    </div>
  </section>'''

    def tbar(text, tag="h2"):
        return f'<{tag} class="tbar">{text}</{tag}>'

    def checks(items):
        return '<ul class="checks">' + "".join(f'<li><span class="checks__ico">{ic("sparkle")}</span>{t}</li>' for t in items) + "</ul>"

    def marquee(words):
        one = "".join(f'<span class="mq__word">{w}<svg aria-hidden="true"><use href="#i-star"/></svg></span>' for w in words)
        return f'<div class="mq" aria-hidden="true"><div class="mq__track">{one}{one}</div></div>'

    TICK = ["Šišanje", "Fade", "Kraljevsko šišanje", "Royal Pasha brijanje", "Nega lica", "VIP tretman"]
    hours_rows = "".join(
        f'<div class="hours__row"><span>{h.split(":", 1)[0]}</span><span>{h.split(":", 1)[1].strip()}</span></div>' for h in HOURS)

    # ================================================================== USLUGE
    FEATURED = [
        ("towel-1", "Crni peškir sa zlatnim logom Pasha", "Pasha VIP Facial Grooming Treatment", "8.800 RSD", "90–120 min",
         ["Šišanje i sređivanje brade", "Čišćenje lica, piling i ultrazvučni vakuum", "Para, maska za lice i nos, peškiri i vosak", "Masaža lica i ramena, ulja, krema i parfem"]),
        ("beard-trim-poster", "Oblikovanje brade u salonu Paša Berber", "Royal Pasha brijanje", "2.800 RSD", "45–60 min",
         ["Pranje brade lux šamponom", "Brijanje britvom", "Para, maska za lice i nos, peškiri", "Ulja, masaža lica i ramena, parfem"]),
        ("interior-2", "Lavaboi i ogledala u salonu", "Kraljevsko šišanje", "3.600 RSD", "60–75 min",
         ["Šišanje po vašoj meri", "Para i lux maska za lice i nos", "Topli i hladni peškir, masaža lica i ramena", "Krema, aftershave, styling i parfem"]),
    ]
    from urllib.parse import quote as _q
    pkg_html = "".join(f'''<article class="pkg" data-reveal style="--d:{i*0.08:.2f}s">
          <div class="pkg__media"><img src="images/web/{img}.jpg" alt="{alt}" loading="lazy"><h3 class="pkg__title">{t}</h3></div>
          <div class="pkg__meta"><span class="pkg__price">{b.PROMO_BADGE if t in b.PROMO else ""}{b.promo_price(t, price, "pkg__old")}</span><span class="pkg__dur">{dur}</span></div>{b.promo_note("pkg__promo") if t in b.PROMO else ""}
          {checks(items)}
          {b.wa_btn(b.wa_service(t), "Pišite na WhatsApp", "btn btn--dark pkg__btn")}
        </article>''' for i, (img, alt, t, price, dur, items) in enumerate(FEATURED))

    MENU = [
        ("kosa", "Šišanje", "Šišanje i stilizovanje", "fade-cut", "Fade šišanje iz salona Paša Berber",
         "Svako šišanje počinje razgovorom o tome kako volite da nosite kosu.",
         [("Klasično šišanje i fade", "30–45 min", "1.900 RSD", "Sa aftershave-om i kolonjskom vodom"),
          ("Kraljevsko šišanje", "60–75 min", "3.600 RSD", "Šišanje, para na lice, lux maska za lice i nos, topli i hladni peškir, opuštajuća masaža lica, masaža ramena električnim maserom, hidratantna krema za lice, aftershave i kolonjska voda, styling i parfem")]),
        ("brada", "Brijanje", "Brada i brijanje", "chair-closeup", "Berberska stolica sa zlatnim logom na naslonu",
         "Topao peškir, para i britva, bez žurbe.",
         [("Klasično brijanje", "30 min", "1.800 RSD", "Topli i hladni peškir, aftershave, kolonjska voda, parfem i krema za lice"),
          ("Royal Pasha brijanje", "45–60 min", "2.800 RSD", "Pranje brade lux šamponom za bradu, brijanje, para na lice, profesionalna maska za lice i nos, topli i hladni peškir, ulja i serum za rast brade, krema za lice i masaža, masaža ramena električnim pištoljem, aftershave, kolonjska voda i parfem")]),
        ("lice", "Dodatne usluge", "Dodatne usluge", "taper-cut", "Šišanje sa prelazom na potiljku u salonu Paša Berber",
         "Dodajte uz bilo koju uslugu.",
         [("Vosak za uši", "5–10 min", "400 RSD", ""), ("Vosak za nos", "5–10 min", "350 RSD", ""),
          ("Maska za lice", "15–20 min", "500 RSD", ""), ("Topli peškir", "5 min", "400 RSD", ""),
          ("Hladni peškir", "5 min", "400 RSD", ""), ("Maska za nos", "10–15 min", "300 RSD", "")]),
        ("vip-ritual", "VIP tretman", "Pasha VIP Facial Grooming Treatment", "interior-3", "Stolica i radno mesto u crno-zlatnom enterijeru",
         "Za dane kada želite da ostanete malo duže. Petnaest koraka nege, od šišanja do parfema.",
         [("Pasha VIP Facial Grooming Treatment", "90–120 min", "8.800 RSD", "Šišanje i sređivanje brade, profesionalno čišćenje lica, nežno čišćenje električnom četkom i piling lica, ultrazvučni vakuum za kožu, topla para na lice, profesionalni piling tretman, profesionalna maska za lice i nos, topli i hladni peškir, čišćenje ušiju i nosa toplim voskom, opuštajuća masaža lica (3–5 min), masaža ramena pištoljem (5 min), ulje i serum za bradu, ulje sa keratinom i serum za rast kose, hidratantna krema za lice, aftershave, kolonjska voda, parfem i stilizovanje kose")]),
    ]

    def mrow(name, dur, price, sub):
        s = f'<span class="mrow__sub">{sub}</span>' if sub else ""
        if name in b.PROMO:
            s += b.promo_note("mrow__promo")
            price = b.promo_price(name, price, "mrow__old")
        from urllib.parse import quote
        cls = "mrow mrow--long" if len(name) > 26 else "mrow"  # long names may wrap in the one-screen layout
        badge = b.PROMO_BADGE if name in b.PROMO else ""
        return (f'<a class="{cls}" href="{b.wa_service(name)}" target="_blank" rel="noopener" aria-label="Zakaži na WhatsApp: {name}, {"akcija " + b.PROMO[name] if name in b.PROMO else price}">'
                f'<span class="mrow__line"><span class="mrow__name">{name}</span>{badge}<span class="mrow__rule"></span>'
                f'<span class="mrow__dur">{dur}</span><span class="mrow__price">{price}</span>'
                f'<span class="mrow__go">{ic("caret")}</span></span>{s}</a>')

    menu_nav = "".join(f'<a class="menu__link{" is-active" if i == 0 else ""}" href="#{cid}" data-menu-link="{cid}">{label}</a>'
                       for i, (cid, label, *_r) in enumerate(MENU))
    def menu_cats(reveal=True):
        return "".join(f'''<article class="menu__cat" id="{cid}" data-menu-cat{" data-reveal" if reveal else ""}>
            <div class="menu__media"><img src="images/web/{img}.jpg" alt="{alt}" loading="lazy"></div>
            <div class="menu__body">
              {tbar(title, "h3")}
              <p class="menu__lead">{lead}</p>
              <div class="menu__rows">{"".join(mrow(*r) for r in rows)}</div>
              {b.wa_btn(b.wa(f"Zdravo! Želim da zakažem termin, kategorija: {label}."), "Pišite na WhatsApp", "btn btn--dark menu__btn")}
            </div>
          </article>''' for (cid, label, title, img, alt, lead, rows) in MENU)
    menu_html = menu_cats()

    html = head("Usluge i cene | Paša Berber, Voždovac",
                "Klasično šišanje i fade, kraljevsko šišanje, klasično i Royal Pasha brijanje, dodatne usluge i Pasha VIP Facial Grooming tretman. Cene i okvirno trajanje.",
                SITE + "usluge.html")
    html += f'''<body>
{SPRITE}
{nav("usluge")}
<main>
  {phero("Usluge", "Kosa, brada i nega lica. Cene su u dinarima, a trajanje je okvirno.", "Usluge")}

  <section class="section bg-white pkgs">
    <div class="wrap">
      {tbar("Izdvajamo iz cenovnika")}
      <div class="pkgs__grid">{pkg_html}
      </div>
    </div>
  </section>

  <section class="section bg-light menu" id="cenovnik" data-menu-fit>
    <div class="wrap menu__wrap">
      <nav class="menu__nav" aria-label="Kategorije usluga">{menu_nav}<a class="menu__link menu__link--tv" href="cenovnik.html">Cenovnik za TV</a></nav>
      <div class="menu__cats">{menu_html}
      </div>
    </div>
  </section>

  <section class="bg-light mq-band">{marquee(TICK)}</section>

  {b.contact_section("h2", "Zakažite termin", "kontakt", tag="Rezervacije")}
</main>
{footer()}
{SCRIPTS}'''
    write("usluge.html", html)
    build_tv(b, menu_cats(reveal=False))

    # ================================================================== O NAMA
    REEL = [("salon-cape", "Priprema", "Pre svakog šišanja", "Berber stavlja ogrtač klijentu u salonu"),
            ("beard-trim", "Brada", "Oblikovanje i linije", "Oblikovanje brade mašinicom i češljem"),
            ("salon-tools", "Naš alat", "Na radnom mestu", "Mašinice za šišanje na radnom mestu"),
            ("fade-back", "Fade", "Gotov rez", "Gotovo fade šišanje, pogled otpozadi")]
    reel_html = "".join(f'''<figure class="crew" data-reveal style="--d:{i*0.06:.2f}s">
          <div class="crew__media">{vid(f, a)}</div>
          <figcaption class="crew__cap"><span class="crew__name">{t}</span><span class="crew__role">{s}</span></figcaption>
        </figure>''' for i, (f, t, s, a) in enumerate(REEL))

    html = head("O nama | Paša Berber, berber salon na Voždovcu",
                "Paša Berber je berber salon u Vojvode Stepe 232 na Voždovcu. Razgovor pre šišanja, topao peškir, britva i VIP tretman lica za muškarce koji vole da uživaju.",
                SITE + "o-nama.html")
    html += f'''<body>
{SPRITE}
{nav("o-nama")}
<main>
  {phero("O nama", "Berber salon na Voždovcu, Vojvode Stepe 232.", "O nama")}

  <section class="bg-light mq-band mq-band--top">{marquee(TICK)}</section>

  <section class="section bg-light story">
    <div class="wrap">
      <p class="story__intro" data-reveal>Dobro došao. Znaš onaj trenutak kad sedneš u berbersku stolicu, nasloniš glavu i dan malo uspori? Želimo da se baš tako osećaš kod nas.</p>
      <div class="story__cols">
        <div class="ruled" data-reveal>
          <h2 class="ruled__title">Prvo razgovor:</h2>
          <p>Zato prvo porazgovaramo o tome kako voliš da nosiš kosu i bradu. Nekad želiš da zadržiš svoj prepoznatljiv izgled, nekad je vreme da probaš nešto novo. U oba slučaja, važno nam je da se nasmeješ kad se pogledaš u ogledalo.</p>
        </div>
        <div class="ruled" data-reveal style="--d:.08s">
          <h2 class="ruled__title">Detalji koji prijaju:</h2>
          <p>Posebno volimo one detalje zbog kojih na trenutak zatvoriš oči. Topao peškir i blagu paru pre brijanja britvom. Masažu lica posle dugog dana.</p>
        </div>
      </div>
      <div class="story__split">
        <div class="story__text" data-reveal>
          <p class="story__big">A kad poželiš da ostaneš malo duže, tu je naš Pasha VIP Facial Grooming tretman. Dok mi sredimo kosu i bradu, posvetimo pažnju tvom licu i masažom opustimo ramena, tvoje je samo da se udobno smestiš i uživaš.</p>
          {checks(["Čišćenje lica i ultrazvučni vakuum", "Para, maske i topli i hladni peškiri", "Masaža lica i ramena"])}
        </div>
        <div class="story__media" data-reveal><img src="images/web/sign-wall.jpg" alt="Svetleći znak Pasha Berber na prugastom zidu salona" loading="lazy"></div>
      </div>
    </div>
  </section>

  <section class="band" aria-hidden="true">
    <div class="band__img" data-parallax="0.25"><img src="images/web/interior-1.jpg" alt="" loading="lazy"></div>
  </section>

  <section class="section bg-dark-2 note">
    <div class="wrap note__grid">
      <div class="note__media" data-reveal><img src="images/web/fade-cut.jpg" alt="Fade šišanje iz salona Paša Berber" loading="lazy"></div>
      <div class="note__body" data-reveal>
        <p class="note__big">Želimo da od nas poneseš dobru frizuru i onaj osećaj da si danas uradio nešto lepo za sebe.</p>
        <p class="note__small">Uskoro i naši proizvodi za kosu i bradu, da negu iz salona poneseš i kući. Pratite nas na Instagramu <a href="{IG}" target="_blank" rel="noopener">@pashaberberin</a>.</p>
        <p class="note__sign">Paša Berber</p>
        <p class="note__role">Vojvode Stepe 232, Voždovac</p>
      </div>
    </div>
  </section>

  <section class="section bg-dark-2 crews">
    <div class="sec-head" data-reveal>
      <div class="sec-head__title"><p class="tag">Iz salona</p><h2 class="h2">Pogled iza stolice</h2></div>
      <p class="sec-head__text">Nekoliko sekundi iz običnog dana u salonu na Vojvode Stepe 232.</p>
    </div>
    <div class="wrap crews__grid">
      {reel_html}
    </div>
  </section>

  {b.contact_section("h2", "Zakažite termin", "kontakt", tag="Rezervacije")}
</main>
{footer()}
{SCRIPTS}'''
    write("o-nama.html", html)

    # ============================================================= REZERVACIJE
    FAQ = [
        ("Da li moram da znam koju frizuru želim?", "Ne morate. Svako šišanje počinje razgovorom o tome kako volite da nosite kosu i bradu, pa zajedno odlučimo."),
        ("Koliko traje termin?", 'Zavisi od usluge. Klasično šišanje i fade traju 30 do 45 minuta, a Pasha VIP Facial Grooming tretman 90 do 120 minuta. Trajanje svake usluge piše na stranici <a href="usluge.html">Usluge</a>.'),
        ("Kako mogu da platim?", "Za sada plaćanje u salonu primamo samo u gotovini."),
        ("Šta ako ne mogu da dođem?", f'Javite nam se što pre na <a href="{b.wa()}" target="_blank" rel="noopener">WhatsApp</a> ili telefonom, pa ćemo zajedno naći novi termin.'),
    ]
    faq_html = "".join(f'''<div class="qa" data-qa data-reveal style="--d:{i*0.05:.2f}s">
          <button class="qa__btn" type="button" aria-expanded="false" aria-controls="qa-{i}"><span class="qa__q">{q}</span><span class="qa__ico" aria-hidden="true"></span></button>
          <div class="qa__panel" id="qa-{i}" role="region"><div class="qa__inner"><p class="qa__a">{a}</p></div></div>
        </div>''' for i, (q, a) in enumerate(FAQ))

    html = head("Zakažite termin | Paša Berber, Voždovac",
                "Zakažite šišanje, brijanje ili Pasha VIP Facial Grooming tretman u salonu Paša Berber. Izaberite uslugu, dan i doba dana, a mi vas zovemo da potvrdimo tačan termin.",
                SITE + "rezervacije.html")
    html += f'''<body>
{SPRITE}
{nav("rezervacije")}
<main>
  {phero("Rezervacije", "Izaberite uslugu i vreme, a poruka za WhatsApp se sastavi sama. Pošaljete je jednim dodirom.", "Rezervacije")}

  <section class="section bg-light book" id="forma">
    <div class="wrap book__grid">
      <div class="book__info" data-reveal>
        <h2 class="book__title">Zakažite <span class="book__script">svoj termin.</span></h2>
        <p class="book__lead">Izaberite uslugu, dan i doba dana. Poruku šaljete na WhatsApp, a mi odgovaramo i potvrđujemo tačan termin.</p>
        <ol class="book__steps">
          <li><span>01</span>Izaberite uslugu</li>
          <li><span>02</span>Recite nam kada vam odgovara</li>
          <li><span>03</span>Pošaljite poruku na WhatsApp</li>
        </ol>
        <div class="hours">{hours_rows}</div>
        <div class="book__alt">
          <a href="{b.wa()}" target="_blank" rel="noopener">{ic("whatsapp")}Pišite na WhatsApp</a>
          <a href="tel:{PHONE_TEL}">{ic("phone2")}{PHONE_TXT}</a>
          <a href="{IG}" target="_blank" rel="noopener">{ic("instagram")}@pashaberberin</a>
          <span>{ic("money")}Plaćanje: za sada samo gotovina</span>
        </div>
      </div>
      <div class="book__card" data-reveal style="--d:.08s">{b.wizard()}</div>
    </div>
  </section>

  <section class="section bg-light faqs">
    <div class="wrap faqs__wrap">
      <p class="faqs__label"><span>(01)</span>Pre nego što dođete</p>
      <div class="faqs__list">{faq_html}
      </div>
    </div>
  </section>
</main>
{footer()}
{SCRIPTS}'''
    write("rezervacije.html", html)

    # ================================================================= KONTAKT
    MAP_EMBED = "https://www.google.com/maps/embed?origin=mfe&amp;pb=!1m3!2m1!1sVojvode+Stepe+232,+Beograd!6i16"
    hours_spans = "".join(f"<span>{h}</span>" for h in HOURS)
    html = head("Kontakt | Paša Berber, Vojvode Stepe 232",
                "Kontakt salona Paša Berber: Vojvode Stepe 232, Voždovac, Beograd. Telefon, Instagram, radno vreme i mapa. Javite nam se ili odmah zakažite svoj termin.",
                SITE + "kontakt.html")
    html += f'''<body>
{SPRITE}
{nav("kontakt")}
<main>
  {phero("Kontakt", "Vojvode Stepe 232, Voždovac, Beograd.", "Kontakt")}

  <section class="cstrip">
    <div class="wrap cstrip__grid">
      <div class="cstrip__col" data-reveal>
        {ic("pin")}
        <h2 class="h3">Lokacija</h2>
        <p>Vojvode Stepe 232<br>Voždovac, Beograd</p>
        <a class="link-arrow" href="{MAPS}" target="_blank" rel="noopener">Pogledaj na mapi{ic("caret")}</a>
      </div>
      <div class="cstrip__col" data-reveal style="--d:.08s">
        {ic("phone")}
        <h2 class="h3">Kontakt</h2>
        <p><a href="{b.wa()}" target="_blank" rel="noopener">Pišite na WhatsApp</a><br><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a><br><a href="{EMAIL_HREF}">{EMAIL}</a></p>
      </div>
      <div class="cstrip__col" data-reveal style="--d:.16s">
        {ic("clock")}
        <h2 class="h3">Radno vreme</h2>
        <p class="cstrip__hours">{hours_spans}</p>
      </div>
    </div>
    <div class="cstrip__follow" data-reveal>
      <p class="h4">Pratite nas</p>
      <div class="socials">
        <a class="social" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{ic("instagram")}</a>
        <a class="social" href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{ic("tiktok")}</a>
      </div>
      <p class="cstrip__pay">{ic("money")}Plaćanje u salonu: za sada samo gotovina</p>
    </div>
  </section>

  <section class="mapsec" id="poruka">
    <div class="sec-head sec-head--center" data-reveal>
      <div class="sec-head__title"><p class="tag">Pišite nam</p><h2 class="h2">Pošaljite nam poruku</h2></div>
      <p class="sec-head__text">Imate pitanje o usluzi, ceni ili terminu? Napišite poruku i pošaljite je na WhatsApp.</p>
    </div>
    <div class="msg__card" data-reveal>
      <form class="msg" data-msgform data-wa="{b.WA_NUMBER}" novalidate>
        <p class="h3 msg__title">Recite nam šta vas zanima</p>
        <div class="fields msg__fields">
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
          <label class="field msg__wide" data-required>
            <span class="field__label">Poruka</span>
            <textarea name="poruka" rows="4" placeholder="Npr. koliko traje kraljevsko šišanje?"></textarea>
            <span class="field__err">Napišite poruku.</span>
          </label>
        </div>
        <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button type="submit" class="msg__send">{ic("whatsapp", "icon icon--wa")}<span data-msg-label>Pošalji na WhatsApp</span>{ic("caret")}</button>
        <p class="msg__error" role="alert"></p>
        <div class="msg__done" role="status" aria-live="polite">
          <div class="wizard__done-ico">{ic("check")}</div>
          <p class="h3">Poruka je spremna u WhatsApp-u</p>
          <p>Pošaljite je i javićemo vam se uskoro. <a href="#" data-wa-again>Otvori WhatsApp ponovo</a></p>
        </div>
      </form>
    </div>
  </section>

  <section class="kmap">
    <div class="kmap__info" data-reveal>
      <p class="tag">Kako do nas</p>
      <h2 class="h2">Vojvode Stepe 232</h2>
      <p>Salon je na Voždovcu. Pre dolaska zakažite termin, da vas stolica čeka.</p>
      <div class="kmap__actions">
        {b.wa_btn(cls="btn btn--solid")}
        <a class="link-arrow" href="{MAPS}" target="_blank" rel="noopener">Otvori u Google mapama{ic("caret")}</a>
      </div>
    </div>
    <div class="kmap__map" data-reveal>
      <iframe src="{MAP_EMBED}" title="Mapa: Paša Berber, Vojvode Stepe 232, Beograd" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </section>
</main>
{footer()}
{SCRIPTS}'''
    write("kontakt.html", html)


def write_pattern(b):
    """Dark hero pattern (inspo: scattered barber tools). Built from the inspo-exact
    Phosphor scissors path plus the 4-point star, at very low opacity."""
    sc = b.ICONS["scissors"]
    tile = f'''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="260" viewBox="0 0 260 260">
<g fill="#f6f2ea" fill-opacity="0.06">
<g transform="translate(24 30) rotate(-18 28 28) scale(0.22)">{sc}</g>
<g transform="translate(150 150) rotate(32 24 24) scale(0.19)">{sc}</g>
<g transform="translate(170 36) scale(0.2)"><path d="M 45 0 L 57.154 32.846 L 90 45 L 57.154 57.154 L 45 90 L 32.846 57.154 L 0 45 L 32.846 32.846 Z"/></g>
<g transform="translate(48 180) scale(0.14)"><path d="M 45 0 L 57.154 32.846 L 90 45 L 57.154 57.154 L 45 90 L 32.846 57.154 L 0 45 L 32.846 32.846 Z"/></g>
</g></svg>'''
    open(os.path.join(b.OUT, "images", "web", "pattern.svg"), "w", encoding="utf-8").write(tile)



# ==========================================================================
# TV PRICE LIST (cenovnik.html)
# For the TV in the salon (a computer or phone connected to it): the same
# price menu as on Usluge, same design, laid out so the WHOLE menu fits on one
# screen (.menu.is-fit in styles.css + the fit script in main.js).
# Extra for the TV: full screen on click / F key, screen kept awake, cursor
# hidden when idle, new prices swapped in by themselves.
# ==========================================================================
def build_tv(b, cats_html):
    sprite = b.SPRITE.split('\n<div class="loader"')[0]
    html = b.head("Cenovnik | Paša Berber",
                  "Cenovnik salona Paša Berber na jednom ekranu, za prikaz na TV-u u salonu.",
                  b.SITE + "usluge.html", '<meta name="robots" content="noindex">\n<meta name="mobile-web-app-capable" content="yes">\n'
                  '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n')
    html = html.replace('<html lang="sr-Latn" class="no-js">', '<html lang="sr-Latn" class="no-js tv-page">')
    html += f'''<body>
{sprite}
<main>
  <section class="section bg-light menu is-fit" id="cenovnik" data-menu-fit="always">
    <div class="wrap menu__wrap">
      <div class="menu__cats">{cats_html}
      </div>
    </div>
  </section>
</main>
<button class="tv-hint" id="tv-hint" type="button">Klikni bilo gde ili pritisni <b>F</b> za prikaz preko celog ekrana</button>
<script src="main.js" defer></script>
<script>
(function () {{
  var d = document, el = d.documentElement, hint = d.getElementById('tv-hint');
  el.classList.remove('is-loading');
  var canFs = !!(el.requestFullscreen || el.webkitRequestFullscreen);
  function isFs() {{ return !!(d.fullscreenElement || d.webkitFullscreenElement); }}
  function goFs() {{
    if (isFs()) return;
    try {{ var r = el.requestFullscreen ? el.requestFullscreen() : el.webkitRequestFullscreen(); if (r && r.catch) r.catch(function () {{}}); }} catch (e) {{}}
  }}
  function toggleFs() {{
    if (!isFs()) return goFs();
    try {{ d.exitFullscreen ? d.exitFullscreen() : d.webkitExitFullscreen(); }} catch (e) {{}}
  }}
  function syncHint() {{ hint.classList.toggle('is-hidden', !canFs || isFs()); }}
  if (!canFs) hint.textContent = 'Za ceo ekran: Podeli → Dodaj na početni ekran, pa otvori odatle';
  // on the TV the rows are not links: a click anywhere means "full screen"
  d.addEventListener('click', function (e) {{ e.preventDefault(); goFs(); keepAwake(); }}, true);
  d.addEventListener('keydown', function (e) {{ if (e.key === 'f' || e.key === 'F') toggleFs(); }});
  d.addEventListener('fullscreenchange', syncHint);
  d.addEventListener('webkitfullscreenchange', syncHint);
  var hintT = setTimeout(function () {{ hint.classList.add('is-hidden'); }}, 15000);

  // hide the mouse cursor when it is not moving
  var idleT;
  function wake() {{
    d.body.classList.remove('is-idle'); clearTimeout(idleT);
    idleT = setTimeout(function () {{ d.body.classList.add('is-idle'); }}, 3000);
    if (canFs && !isFs()) {{ hint.classList.remove('is-hidden'); clearTimeout(hintT); hintT = setTimeout(function () {{ hint.classList.add('is-hidden'); }}, 8000); }}
  }}
  d.addEventListener('mousemove', wake); wake();

  // keep the screen awake (laptop / phone would otherwise dim and lock)
  function keepAwake() {{
    if (!('wakeLock' in navigator) || d.visibilityState !== 'visible') return;
    navigator.wakeLock.request('screen').catch(function () {{}});
  }}
  keepAwake();
  d.addEventListener('visibilitychange', keepAwake);

  // the TV stays on all day: every 15 min fetch the page again and, if the prices
  // changed, swap them in place (no reload, so full screen stays on)
  setInterval(function () {{
    fetch(location.href.split('#')[0], {{ cache: 'no-store' }}).then(function (r) {{ return r.ok ? r.text() : null; }}).then(function (t) {{
      if (!t) return;
      var fresh = new DOMParser().parseFromString(t, 'text/html').querySelector('.menu__cats');
      var cur = d.querySelector('.menu__cats');
      if (fresh && fresh.innerHTML !== cur.innerHTML) {{ cur.innerHTML = fresh.innerHTML; window.dispatchEvent(new Event('resize')); }}
    }}).catch(function () {{}});
  }}, 15 * 60 * 1000);
}})();
</script>
</body>
</html>
'''
    open(os.path.join(b.OUT, "cenovnik.html"), "w", encoding="utf-8").write(html)
