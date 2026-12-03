/* ==========================================================================
   Paša Berber | main.js
   Smooth scroll (Lenis), nav, scroll reveals, scroll scenes, accordion,
   slideshow, stats count-up, footer fit-text, multi-step booking wizard.
   ========================================================================== */

// Paste the Apps Script URL here after running Skill 03
const ENDPOINT = 'https://script.google.com/macros/s/AKfycbyCBlWBzBPZYtuCZNhUgm-govmeBghD4LXpuIXE0tiLgN5IHQl9mAGJ_FzymD4jbuKr/exec';

(function () {
  'use strict';

  const doc = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const NAV_OFFSET = 66;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const easeOut = (t) => 1 - Math.pow(1 - t, 3);
  const easeInOut = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

  /* ---------- Year ---------- */
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  /* ---------- Smooth scroll (Lenis, same library the inspo uses) ---------- */
  let lenis = null;
  if (window.Lenis && !reduceMotion) {
    lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true, wheelMultiplier: 1, touchMultiplier: 1.2 });
    const raf = (time) => { lenis.raf(time); requestAnimationFrame(raf); };
    requestAnimationFrame(raf);
    window.__lenis = lenis;
  }

  function scrollToTarget(target, immediate) {
    const y = target === 0 ? 0 : target;
    if (lenis) {
      lenis.scrollTo(y, { offset: y === 0 ? 0 : -NAV_OFFSET, duration: immediate ? 0 : 1.4, immediate: !!immediate,
        easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)) });
    } else {
      const top = y === 0 ? 0 : y.getBoundingClientRect().top + window.scrollY - NAV_OFFSET;
      window.scrollTo({ top, behavior: immediate || reduceMotion ? 'auto' : 'smooth' });
    }
  }

  // Same-page anchor links
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href*="#"]');
    if (!a) return;
    const url = new URL(a.getAttribute('href'), window.location.href);
    const samePage = url.pathname.replace(/index\.html$/, '') === window.location.pathname.replace(/index\.html$/, '');
    if (!samePage || !url.hash) return;
    const id = url.hash.slice(1);
    const target = id === 'top' ? 0 : document.getElementById(id);
    if (target === null) return;
    e.preventDefault();
    closeMenu();
    scrollToTarget(target);
    history.replaceState(null, '', url.hash);
  });

  // Arriving with a hash (e.g. contact.html -> index.html#cenovnik)
  window.addEventListener('load', () => {
    if (window.location.hash.length > 1) {
      const t = document.getElementById(window.location.hash.slice(1));
      if (t) setTimeout(() => scrollToTarget(t, true), 60);
    }
  });

  /* ---------- Nav ---------- */
  const nav = document.getElementById('nav');
  const burger = nav && nav.querySelector('.menu-btn');
  const kPanel = nav && nav.querySelector('.kmenu__panel');
  function closeMenu() {
    if (!nav || !nav.classList.contains('is-open')) return;
    nav.classList.remove('is-open');
    burger.setAttribute('aria-expanded', 'false');
    burger.setAttribute('aria-label', 'Otvori meni');
    if (kPanel) delete kPanel.dataset.shape;
    if (lenis) lenis.start();
    document.body.style.overflow = '';
  }
  function openMenu() {
    nav.classList.add('is-open');
    burger.setAttribute('aria-expanded', 'true');
    burger.setAttribute('aria-label', 'Zatvori meni');
    if (lenis) lenis.stop();
    document.body.style.overflow = 'hidden';
  }
  if (burger) {
    burger.addEventListener('click', () => (nav.classList.contains('is-open') ? closeMenu() : openMenu()));
    nav.querySelectorAll('.kmenu a, [data-menu-close]').forEach((a) => a.addEventListener('click', closeMenu));
    // Ambient shape per item (hover on mouse, touch-start on phones)
    nav.querySelectorAll('.kmenu__item[data-shape]').forEach((item) => {
      const show = () => { kPanel.dataset.shape = item.dataset.shape; };
      item.addEventListener('pointerenter', show);
      item.addEventListener('touchstart', show, { passive: true });
      item.addEventListener('focusin', show);
      item.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') delete kPanel.dataset.shape; });
    });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMenu(); });
    window.addEventListener('resize', () => { if (window.innerWidth >= 1200) closeMenu(); });
  }

  // Nav highlights only the current page (set in the HTML); no scroll spy.

  /* ---------- Page loader (honeycomb) + load-in ---------- */
  const loader = document.querySelector('.loader');
  const loaderStart = performance.now();
  const MIN_LOADER_MS = 700; // long enough to see one honeycomb pulse, short enough not to annoy
  let loaderDone = false;
  function hideLoader() {
    if (loaderDone) return;
    loaderDone = true;
    if (loader) loader.classList.add('is-hidden');
    doc.classList.remove('is-loading');
    if (lenis) lenis.start();
    setTimeout(() => doc.classList.add('is-loaded'), 150); // hero reveal starts as the loader fades
    if (loader) setTimeout(() => loader.remove(), 900);
  }
  if (loader) {
    if (lenis) lenis.stop();
    const finish = () => setTimeout(hideLoader, Math.max(0, MIN_LOADER_MS - (performance.now() - loaderStart)));
    if (document.readyState === 'complete') finish(); else window.addEventListener('load', finish);
    setTimeout(hideLoader, 4000); // safety net if a resource hangs
  } else {
    requestAnimationFrame(() => requestAnimationFrame(() => doc.classList.add('is-loaded')));
  }

  /* ---------- Reveal on scroll ---------- */

  const revealEls = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-in'));
  }

  /* ---------- Scroll-driven scenes ---------- */
  const parallaxEls = [...document.querySelectorAll('[data-parallax]')];
  const fixedBgs = [...document.querySelectorAll('[data-fixed-bg]')];
  const quote = document.querySelector('[data-quote]');
  const quoteText = quote && quote.querySelector('.quote__text');
  const quoteGraphic = quote && quote.querySelector('.quote__graphic');
  const quoteShape = quote && quote.querySelector('.quote__shape');
  const tick = document.querySelector('[data-tick]');
  const tickImg = tick && tick.querySelector('.tick__img');
  const tickBand = tick && tick.querySelector('.tick__band');
  const FIXED_K = 0.85; // 1 = fully fixed background, 0 = scrolls with page

  function sizeFixedBgs() {
    const vh = window.innerHeight;
    fixedBgs.forEach((img) => {
      const frame = img.closest('.about__frame') || img.parentElement;
      const H = frame.offsetHeight;
      img.style.top = -(FIXED_K * H) + 'px';
      img.style.height = H + FIXED_K * (H + vh) + 'px';
    });
  }

  let ticking = false;
  function updateScenes() {
    ticking = false;
    const vh = window.innerHeight;

    parallaxEls.forEach((el) => {
      const host = el.parentElement;
      const r = host.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      const speed = parseFloat(el.dataset.parallax) || 0.3;
      el.style.transform = `translate3d(0, ${Math.max(0, -r.top) * speed}px, 0)`;
    });

    fixedBgs.forEach((img) => {
      const frame = img.closest('.about__frame') || img.parentElement;
      const r = frame.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh + 50) return;
      img.style.transform = `translate3d(0, ${-r.top * FIXED_K}px, 0)`;
    });

    if (quote && quote.offsetParent !== null) {
      const r = quote.getBoundingClientRect();
      if (r.bottom > 0 && r.top < vh) {
        const p = clamp(-r.top / (r.height - vh));
        // text: scale 0.77 -> 1, skew -9deg -> 0 ; arch: dot -> 85% wide, rises above the top
        quoteText.style.transform = `scale(${0.77 + 0.23 * easeOut(p)}) skewX(${-9 * (1 - clamp(p / 0.9))}deg)`;
        quoteShape.style.width = `${(0.01 + 0.84 * p) * window.innerWidth}px`;
        quoteShape.style.height = `${Math.min(1.15, 0.02 + 3 * p) * vh}px`;
      }
    }

    if (tick && tick.offsetParent !== null) {
      const r = tick.getBoundingClientRect();
      if (r.bottom > 0 && r.top < vh) {
        const e = easeOut(clamp(1 - r.top / vh));
        tickImg.style.transform = `perspective(1200px) scale(${0.6 + 0.4 * e}) rotateY(${27 * (1 - e)}deg)`;
        tickBand.style.transform = `perspective(1200px) scale(${0.7 + 0.3 * e}) rotateY(${27 * (1 - e)}deg)`;
      }
    }
  }
  function requestScenes() { if (!ticking) { ticking = true; requestAnimationFrame(updateScenes); } }

  if (!reduceMotion) {
    sizeFixedBgs();
    updateScenes();
    if (lenis) lenis.on('scroll', requestScenes);
    window.addEventListener('scroll', requestScenes, { passive: true });
    window.addEventListener('resize', () => { sizeFixedBgs(); requestScenes(); });
    window.addEventListener('load', () => { sizeFixedBgs(); requestScenes(); });
  } else {
    if (quoteText) { quoteText.style.transform = 'none'; quoteShape.style.width = '85vw'; quoteShape.style.height = '115vh'; }
    if (tickImg) { tickImg.style.transform = 'none'; tickBand.style.transform = 'none'; }
  }

  /* ---------- Walking text (Forma inspo) ----------
     Progress runs from the block's top entering the viewport (0) to its bottom leaving (1).
     Bars slide off one line at a time over 0–0.5, the paragraph rises in over 0.5–0.62,
     the button over 0.62–0.74 (keyframes taken from the inspo's Webflow interaction). */
  const walk = document.querySelector('[data-walk]');
  if (walk) {
    const textBox = walk.querySelector('.walk__text');
    const lead = walk.querySelector('.walk__lead');
    const sub = walk.querySelector('.walk__sub');
    const wbtn = walk.querySelector('.walk__btn');
    let bars = []; let target = 0; let cur = 0; let running = false;

    if (reduceMotion) {
      doc.classList.add('walk-static');
    } else {
      const buildBars = () => {
        bars.forEach((b) => b.remove());
        const lh = parseFloat(getComputedStyle(lead).lineHeight) || 1;
        const n = Math.max(1, Math.round(lead.offsetHeight / lh));
        bars = [];
        for (let k = 0; k < n; k++) {
          const b = document.createElement('div');
          b.className = 'walk__bar';
          b.style.top = (k * 100) / n + '%';
          b.style.height = 100 / n + 0.2 + '%';
          textBox.appendChild(b);
          bars.push(b);
        }
        render(cur);
      };
      const render = (p) => {
        const n = bars.length; const seg = 0.5 / n;
        bars.forEach((b, k) => { b.style.transform = `translate3d(${clamp((p - k * seg) / seg) * 100}%, 0, 0)`; });
        const t2 = clamp((p - 0.5) / 0.12); const t3 = clamp((p - 0.62) / 0.12);
        sub.style.opacity = t2; sub.style.transform = `translate3d(0, ${(1 - t2) * 100}%, 0)`;
        wbtn.style.opacity = t3; wbtn.style.transform = `translate3d(0, ${(1 - t3) * 100}%, 0)`;
      };
      const measure = () => {
        const r = walk.getBoundingClientRect(); const vh = window.innerHeight;
        target = clamp((vh - r.top) / (r.height + vh));
      };
      const loop = () => {
        // light smoothing on top of Lenis (inspo uses smoothing: 90)
        cur += (target - cur) * 0.18;
        if (Math.abs(target - cur) < 0.0005) cur = target;
        render(cur);
        if (cur !== target) requestAnimationFrame(loop); else running = false;
      };
      const onScroll = () => { measure(); if (!running) { running = true; requestAnimationFrame(loop); } };
      buildBars();
      measure(); cur = target; render(cur);
      if (lenis) lenis.on('scroll', onScroll);
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', () => { buildBars(); onScroll(); });
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { buildBars(); onScroll(); });
    }
  }

  /* ---------- Stopwatch ritual (Taper inspo) ----------
     Progress = how far through the sticky phase we are (0..1).
     Hand rotates 0..360deg, gold ring fills, steps switch at equal fifths. */
  const sw = document.querySelector('[data-sw]');
  if (sw) {
    const hand = sw.querySelector('.sw__hand');
    const arc = sw.querySelector('.sw__arc');
    const dots = [...sw.querySelectorAll('.sw__dot')];
    const imgs = [...sw.querySelectorAll('.sw__img')];
    const steps = [...sw.querySelectorAll('.sw__step')];
    const count = sw.querySelector('[data-sw-count]');
    const CIRC = 2 * Math.PI * 164;
    const n = steps.length;
    let active = -1; let target = 0; let cur = 0; let swRunning = false;

    const setStep = (k) => {
      if (k === active) return;
      active = k;
      imgs.forEach((im, i) => im.classList.toggle('is-active', i === k));
      steps.forEach((s, i) => s.classList.toggle('is-active', i === k));
      count.textContent = String(k + 1).padStart(2, '0');
    };
    const draw = (p) => {
      hand.style.transform = `rotate(${p * 360}deg)`;
      arc.style.strokeDasharray = `${p * CIRC} 99999`;
      dots.forEach((d, i) => d.classList.toggle('is-on', p >= i / n - 0.001));
      setStep(Math.min(n - 1, Math.floor(p * n)));
    };
    const measureSw = () => {
      const r = sw.getBoundingClientRect(); const span = r.height - window.innerHeight;
      target = clamp(-r.top / (span > 0 ? span : 1));
    };
    const swLoop = () => {
      cur += (target - cur) * (reduceMotion ? 1 : 0.2);
      if (Math.abs(target - cur) < 0.0005) cur = target;
      draw(cur);
      if (cur !== target) requestAnimationFrame(swLoop); else swRunning = false;
    };
    const onSwScroll = () => { measureSw(); if (!swRunning) { swRunning = true; requestAnimationFrame(swLoop); } };
    measureSw(); cur = target; draw(cur);
    if (lenis) lenis.on('scroll', onSwScroll);
    window.addEventListener('scroll', onSwScroll, { passive: true });
    window.addEventListener('resize', onSwScroll);
  }

  /* ---------- Usluge: sticky category nav follows the scroll ---------- */
  const menuCats = [...document.querySelectorAll('[data-menu-cat]')];
  if (menuCats.length && 'IntersectionObserver' in window) {
    const menuLinks = [...document.querySelectorAll('[data-menu-link]')];
    const mio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        menuLinks.forEach((l) => l.classList.toggle('is-active', l.dataset.menuLink === en.target.id));
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    menuCats.forEach((c) => mio.observe(c));
  }

  /* ---------- Price menu fits ONE screen (TV in the salon) ----------
     Wide landscape screens (a computer on the TV) and cenovnik.html: 2x2 layout
     (.is-fit, styles.css), then zoom the block so the whole menu is visible
     without scrolling, also bigger on a large TV. */
  const fitMenu = document.querySelector('[data-menu-fit]');
  if (fitMenu) {
    const always = fitMenu.getAttribute('data-menu-fit') === 'always';
    const mq = window.matchMedia('(min-width: 1100px) and (orientation: landscape)');
    const wrap = fitMenu.querySelector('.menu__wrap');
    const fitIt = () => {
      const on = always || mq.matches;
      fitMenu.classList.toggle('is-fit', on);
      wrap.style.zoom = '';
      if (!on) return;
      const cs = getComputedStyle(fitMenu);
      const navH = always ? 0 : NAV_OFFSET;
      const availH = window.innerHeight - navH - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      // the layout reflows with the zoom, so search for the largest zoom that still fits
      const lines = wrap.querySelectorAll('.mrow__line');
      const fits = (z) => {
        wrap.style.zoom = String(z);
        if (wrap.getBoundingClientRect().height > availH) return false;
        for (const l of lines) if (l.scrollWidth > l.clientWidth + 1) return false; // a name would not fit on its line
        return true;
      };
      let lo = 0.3, hi = always ? 3 : 1.6;
      if (fits(hi)) lo = hi;
      else for (let i = 0; i < 10; i++) { const mid = (lo + hi) / 2; if (fits(mid)) lo = mid; else hi = mid; }
      wrap.style.zoom = String(Math.floor(lo * 1000) / 1000);
      if (lenis) lenis.resize();
    };
    fitIt();
    window.addEventListener('resize', fitIt);
    window.addEventListener('load', fitIt);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitIt);
    document.querySelectorAll('.menu__media img').forEach((img) => img.addEventListener('load', fitIt));
  }

  /* ---------- In-view videos (sub-pages): play only while on screen ----------
     Safety net: if a clip stalls, ends or gets paused by the browser while it is
     visible, it is restarted, so it never freezes mid-loop. */
  const inviewVids = [...document.querySelectorAll('video[data-inview]')];
  if (inviewVids.length && !reduceMotion && 'IntersectionObserver' in window) {
    const visible = new WeakSet();
    const kick = (v) => { if (!visible.has(v) || document.hidden) return; const pr = v.play(); if (pr && pr.catch) pr.catch(() => {}); };
    inviewVids.forEach((v) => {
      v.muted = true; v.playsInline = true;
      v.addEventListener('ended', () => { v.currentTime = 0; kick(v); });
      v.addEventListener('pause', () => { if (visible.has(v)) setTimeout(() => kick(v), 250); });
      v.addEventListener('stalled', () => setTimeout(() => kick(v), 600));
      v.addEventListener('waiting', () => setTimeout(() => kick(v), 1200));
    });
    const vio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        const v = en.target;
        if (en.isIntersecting) { visible.add(v); if (v.preload !== 'auto') v.preload = 'auto'; kick(v); }
        else { visible.delete(v); v.pause(); }
      });
    }, { threshold: 0.15 });
    inviewVids.forEach((v) => vio.observe(v));
    document.addEventListener('visibilitychange', () => { if (!document.hidden) inviewVids.forEach(kick); });
  }

  /* ---------- Stats count-up ---------- */
  const counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const cio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target; const end = parseInt(el.dataset.count, 10); const t0 = performance.now(); const dur = 1600;
        const step = (now) => {
          const k = easeOut(clamp((now - t0) / dur));
          el.textContent = Math.round(end * k).toLocaleString('de-DE'); // 1900 -> 1.900
          if (k < 1) requestAnimationFrame(step);
        };
        el.textContent = '0';
        requestAnimationFrame(step);
        cio.unobserve(el);
      });
    }, { threshold: 0.5 });
    counters.forEach((c) => cio.observe(c));
  }

  /* ---------- Accordion ---------- */
  document.querySelectorAll('[data-acc]').forEach((acc) => {
    const items = [...acc.querySelectorAll('.acc__item')];
    const setVideo = (item, play) => {
      const v = item.querySelector('video');
      if (!v) return;
      if (play) { v.preload = 'auto'; const pr = v.play(); if (pr && pr.catch) pr.catch(() => {}); } else { v.pause(); }
    };
    items.forEach((item) => {
      const btn = item.querySelector('.acc__btn');
      btn.addEventListener('click', () => {
        const willOpen = !item.classList.contains('is-open');
        items.forEach((other) => {
          other.classList.remove('is-open');
          other.querySelector('.acc__btn').setAttribute('aria-expanded', 'false');
          setVideo(other, false);
        });
        if (willOpen) { item.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); setVideo(item, true); }
        if (lenis) setTimeout(() => lenis.resize(), 650);
      });
    });
    // play the first item's video once the accordion is on screen
    if ('IntersectionObserver' in window) {
      const vio = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          const open = acc.querySelector('.acc__item.is-open');
          if (open) setVideo(open, en.isIntersecting);
        });
      }, { threshold: 0.25 });
      vio.observe(acc);
    }
  });

  /* ---------- Slideshow ---------- */
  document.querySelectorAll('[data-slides]').forEach((root) => {
    const track = root.querySelector('.slides__track');
    const slides = [...root.querySelectorAll('.slide')];
    const dots = [...root.querySelectorAll('.slides__dot')];
    let i = 0; let timer = null; let inView = false; const DELAY = 7000; const FIRST = 9000;
    const go = (n) => {
      i = (n + slides.length) % slides.length;
      track.style.transform = `translate3d(${-i * 100}%, 0, 0)`;
      dots.forEach((d, k) => d.classList.toggle('is-active', k === i));
      slides.forEach((s, k) => s.setAttribute('aria-hidden', k === i ? 'false' : 'true'));
    };
    // Autoplay only while on screen; every (re)start waits a full delay before the next slide
    const play = (first = DELAY) => {
      stop(); if (reduceMotion || !inView) return;
      const tick = () => { go(i + 1); timer = setTimeout(tick, DELAY); };
      timer = setTimeout(tick, first);
    };
    const stop = () => { if (timer) clearTimeout(timer); timer = null; };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([en]) => { inView = en.isIntersecting; if (inView) play(FIRST); else stop(); }, { threshold: 0.5 }).observe(root);
    } else { inView = true; }
    // Arriving from "Pogledaj VIP ritual" (or any #vip link): start on the VIP slide and hold it
    const section = root.closest('[id]');
    if (section) document.addEventListener('click', (e) => {
      const a = e.target.closest(`a[href$="#${section.id}"]`);
      if (a) { go(0); play(FIRST); }
    });
    if (section && window.location.hash === `#${section.id}`) go(0);
    dots.forEach((d, k) => d.addEventListener('click', () => { go(k); play(); }));
    root.addEventListener('mouseenter', stop);
    root.addEventListener('mouseleave', () => play());
    document.addEventListener('visibilitychange', () => (document.hidden ? stop() : play()));

    // swipe / drag
    let x0 = null; let y0 = null; let dx = 0; let dragging = false;
    root.addEventListener('pointerdown', (e) => {
      if (e.target.closest('a, button')) return;
      x0 = e.clientX; y0 = e.clientY; dx = 0; dragging = false; stop();
    });
    root.addEventListener('pointermove', (e) => {
      if (x0 === null) return;
      dx = e.clientX - x0;
      if (!dragging && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(e.clientY - y0)) {
        dragging = true; track.style.transition = 'none';
      }
      if (dragging) track.style.transform = `translate3d(calc(${-i * 100}% + ${dx}px), 0, 0)`;
    });
    const end = () => {
      if (x0 === null) return;
      track.style.transition = '';
      if (dragging && Math.abs(dx) > 50) go(i + (dx < 0 ? 1 : -1)); else go(i);
      x0 = null; dragging = false; play();
    };
    root.addEventListener('pointerup', end);
    root.addEventListener('pointercancel', end);
    root.addEventListener('pointerleave', end);
    go(0);
  });

  /* ---------- Service card tab: store natural width so hover can animate it to 100% ---------- */
  const svcTitles = document.querySelectorAll('.svc__title');
  function measureTabs() {
    svcTitles.forEach((t) => {
      const label = t.querySelector('.h4');
      if (label) t.style.setProperty('--tw', label.offsetWidth + 60 + 'px'); // 20px left + 40px right padding (inspo)
    });
  }
  if (svcTitles.length) {
    measureTabs();
    window.addEventListener('resize', measureTabs);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measureTabs);
  }

  /* ---------- Footer fit-text ---------- */
  const fitEls = document.querySelectorAll('[data-fit]');
  function fit() {
    fitEls.forEach((el) => {
      const box = el.parentElement.clientWidth;
      el.style.fontSize = '100px';
      const w = el.scrollWidth;
      if (w) el.style.fontSize = Math.floor((100 * box) / w * 0.995) + 'px';
    });
  }
  if (fitEls.length) {
    fit();
    window.addEventListener('resize', fit);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { fit(); sizeFixedBgs(); if (lenis) lenis.resize(); });
  }

  /* ---------- FAQ (Rezervacije): smooth open/close, keeps smooth scroll in sync ---------- */
  document.querySelectorAll('[data-qa]').forEach((item) => {
    const btn = item.querySelector('.qa__btn');
    btn.addEventListener('click', () => {
      const open = !item.classList.contains('is-open');
      item.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (lenis) setTimeout(() => lenis.resize(), 600);
    });
  });

  /* ---------- Form backend (Skill 03): Google Apps Script, GET with URL params ---------- */
  // Apps Script 302-redirects POSTs and drops the body, so the data goes in the query string.
  // no-cors: the browser cannot read the reply, so this never blocks or fails the WhatsApp flow.
  function sendToSheet(form, kind) {
    if (!ENDPOINT) return;
    const data = new URLSearchParams(new FormData(form));
    data.delete('website');
    data.set('kind', kind);
    data.set('stranica', document.title);
    data.set('vreme_slanja', new Date().toISOString());
    fetch(`${ENDPOINT}?${data.toString()}`, { method: 'GET', mode: 'no-cors', keepalive: true }).catch(() => {});
  }

  /* ---------- Kontakt: message form ---------- */
  document.querySelectorAll('[data-msgform]').forEach((form) => {
    const fields = [...form.querySelectorAll('.field')];
    const btn = form.querySelector('.msg__send');
    const label = form.querySelector('[data-msg-label]');
    const err = form.querySelector('.msg__error');
    const check = (f) => {
      const el = f.querySelector('input, textarea'); const v = el.value.trim(); let ok = true;
      if (f.hasAttribute('data-required') && !v) ok = false;
      if (ok && v && f.dataset.type === 'tel') ok = v.replace(/\D/g, '').length >= 8;
      if (ok && v && f.dataset.type === 'email') ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
      f.classList.toggle('has-error', !ok); return ok;
    };
    fields.forEach((f) => {
      const el = f.querySelector('input, textarea');
      el.addEventListener('input', () => { if (f.classList.contains('has-error')) check(f); });
      el.addEventListener('blur', () => { if (el.value.trim()) check(f); });
    });
    let lastWa = '';
    const again = form.querySelector('[data-wa-again]');
    if (again) again.addEventListener('click', (e) => { e.preventDefault(); if (lastWa) window.open(lastWa, '_blank', 'noopener'); });
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const res = fields.map(check);
      if (res.includes(false)) { fields[res.indexOf(false)].querySelector('input, textarea').focus({ preventScroll: true }); return; }
      if (form.querySelector('.hp').value) { form.classList.add('is-done'); return; }
      const ime = form.querySelector('[name="ime"]').value.trim();
      const poruka = form.querySelector('[name="poruka"]').value.trim();
      const tel = form.querySelector('[name="telefon"]').value.trim();
      const text = `Zdravo! Poruka sa sajta Paša Berber.

Ime: ${ime}
Telefon: ${tel}
Poruka: ${poruka}`;
      lastWa = `https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(text)}`;
      sendToSheet(form, 'poruka');
      const w = window.open(lastWa, '_blank', 'noopener');
      if (!w) window.location.href = lastWa;
      err.classList.remove('is-on');
      form.classList.add('is-done');
      if (lenis) setTimeout(() => lenis.resize(), 100);
    });
  });

  /* ---------- Blog: topic filter, contents highlight, copy link ---------- */
  const bgrid = document.querySelector('[data-bgrid]');
  if (bgrid) {
    const chips = [...document.querySelectorAll('.chip[data-filter]')];
    chips.forEach((c) => c.addEventListener('click', () => {
      chips.forEach((x) => x.classList.toggle('is-active', x === c));
      const f = c.dataset.filter;
      bgrid.querySelectorAll('.bcard').forEach((card) => { card.hidden = f !== 'all' && card.dataset.topic !== f; });
      if (lenis) setTimeout(() => lenis.resize(), 50);
    }));
  }
  const tocLinks = [...document.querySelectorAll('[data-toc]')];
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const tio = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) tocLinks.forEach((l) => l.classList.toggle('is-active', l.dataset.toc === en.target.id)); });
    }, { rootMargin: '-30% 0px -60% 0px' });
    tocLinks.forEach((l) => { const h = document.getElementById(l.dataset.toc); if (h) tio.observe(h); });
  }
  document.querySelectorAll('[data-copy]').forEach((btn) => btn.addEventListener('click', async () => {
    const label = btn.querySelector('[data-copy-label]');
    try { await navigator.clipboard.writeText(btn.dataset.copy); label.textContent = 'Link je kopiran'; }
    catch (e) { label.textContent = btn.dataset.copy; }
    setTimeout(() => { label.textContent = 'Kopiraj link'; }, 2200);
  }));

  /* ---------- Custom cursor (clipstercuts.webflow.io) ---------- */
  const fineQuery = window.matchMedia('(hover: hover) and (pointer: fine) and (min-width: 992px)');
  if (fineQuery.matches) {
    const cur = document.createElement('div');
    cur.className = 'ccursor is-out';
    cur.setAttribute('aria-hidden', 'true');
    cur.innerHTML = '<div class="ccursor__item"><div class="ccursor__dot"></div><div class="ccursor__ring"></div></div>';
    document.body.appendChild(cur);
    doc.classList.add('has-ccursor');
    const item = cur.firstElementChild;
    const LINKS = 'a, button, [role="button"], label, .choice, .mrow, .price, .svc, .pkg, .crew, .marquee__item, .acc__btn, .qa__btn, .slides__dot, .bcard, .chip, .toc__link, .wa-float, input[type="submit"]';
    const K = reduceMotion ? 1 : 0.22; // follow smoothing
    let tx = -100; let ty = -100; let cx = tx; let cy = ty; let running = false; let seen = false;
    const loop = () => {
      cx += (tx - cx) * K; cy += (ty - cy) * K;
      if (Math.abs(tx - cx) < 0.1 && Math.abs(ty - cy) < 0.1) { cx = tx; cy = ty; }
      item.style.transform = `translate3d(${cx - 5}px, ${cy - 5}px, 0)`;
      if (cx !== tx || cy !== ty) requestAnimationFrame(loop); else running = false;
    };
    window.addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse') return;
      tx = e.clientX; ty = e.clientY;
      if (!seen) { seen = true; cx = tx; cy = ty; }
      cur.classList.remove('is-out');
      if (!running) { running = true; requestAnimationFrame(loop); }
    }, { passive: true });
    document.addEventListener('pointerover', (e) => { doc.classList.toggle('ccursor-link', !!e.target.closest(LINKS)); });
    document.documentElement.addEventListener('mouseleave', () => cur.classList.add('is-out'));
    document.addEventListener('mouseenter', () => cur.classList.remove('is-out'));
    window.addEventListener('blur', () => cur.classList.add('is-out'));
  }

  /* ---------- Booking wizard ---------- */
  document.querySelectorAll('[data-wizard]').forEach(initWizard);

  function initWizard(form) {
    const steps = [...form.querySelectorAll('.wizard__step')];
    const viewport = form.querySelector('.wizard__viewport');
    const back = form.querySelector('.wizard__back');
    const next = form.querySelector('.wizard__next');
    const nextLabel = form.querySelector('[data-next-label]');
    const stepNum = form.querySelector('[data-step-num]');
    const bar = form.querySelector('.wizard__bar i');
    const errBox = form.querySelector('.wizard__error');
    const sum = form.querySelector('[data-wsum]');
    const sumDone = form.querySelector('[data-wsum-done]');
    const totalEl = form.querySelector('[data-wtotal]');
    const groups = [...form.querySelectorAll('.svc-group')];
    const total = steps.length;
    let cur = 0; let advanceTimer = null; let sending = false;

    const hidden = (name) => form.querySelector(`input[type="hidden"][name="${name}"]`);
    const isChoiceStep = (s) => !!s.dataset.field;
    const isMulti = (s) => s.hasAttribute('data-multi');
    const valueOf = (s) => hidden(s.dataset.field).value;
    const selected = (name) => [...form.querySelectorAll(`.choice[data-name="${name}"].is-selected`)];
    const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

    // "1.800 RSD" -> 1800, "30–45 min" -> [30, 45]
    const price = (t) => parseInt(String(t).replace(/\D/g, ''), 10) || 0;
    const dur = (t) => { const n = (String(t).match(/\d+/g) || []).map(Number); return n.length ? [n[0], n[n.length - 1]] : [0, 0]; };
    const rsd = (n) => n.toLocaleString('de-DE') + ' RSD';
    const mins = (a, b) => (a === b ? `${a} min` : `${a}–${b} min`);

    function totals() {
      const svcs = selected('usluge');
      if (!svcs.length) return null;
      let p = 0; let lo = 0; let hi = 0;
      svcs.forEach((s) => { p += price(s.dataset.price); const [a, b] = dur(s.dataset.dur); lo += a; hi += b; });
      return { price: rsd(p), time: mins(lo, hi) };
    }

    function syncHidden(name) { hidden(name).value = selected(name).map((c) => c.dataset.value).join(', '); }

    // Step 2 only shows the services of the chosen categories
    function syncGroups() {
      const cats = selected('kategorija').map((c) => c.dataset.cat);
      groups.forEach((g) => {
        const on = cats.includes(g.dataset.cat);
        g.hidden = !on;
        if (!on) g.querySelectorAll('.choice.is-selected').forEach((c) => setSel(c, false));
      });
      const vip = form.querySelector('.svc-group[data-cat="vip"] .choice');
      if (vip && cats.includes('vip')) setSel(vip, true);
      syncHidden('usluge');
      syncTotals();
    }

    function syncTotals() {
      const t = totals();
      hidden('okvirna_cena').value = t ? t.price : '';
      hidden('okvirno_trajanje').value = t ? t.time : '';
      if (totalEl) {
        totalEl.hidden = !t;
        if (t) totalEl.innerHTML = `<span>Okvirno ukupno</span><strong>${t.price}</strong><em>${t.time}</em>`;
      }
    }

    // "Vaš izbor": everything chosen in the earlier steps, each with a way back
    function summaryRows(upTo) {
      const rows = [];
      const t = totals();
      if (upTo > 0) rows.push(['Kategorija', hidden('kategorija').value, 0]);
      if (upTo > 1) rows.push(['Usluge', hidden('usluge').value, 1]);
      if (upTo > 1 && t) rows.push(['Okvirno', `${t.price} · ${t.time}`, null]);
      if (upTo > 2) rows.push(['Dan', hidden('dan').value, 2]);
      if (upTo > 3) rows.push(['Doba dana', hidden('vreme').value, 3]);
      return rows.filter((r) => r[1]);
    }
    const rowHtml = (rows, edit) => rows.map(([l, v, go]) => `<div class="wsum__row"><span class="wsum__label">${l}</span><span class="wsum__val">${esc(v)}</span>${edit && go !== null ? `<button type="button" class="wsum__edit" data-goto="${go}">Izmeni</button>` : ''}</div>`).join('');

    function renderSummary() {
      if (!sum) return;
      const rows = summaryRows(cur);
      sum.hidden = !rows.length;
      sum.innerHTML = rows.length ? `<p class="wsum__title">Vaš izbor</p>${rowHtml(rows, true)}` : '';
    }
    if (sum) sum.addEventListener('click', (e) => {
      const b = e.target.closest('[data-goto]');
      if (b) { clearTimeout(advanceTimer); show(+b.dataset.goto, -1); }
    });

    function updateUI() {
      const s = steps[cur];
      back.hidden = cur === 0;
      stepNum.textContent = cur + 1;
      bar.style.width = ((cur + 1) / total) * 100 + '%';
      if (isChoiceStep(s)) {
        next.disabled = !valueOf(s);
        nextLabel.textContent = 'Dalje';
      } else {
        next.disabled = false;
        nextLabel.textContent = 'Pošalji na WhatsApp';
      }
      renderSummary();
    }

    function show(n, dir) {
      if (n < 0 || n >= total || n === cur) return;
      const from = viewport.offsetHeight;
      viewport.style.height = from + 'px';
      steps[cur].classList.remove('is-active', 'is-back');
      cur = n;
      const s = steps[cur];
      s.classList.toggle('is-back', dir < 0);
      s.classList.add('is-active');
      const to = s.offsetHeight;
      requestAnimationFrame(() => { viewport.style.height = to + 'px'; });
      const clear = () => { viewport.style.height = ''; viewport.removeEventListener('transitionend', clear); };
      viewport.addEventListener('transitionend', clear);
      setTimeout(clear, 650);
      errBox.classList.remove('is-on');
      updateUI();
      const focusEl = s.querySelector('.choice.is-selected') || s.querySelector('.svc-group:not([hidden]) .choice, .choices > .choice') || s.querySelector('input:not([type="hidden"]):not(.hp)');
      if (focusEl && dir !== 0) setTimeout(() => focusEl.focus({ preventScroll: true }), 120);
      if (lenis) setTimeout(() => lenis.resize(), 650);
    }

    function setSel(c, on) { c.classList.toggle('is-selected', on); c.setAttribute('aria-pressed', on ? 'true' : 'false'); }

    // Choice cards: multi steps toggle (VIP excludes the rest), single steps select + auto-advance
    form.querySelectorAll('.choice').forEach((btn) => {
      const step = btn.closest('.wizard__step');
      if (isMulti(step)) btn.classList.add('choice--multi');
      btn.addEventListener('click', () => {
        const name = btn.dataset.name;
        if (isMulti(step)) {
          const on = !btn.classList.contains('is-selected');
          if (name === 'kategorija' && on) {
            step.querySelectorAll('.choice').forEach((c) => {
              if (c !== btn && (btn.hasAttribute('data-exclusive') || c.hasAttribute('data-exclusive'))) setSel(c, false);
            });
          }
          setSel(btn, on);
          syncHidden(name);
          if (name === 'kategorija') syncGroups(); else syncTotals();
          updateUI();
        } else {
          step.querySelectorAll('.choice').forEach((c) => setSel(c, false));
          setSel(btn, true);
          hidden(name).value = btn.dataset.value;
          updateUI();
          clearTimeout(advanceTimer);
          advanceTimer = setTimeout(() => show(steps.indexOf(step) + 1, 1), 320);
        }
      });
    });

    back.addEventListener('click', () => { clearTimeout(advanceTimer); show(cur - 1, -1); });
    next.addEventListener('click', () => {
      clearTimeout(advanceTimer);
      if (cur < total - 1) { if (!next.disabled) show(cur + 1, 1); } else { submit(); }
    });
    form.addEventListener('submit', (e) => { e.preventDefault(); if (cur === total - 1) submit(); });

    // Deep link from service buttons: rezervacije.html?usluga=Royal%20brijanje
    const params = new URLSearchParams(window.location.search);
    const wantedCat = params.get('kategorija');
    if (wantedCat && !params.get('usluga')) {
      const cat = form.querySelector(`.choice[data-name="kategorija"][data-cat="${wantedCat}"]`);
      if (cat) {
        setSel(cat, true); syncHidden('kategorija'); syncGroups();
        steps[0].classList.remove('is-active'); cur = 1; steps[1].classList.add('is-active');
      }
    }
    const wanted = params.get('usluga');
    if (wanted) {
      const svc = [...form.querySelectorAll('.choice[data-name="usluge"]')].find((c) => c.dataset.value === wanted);
      const cat = svc && form.querySelector(`.choice[data-name="kategorija"][data-cat="${svc.dataset.cat}"]`);
      if (svc && cat) {
        setSel(cat, true); syncHidden('kategorija'); syncGroups();
        setSel(svc, true); syncHidden('usluge'); syncTotals();
        steps[0].classList.remove('is-active'); cur = 1; steps[1].classList.add('is-active');
      }
    }

    // validation
    const fields = [...form.querySelectorAll('.field')];
    function validField(f) {
      const input = f.querySelector('input, textarea');
      const v = input.value.trim();
      let ok = true;
      if (f.hasAttribute('data-required') && !v) ok = false;
      if (ok && v && f.dataset.type === 'tel') ok = v.replace(/\D/g, '').length >= 8;
      if (ok && v && f.dataset.type === 'email') ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
      f.classList.toggle('has-error', !ok);
      return ok;
    }
    fields.forEach((f) => {
      const input = f.querySelector('input, textarea');
      input.addEventListener('input', () => { if (f.classList.contains('has-error')) validField(f); });
      input.addEventListener('blur', () => { if (input.value.trim()) validField(f); });
    });

    function waMessage() {
      const v = (n) => (form.querySelector(`[name="${n}"]`) || {}).value || '';
      const lines = ['Zdravo! Želim da zakažem termin u salonu Paša Berber.', ''];
      if (v('usluge')) lines.push(`Usluge: ${v('usluge')}`);
      if (v('okvirna_cena')) lines.push(`Okvirno: ${v('okvirna_cena')}, ${v('okvirno_trajanje')}`);
      if (v('dan')) lines.push(`Dan: ${v('dan')}`);
      if (v('vreme')) lines.push(`Doba dana: ${v('vreme')}`);
      if (v('ime').trim()) lines.push(`Ime: ${v('ime').trim()}`);
      if (v('telefon').trim()) lines.push(`Telefon: ${v('telefon').trim()}`);
      if (v('poruka').trim()) lines.push(`Poruka: ${v('poruka').trim()}`);
      return `https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(lines.join('\n'))}`;
    }
    let lastWa = '';
    const again = form.querySelector('[data-wa-again]');
    if (again) again.addEventListener('click', (e) => { e.preventDefault(); if (lastWa) window.open(lastWa, '_blank', 'noopener'); });

    function submit() {
      if (sending) return;
      const results = fields.map(validField);
      if (results.includes(false)) {
        const firstBad = fields[results.indexOf(false)].querySelector('input, textarea');
        firstBad.focus({ preventScroll: true });
        return;
      }
      if (form.querySelector('.hp').value) { done(); return; } // bot
      lastWa = waMessage();
      sendToSheet(form, 'rezervacija');
      const w = window.open(lastWa, '_blank', 'noopener');
      if (!w) window.location.href = lastWa;
      done();
    }

    function done() {
      if (sumDone) sumDone.innerHTML = rowHtml(summaryRows(total), false);
      if (sum) sum.hidden = true;
      form.classList.add('is-done');
      if (lenis) setTimeout(() => lenis.resize(), 100);
      const r = form.getBoundingClientRect();
      if (r.top < NAV_OFFSET || r.top > window.innerHeight * 0.6) scrollToTarget(form.closest('.contact__form-card, .book__card') || form);
    }

    updateUI();
  }
})();
