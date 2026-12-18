"""Mensio hero and landing card (Serena, 2026-12-01): "Say it, then build it", on the same laptop as the OmniSynkAI and
QA platform heroes (58 x 35.85 units; lid, silver rim, 16:10 screen, base). Inside the screen: the empty Data Explorer
(No Chart Data); Edit Chart is pressed and it dims as Guided Setup opens over it on Metrics, and a camera moves in so the chips and each step read: Metrics, Date range,
Data Grouping, Filters, Review. On Review the camera pans down to the footer and Save & Fetch is pressed; it pulls back
as the modal closes and the chart page appears (the empty state with the finished trend line card in its chart slot).

The brand partner's request is overlaid on the laptop's lower-left edge (not floating beside it): it types itself, and
as each step comes up the phrase it answers gets a marker sweep in its chip's colours (media value cobalt, the last 30
days red, Brand A green); the chip then fades in on the modal with a faint halo. Data Grouping (Brands) has no phrase,
so its orange chip just appears.

One clock (window.mhRig: render(t) sets every frame). Case-study hero: loops while in view, Pause/Play (WCAG 2.2.2).
Landing card: rests on the final frame and plays once each time its card becomes active. Reduced motion or no JS: the
final frame. Screens: Serena's exports (mensio/Figma/Hero/*.png, 2x) as mensio/assets/screens/hero-*.webp, plus the
empty state (hero-empty-state.webp) and the opening Metrics step (hero-metrics-empty.webp, cropped from hero-start.png).
"""

A = 'assets/screens/'
OW, OH = 2054, 1948                      # guided modal export size (2x)
def _pc(x0, y0, x1, y1):                 # export px -> % of the frame
    return (round(x0 / OW * 100, 2), round(y0 / OH * 100, 2), round((x1 - x0) / OW * 100, 2), round((y1 - y0) / OH * 100, 2))
CHIP = {'m': _pc(478, 210, 958, 270), 'd': _pc(966, 210, 1390, 270), 'g': _pc(1398, 210, 1602, 270), 'f': _pc(1610, 210, 1934, 270)}
FETCH = _pc(1806, 1849, 2021, 1913)
EDIT = (39.15, 69.9, 6.1, 3.45)  # Edit Chart on the empty state: % of the page width / height
GUIDED = [('metrics-empty', ''), ('metrics', 'm'), ('date-range', 'd'), ('data-grouping', 'g'), ('filters', 'f'), ('review', '')]

# The need, word by word; phrases carry the chip they become (m metric, d date range, f filter)
SENTENCE = [('I', ''), ('need', ''), ('Brand A’s', 'f'), ('media value', 'm'), ('for', ''), ('the last 30 days.', 'd')]

LABEL = ('Mensio Guided Setup on a laptop, animated. A brand partner’s request reads: I need Brand A’s media value for the '
         'last 30 days. Guided Setup opens over the Data Explorer page and the view moves in. One step at a time, each phrase '
         'is highlighted and appears as a selection: media value as the metric, the last 30 days as the date range, Brands '
         'as the data grouping, and Brand A as the brand filter. On Review, Save & Fetch is pressed, and the page shows the '
         'finished trend line of Brand A’s media value over the last 30 days.')


def _rect(cls, r, extra=''):
    x, y, w, h = r
    return f'<span class="{cls}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"{extra}></span>'


def _request():
    chars = lambda txt: ''.join(f'<i class="mh-c">{c}</i>' for c in txt)
    words = '<i class="mh-c"> </i>'.join(f'<span class="mh-w{" mh-ph mh-ph--" + k if k else ""}"{" data-ph=" + chr(34) + k + chr(34) if k else ""}>{chars(w)}</span>'
                                          for w, k in SENTENCE)
    return f'<div class="mh-q"><p class="mh-q__who">Brand partner</p><p class="mh-q__t">{words}</p></div>'


def _device(base):
    """The laptop: lid, camera dot, screen (with the camera inside), base. The request sits on the lid's lower-left edge."""
    guided = ''.join(f'<img class="mh-g" data-f="{n}" src="{base}hero-{n}.webp" alt="" width="1200" height="1138" decoding="async">' for n, _ in GUIDED)
    masks = ''.join(_rect('mh-mask', CHIP[k], f' data-mask="{k}"') for _, k in GUIDED if k)
    glows = ''.join(_rect(f'mh-glow mh-glow--{k}', CHIP[k], f' data-glow="{k}"') for _, k in GUIDED if k)
    screen = ('<div class="md-cam" data-cam>'
              f'<div class="md-pg"><img class="md-bg" src="{base}hero-empty-state.webp" alt="" width="1440" height="1024" decoding="async">'
              f'{_rect("md-edit", EDIT, " data-edit")}</div>'
              '<span class="md-dim" data-dim></span>'
              f'<div class="mh-modal" data-modal>{guided}{masks}{glows}{_rect("mh-press", FETCH, " data-press")}</div>'
              f'<div class="md-page" data-page><img class="md-bg" src="{base}hero-empty-state.webp" alt="" width="1440" height="1024" decoding="async">'
              '<span class="md-page__slot"></span>'
              f'<img class="md-page__card" src="{base}hero-chart.webp" alt="" width="1400" height="583" decoding="async"></div>'
              '</div>')
    return ('<div class="md"><div class="md-lid"><span class="md-cam-dot"></span>'
            f'<div class="md-screen">{screen}</div></div><span class="md-base"></span>{_request()}</div>')


def html(I):
    return ('  <div class="cs-hero-well mh-wrap">'
            f'<div class="pm-media pm-media--21x9 mh" data-mh role="img" aria-label="{LABEL}">{_device(A)}</div>'
            '<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm mh-toggle" aria-pressed="false" aria-label="Pause animation" data-mh-toggle hidden>'
            f'<span class="mh-ic" data-ic="pause">{I["pause"]}</span><span class="mh-ic" data-ic="play" hidden>{I["play"]}</span></button></div>\n')


def card(base='mensio/assets/screens/'):
    """The same animation in the landing card's media spot (like Procense's and OmniSynkAI's)."""
    return f'<div class="mh mh--card" data-mhc aria-hidden="true">{_device(base)}</div>'


CSS = r"""
/* ===== Mensio hero (mensio_hero.py): the OmniSynkAI / QA platform laptop on Mensio's blue; literal hex = project art ===== */
.mh-wrap { position: relative; container-type: inline-size; }
.mh-wrap .mh { --u: 1.18cqw; container-type: inline-size; overflow: hidden; border-radius: var(--radius-lg);
  background: radial-gradient(70% 90% at 50% 110%, rgb(255 255 255 / 26%) 0%, rgb(255 255 255 / 0%) 60%), linear-gradient(160deg, #175CFF 0%, #175CFF 40%, #206CFD 62%, #3693F9 100%); }
/* Laptop, front view (the same device as omnisynkai_hero.py / apple_hero.py, in --u units) */
.md { position: absolute; left: 50%; top: 50%; width: calc(58 * var(--u)); height: calc(35.85 * var(--u)); transform: translate(-50%, -50%); }
.md-lid { position: absolute; left: calc(3 * var(--u)); top: 0; width: calc(52 * var(--u)); height: calc(34.65 * var(--u)); border-radius: calc(1.8 * var(--u)) calc(1.8 * var(--u)) calc(.3 * var(--u)) calc(.3 * var(--u)); background: #0B0D12;
  box-shadow: 0 0 0 calc(.28 * var(--u)) var(--silver, #C5CDD8), 0 0 0 calc(.36 * var(--u)) var(--steel, #A4B0C0), 0 calc(2.4 * var(--u)) calc(6 * var(--u)) rgb(0 0 0 / 32%); }
.md-cam-dot { position: absolute; left: 50%; top: calc(.42 * var(--u)); width: calc(.34 * var(--u)); aspect-ratio: 1; border-radius: 50%; transform: translateX(-50%); background: #23272F; }
.md-screen { position: absolute; left: calc(.9 * var(--u)); top: calc(1.1 * var(--u)); width: calc(50.2 * var(--u)); aspect-ratio: 1000 / 646.41; overflow: hidden; border-radius: calc(.2 * var(--u)); background: #F8F9FC; container-type: size; }
.md-base { position: absolute; left: 0; top: calc(34.65 * var(--u)); width: 100%; height: calc(1.2 * var(--u)); border-radius: calc(.15 * var(--u)) calc(.15 * var(--u)) calc(1.6 * var(--u)) calc(1.6 * var(--u)) / calc(.15 * var(--u)) calc(.15 * var(--u)) calc(1 * var(--u)) calc(1 * var(--u));
  background: linear-gradient(var(--mist, #E2E7EE), var(--silver, #C5CDD8) 65%, var(--steel, #A4B0C0)); box-shadow: 0 calc(1.2 * var(--u)) calc(2.6 * var(--u)) rgb(0 0 0 / 28%); }
.md-base::before { content: ""; position: absolute; left: 50%; top: 0; width: calc(9 * var(--u)); height: calc(.5 * var(--u)); transform: translateX(-50%); border-radius: 0 0 calc(.6 * var(--u)) calc(.6 * var(--u)); background: #A9AEB7; }
/* Case-study hero: the laptop runs off the bottom edge with its base dropped, as on the OmniSynkAI and QA platform pages */
.mh:not(.mh--card) .md { top: 2.4cqw; transform: translateX(-50%); }
.mh:not(.mh--card) .md-base { display: none; }
@container (max-width: 767px) { .mh-wrap .mh { --pm-ratio: 4 / 3; --u: 1.5cqw; } .mh:not(.mh--card) .md { top: 6cqw; }
  .mh:not(.mh--card) .mh-q { left: calc(-1 * var(--u)); top: calc(27 * var(--u)); width: calc(25 * var(--u)); } }
/* Inside the screen (cqw = the screen's width): a camera over the Data Explorer page, the dim, the modal and the chart page */
.md-cam { position: absolute; inset: 0; transform-origin: 0 0; will-change: transform; }
.md-pg { position: absolute; left: 0; top: 0; width: 100%; aspect-ratio: 1440 / 1024; }
.md-bg { position: absolute; left: 0; top: 0; width: 100%; height: auto; display: block; }
.md-edit { position: absolute; border-radius: .45cqw; background: rgb(8 20 60 / 24%); opacity: 0; }
.md-dim { position: absolute; left: 0; top: 0; width: 100%; aspect-ratio: 1440 / 1024; background: rgb(0 0 0 / 50%); opacity: 0; }  /* the product's own backdrop (hero-start) */
.mh-modal { will-change: transform, opacity; position: absolute; left: 14.38cqw; top: 1.74cqw; width: 71.32cqw; aspect-ratio: 1200 / 1138; opacity: 0; border-radius: .9cqw; box-shadow: 0 1cqw 3cqw rgb(0 0 0 / 30%); }
.mh-g { position: absolute; inset: 0; width: 100%; height: 100%; display: block; border-radius: inherit; opacity: 0; }
.mh-mask { position: absolute; z-index: 1; background: #FFFFFF; }
.mh-press { position: absolute; z-index: 2; border-radius: .5cqw; background: rgb(8 20 60 / 22%); opacity: 0; pointer-events: none; }
.mh-glow { position: absolute; z-index: 2; border-radius: 999px; opacity: 0; pointer-events: none; }
.mh-glow--m { box-shadow: 0 0 0 .16cqw rgb(31 91 255 / 12%); } .mh-glow--d { box-shadow: 0 0 0 .16cqw rgb(229 72 77 / 12%); } .mh-glow--g { box-shadow: 0 0 0 .16cqw rgb(230 140 20 / 14%); } .mh-glow--f { box-shadow: 0 0 0 .16cqw rgb(31 157 85 / 13%); }
/* The chart page: the empty state with its chart slot cleared (page colour) and the finished trend line card set in it */
.md-page { position: absolute; left: 0; top: 0; width: 100%; aspect-ratio: 1440 / 1024; opacity: 1; }
.md-page__slot { position: absolute; left: 1.94cqw; top: 11.94cqw; width: 80.46cqw; height: 57.2cqw; background: #FCFCFF; }
.md-page__card { position: absolute; left: 1.94cqw; top: 11.94cqw; width: 80.46cqw; height: auto; display: block; }
/* The request, overlaid on the lid's lower-left edge */
.mh-q { position: absolute; z-index: 3; left: calc(-10 * var(--u)); top: calc(22 * var(--u)); width: calc(20 * var(--u)); padding: calc(1.1 * var(--u)) calc(1.3 * var(--u)) calc(1.3 * var(--u));
  border-radius: calc(.9 * var(--u)); background: var(--white); box-shadow: 0 calc(.2 * var(--u)) calc(.6 * var(--u)) rgb(0 0 0 / 12%), 0 calc(1.4 * var(--u)) calc(3.4 * var(--u)) rgb(4 30 110 / 32%); }
.mh-q__who { margin: 0 0 calc(.45 * var(--u)); font-size: calc(.78 * var(--u)); line-height: 1.3; color: #5B6472; }
@container (max-width: 1199px) { .mh:not(.mh--card) .mh-q__who { display: none; } }  /* under ~11px it can't be read (Serena, 2026-12-17) */
.mh-q__t { margin: 0; font-size: calc(1.32 * var(--u)); line-height: 1.35; font-weight: var(--weight-medium); letter-spacing: -.01em; color: #0F1726; }
.mh-c { font-style: normal; position: relative; }
/* Caret: solid while typing, blinking once the line is done, then gone */
.mh-c.is-caret::after { content: ""; position: absolute; right: -.08em; top: .12em; bottom: .08em; width: .09em; border-radius: 1px; background: #1F5BFF; }
.mh-q.is-done .mh-c.is-caret::after { animation: mh-blink 1s steps(1) infinite; }
@keyframes mh-blink { 50% { opacity: 0; } }
/* Each phrase is marked in its chip's colours from the product: metric cobalt, date range red, filter green */
.mh-ph { --hl: 0; border-radius: .2em; padding: 0 .12em; margin: 0 -.12em; box-decoration-break: clone; -webkit-box-decoration-break: clone;
  background-image: linear-gradient(var(--tint), var(--tint)), linear-gradient(var(--line), var(--line)); background-repeat: no-repeat;
  background-position: 0 0, 0 100%; background-size: calc(var(--hl) * 100%) 100%, calc(var(--hl) * 100%) .12em; }
.mh-ph--m { --tint: #DDE7FF; --line: #1F5BFF; } .mh-ph--d { --tint: #FCE2E2; --line: #E5484D; } .mh-ph--f { --tint: #DAF1E2; --line: #1F9D55; }
.mh-toggle { position: absolute; right: var(--space-3); bottom: var(--space-3); z-index: 5; }
"""

CARD_CSS = r"""
/* Landing card (landing_carousel.py): the whole laptop at the other cards' size (1.48% of the slot per unit), centred;
   no stage colour, the card is Mensio blue already. The request overlaps the lid less, so it stays inside the slot. */
.mh.mh--card { --u: 1.48cqw; position: absolute; inset: 0; background: none; overflow: visible; }
.mh--card .mh-q { left: calc(-3.5 * var(--u)); top: calc(22 * var(--u)); width: calc(19 * var(--u)); }
/* Side cards: the lid, base and request take the carousel's tint (--cx-tint at --dim), like the other cards' media */
.mh--card .md-lid::after, .mh--card .md-base::after, .mh--card .mh-q::after { content: ""; position: absolute; inset: 0; z-index: 6; border-radius: inherit; background: var(--cx-tint, transparent); opacity: var(--dim, 0); pointer-events: none; }
"""

RIG_JS = r"""
  // Mensio animation rig: one 13.6s clock; render(t) sets every element, so pausing holds the exact frame
  window.mhRig = function (hero) {
    var T = 13600, FINAL = 12000;
    var chars = [].slice.call(hero.querySelectorAll('.mh-c')), card = hero.querySelector('.mh-q'), line = hero.querySelector('.mh-q__t'), caret = null;
    var cam = hero.querySelector('[data-cam]'), dim = hero.querySelector('[data-dim]'), modal = hero.querySelector('[data-modal]'), page = hero.querySelector('[data-page]'), press = hero.querySelector('[data-press]'), edit = hero.querySelector('[data-edit]');
    var g = {}; [].forEach.call(hero.querySelectorAll('.mh-g'), function (e) { g[e.dataset.f] = e; });
    var ph = {}, glow = {}, mask = {};
    ['m', 'd', 'g', 'f'].forEach(function (k) { ph[k] = hero.querySelector('[data-ph="' + k + '"]'); glow[k] = hero.querySelector('[data-glow="' + k + '"]'); mask[k] = hero.querySelector('[data-mask="' + k + '"]'); });
    // Each phrase is marked (a 380ms sweep) once its step is in view; its chip fades in 380ms later. Grouping has no phrase.
    var HL = { m: 2750, d: 4150, g: 5550, f: 6950 }, CHIPIN = 380;
    var STEPS = ['metrics-empty', 'metrics', 'date-range', 'data-grouping', 'filters', 'review'], IN = { 'metrics-empty': 1900, 'metrics': 2550, 'date-range': 3900, 'data-grouping': 5300, 'filters': 6700, 'review': 8150 };
    // Camera (screen units: cqw of the screen, 64.641 tall; the page runs to 71.1): zoom 1 -> 1.35 on the modal's top (chips and step), pan to its footer, back to 1
    var SH = 64.641, PH = 71.111, S1 = 1.35, MT = 1.74, MB = 1.74 + 71.32 * 1138 / 1200;
    function cl(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
    function ease(v) { return v < .5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2; }
    function render(t) {
      // Typing: a character every 30ms from 0.3s, each fading in over 45ms; the caret sits on the last settled one, blinks, then goes
      var CH = 30, T0 = 300, n = chars.length, done = T0 + n * CH, out = t >= 13300, endF = 1 - cl((t - 12900) / 400);
      chars.forEach(function (c, i) { c.style.opacity = out ? 0 : cl((t - T0 - i * CH) / 45); });
      var ci = Math.max(0, Math.min(n - 1, Math.floor((t - T0) / CH) - 1)), cn = t >= T0 && t < 2600 && !out ? chars[ci] : null;
      if (cn !== caret) { if (caret) caret.classList.remove('is-caret'); if (cn) cn.classList.add('is-caret'); caret = cn; }
      card.classList.toggle('is-done', t >= done); line.style.opacity = endF;
      ['m', 'd', 'f'].forEach(function (k) { ph[k].style.setProperty('--hl', ease(cl((t - HL[k]) / 380)).toFixed(3)); });
      // Guided Setup opens over the dimmed page; it closes (with the dim) as the chart page appears
      var min = ease(cl((t - 1900) / 420)), mout = ease(cl((t - 9850) / 400)), mo = t < 1900 || t >= 10250 ? 0 : min * (1 - mout);
      modal.style.opacity = mo; modal.style.transform = 'translateY(' + ((1 - min) * 1.2).toFixed(2) + 'cqw) scale(' + (1 - .03 * mout).toFixed(4) + ')';
      dim.style.opacity = (min * (1 - mout)).toFixed(3);
      page.style.opacity = (ease(cl((t - 9950) / 450)) * (1 - cl((t - 12900) / 400))).toFixed(3);
      // Steps: the next fades in on top while the current stays fully opaque underneath
      STEPS.forEach(function (s, i) {
        var a = IN[s], next = STEPS[i + 1], gone = next ? IN[next] + 260 : Infinity;
        g[s].style.opacity = i === 0 ? (t < gone ? 1 : 0) : (t < a || t >= gone ? 0 : ease(cl((t - a) / 260)));
      });
      ['m', 'd', 'g', 'f'].forEach(function (k) {
        var c = HL[k] + CHIPIN, v = ease(cl((t - c) / 350));
        mask[k].style.opacity = 1 - v;
        var gl = t < c ? 0 : .8 * Math.min(cl((t - c) / 250), 1 - cl((t - c - 250) / 600));
        glow[k].style.opacity = gl; glow[k].style.transform = 'scale(' + (1.03 - .03 * v) + ')';
      });
      edit.style.opacity = t < 1500 ? 0 : Math.min(cl((t - 1500) / 90), 1 - cl((t - 1660) / 160));
      press.style.opacity = t < 9350 ? 0 : Math.min(cl((t - 9350) / 90), 1 - cl((t - 9510) / 160));
      // Camera: in on the modal's top, down to its footer on Review, back out as the chart page appears
      var zin = ease(cl((t - 2250) / 600)), zout = ease(cl((t - 9850) / 550)), S = 1 + (S1 - 1) * zin * (1 - zout);
      var pan = ease(cl((t - 8650) / 600));
      var yTop = -(MT - 1) * S, yBot = SH - (MB + 1) * S, ty = yTop + (yBot - yTop) * pan;
      ty = Math.max(SH - PH * S, Math.min(0, ty)) * zin * (1 - zout); var tx = 50 * (1 - S);  // still before the zoom, back to the top on the pull-back: first and last frames match
      cam.style.transform = 'translate(' + tx.toFixed(3) + 'cqw,' + ty.toFixed(3) + 'cqw) scale(' + S.toFixed(4) + ')';
    }
    hero.mhRender = render;  // lets a frame be checked by hand
    return { render: render, T: T, FINAL: FINAL };
  };
"""

HERO_JS = r"""
  // Mensio case-study hero: loops while in view, once the frames have decoded; Pause/Play (WCAG 2.2.2)
  (function () {
    var hero = document.querySelector('[data-mh]'); if (!hero) return;
    var btn = document.querySelector('[data-mh-toggle]'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var rig = window.mhRig(hero), render = rig.render, T = rig.T;
    if (still) { render(rig.FINAL); return; }
    btn.hidden = false;
    var user = false, inView = false, start = null, at = 0, raf = 0, ready = false;
    function frame(now) { if (start === null) start = now - at; at = (now - start) % T; render(at); raf = requestAnimationFrame(frame); }
    function sync() {
      var run = ready && inView && !user && !document.hidden;
      if (run && !raf) { start = null; raf = requestAnimationFrame(frame); }
      if (!run && raf) { cancelAnimationFrame(raf); raf = 0; }
      btn.setAttribute('aria-pressed', String(user)); btn.setAttribute('aria-label', user ? 'Play animation' : 'Pause animation');
      btn.querySelector('[data-ic="pause"]').hidden = user; btn.querySelector('[data-ic="play"]').hidden = !user;
    }
    btn.addEventListener('click', function () { user = !user; sync(); });
    document.addEventListener('visibilitychange', sync);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { inView = es[0].isIntersecting; sync(); }, { threshold: .25 }).observe(hero);
    else inView = true;
    render(0);
    Promise.all([].map.call(hero.querySelectorAll('img'), function (i) { return i.decode ? i.decode().catch(function () {}) : 0; })).then(function () { ready = true; sync(); });
  })();
"""

CARD_JS = r"""
  // Mensio landing card: rest on the final frame; play the animation once whenever the card becomes the active card
  (function () {
    var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.querySelectorAll('[data-mhc]').forEach(function (el) {
      var rig = window.mhRig(el), shot = el.closest('.cx-img'), raf = 0, ready;
      rig.render(rig.FINAL);
      if (still || !shot) return;
      function load() { return ready || (ready = Promise.race([Promise.all([].map.call(el.querySelectorAll('img'), function (i) { return i.decode ? i.decode().catch(function () {}) : 0; })), new Promise(function (r) { setTimeout(r, 2500); })])); }
      function active() { return shot.getAttribute('data-active') === 'true'; }
      function rest() { if (raf) cancelAnimationFrame(raf); raf = 0; rig.render(rig.FINAL); }
      function play() {
        rest();
        load().then(function () {
          if (!active()) return;
          // Begin where the loop ends (the chart page fading back to the empty state), so there is no cut, then play to the final frame
          var start = null, LEAD = rig.T - 12900;
          (function frame(now) { if (start === null) start = now; var e = now - start, t = e < LEAD ? 12900 + e : e - LEAD;
            if (e >= LEAD && t >= rig.FINAL) { raf = 0; rig.render(rig.FINAL); return; }
            rig.render(t); raf = requestAnimationFrame(frame); })(performance.now());
        });
      }
      new MutationObserver(function () { if (active()) { if (!raf) play(); } else rest(); }).observe(shot, { attributes: true, attributeFilter: ['data-active'] });
      if (active()) play();
    });
  })();
"""

JS = RIG_JS + HERO_JS
