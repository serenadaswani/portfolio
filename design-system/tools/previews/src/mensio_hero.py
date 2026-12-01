"""Mensio hero (Serena, 2026-12-01): "Say it, then build it." Floating frames on Mensio's blue stage (project art, as on
the landing card), no device. A brand partner's need types itself into a card. As each Guided Setup step comes up, the
phrase it answers is marked in that chip's colours (a marker sweep: media value cobalt, the last 30 days red, Brand A
green) and the chip fades in on the modal with a soft ring in the same colour. Choose path, Metrics, Date range, Data Grouping (Brands:
no phrase, its chip just appears), Filters, Review; then the modal steps back and the finished line chart comes forward beside the need. One 15.5s loop driven by a
clock (render(t) sets every frame), so Pause holds the exact frame.

Frames are Serena's exports (mensio/Figma/Hero/*.png, 2x) converted to WebP in mensio/assets/screens/hero-*.webp.
The guided frames share one size (2054 x 1948 at 2x), so steps change in place. A white mask hides each chip until
it fades in. Reduced motion or no JS: the final frame (need + chart). Plays only in view; Pause/Play (WCAG 2.2.2).
"""

A = 'assets/screens/'
OW, OH = 2054, 1948                      # guided modal export size (2x)
def _pc(x0, y0, x1, y1):                 # export px -> % of the frame
    return (round(x0 / OW * 100, 2), round(y0 / OH * 100, 2), round((x1 - x0) / OW * 100, 2), round((y1 - y0) / OH * 100, 2))
CHIP = {'m': _pc(478, 210, 958, 270), 'd': _pc(966, 210, 1390, 270), 'g': _pc(1398, 210, 1602, 270), 'f': _pc(1610, 210, 1934, 270)}
FETCH = _pc(1806, 1849, 2021, 1913)
GUIDED = [('metrics', 'm'), ('date-range', 'd'), ('data-grouping', 'g'), ('filters', 'f'), ('review', '')]

# The need, word by word; phrases carry the chip they become (m metric, d date range, f filter)
SENTENCE = [('I', ''), ('need', ''), ('Brand A’s', 'f'), ('media value', 'm'), ('for', ''), ('the last 30 days.', 'd')]

LABEL = ('Mensio Guided Setup, animated. A brand partner writes: I need Brand A’s media value for the last 30 days. '
         'Each phrase is highlighted and appears in Guided Setup as a selection, one step at a time: media value as the metric, the last 30 days '
         'as the date range, and Brand A as the brand filter. After Review and Save & Fetch, the finished line chart of '
         'Brand A’s media value over the last 30 days appears beside the request.')


def _rect(cls, r, extra=''):
    x, y, w, h = r
    return f'<span class="{cls}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"{extra}></span>'


def _stage(base, obj=''):
    """The animated pieces. base = path to the screens; obj: optional extra class on each piece."""
    chars = lambda txt: ''.join(f'<i class="mh-c">{c}</i>' for c in txt)
    words = '<i class="mh-c"> </i>'.join(f'<span class="mh-w{" mh-ph mh-ph--" + k if k else ""}"{" data-ph=" + chr(34) + k + chr(34) if k else ""}>{chars(w)}</span>'
                     for w, k in SENTENCE)
    guided = ''.join(f'<img class="mh-g" data-f="{n}" src="{base}hero-{n}.webp" alt="" width="1200" height="1138" decoding="async">' for n, _ in GUIDED)
    masks = ''.join(_rect('mh-mask', CHIP[k], f' data-mask="{k}"') for _, k in GUIDED if k)
    glows = ''.join(_rect(f'mh-glow mh-glow--{k}', CHIP[k], f' data-glow="{k}"') for _, k in GUIDED if k)
    return (f'<div class="mh-q{obj}"><p class="mh-q__who">Brand partner</p><p class="mh-q__t">{words}</p></div>'
            f'<div class="mh-f mh-path{obj}" data-f="choose-path"><img src="{base}hero-choose-path.webp" alt="" width="900" height="787" decoding="async"></div>'
            f'<div class="mh-f mh-modal{obj}" data-modal>{guided}{masks}{glows}{_rect("mh-press", FETCH, " data-press")}</div>'
            f'<div class="mh-f mh-chart{obj}" data-f="chart"><img src="{base}hero-chart.webp" alt="" width="1400" height="583" decoding="async"></div>')


def html(I):
    return ('  <div class="cs-hero-well mh-wrap">'
            f'<div class="pm-media pm-media--21x9 mh" data-mh role="img" aria-label="{LABEL}">{_stage(A)}</div>'
            '<button type="button" class="pm-btn pm-btn--secondary pm-btn--icon pm-btn--sm mh-toggle" aria-pressed="false" aria-label="Pause animation" data-mh-toggle hidden>'
            f'<span class="mh-ic" data-ic="pause">{I["pause"]}</span><span class="mh-ic" data-ic="play" hidden>{I["play"]}</span></button></div>\n')


def card(base='mensio/assets/screens/'):
    """The same animation in the landing card's media spot (like Procense's and OmniSynkAI's): no stage colour (the card
    is already Mensio blue), sized to the slot; rests on the final frame and plays once each time its card becomes active."""
    return f'<div class="mh mh--card" data-mhc aria-hidden="true">{_stage(base)}</div>'


CSS = r"""
/* ===== Mensio hero (mensio_hero.py): floating frames on Mensio's blue; literal hex = project art (the landing card's) ===== */
.mh-wrap { position: relative; container-type: inline-size; }
.mh-wrap .mh { container-type: inline-size; overflow: hidden; border-radius: var(--radius-lg);
  background: radial-gradient(70% 90% at 80% 110%, rgb(255 255 255 / 30%) 0%, rgb(255 255 255 / 0%) 60%), linear-gradient(160deg, #175CFF 0%, #175CFF 40%, #206CFD 62%, #3693F9 100%); }
@container (max-width: 767px) { .mh-wrap .mh { --pm-ratio: 1 / 1; } }
/* The need: a white card, upper left */
.mh-q { position: absolute; z-index: 3; left: 5cqw; top: 9cqw; width: 30cqw; padding: 1.6cqw 1.9cqw 1.9cqw; border-radius: 1.1cqw; background: var(--white);
  box-shadow: 0 .3cqw .8cqw rgb(0 0 0 / 10%), 0 1.6cqw 4cqw rgb(4 30 110 / 28%); }
.mh-q__who { margin: 0 0 .7cqw; display: flex; align-items: center; gap: .6cqw; font-size: 1.15cqw; line-height: 1.3; color: #5B6472; }
.mh-q__t { margin: 0; font-size: 2.05cqw; line-height: 1.35; font-weight: var(--weight-medium); letter-spacing: -.01em; color: #0F1726; }
.mh-c { font-style: normal; position: relative; }
/* Caret: solid while typing, blinking once the line is done, then gone */
.mh-c.is-caret::after { content: ""; position: absolute; right: -.08em; top: .12em; bottom: .08em; width: .09em; border-radius: 1px; background: #1F5BFF; }
.mh-q.is-done .mh-c.is-caret::after { animation: mh-blink 1s steps(1) infinite; }
@keyframes mh-blink { 50% { opacity: 0; } }
.mh-ph { --hl: 0; border-radius: .3cqw; padding: 0 .15em; margin: 0 -.15em; box-decoration-break: clone; -webkit-box-decoration-break: clone;
  background-image: linear-gradient(var(--tint), var(--tint)), linear-gradient(var(--line), var(--line)); background-repeat: no-repeat;
  background-position: 0 0, 0 100%; background-size: calc(var(--hl) * 100%) 100%, calc(var(--hl) * 100%) .24cqw; }
/* Each phrase is marked in its chip's colours from the product: metric cobalt, date range red, filter green */
.mh-ph--m { --tint: #DDE7FF; --line: #1F5BFF; } .mh-ph--d { --tint: #FCE2E2; --line: #E5484D; } .mh-ph--f { --tint: #DAF1E2; --line: #1F9D55; }
/* Frames: white product screens, lifted off the blue */
.mh-f { position: absolute; opacity: 0; border-radius: .9cqw; box-shadow: 0 .3cqw .8cqw rgb(0 0 0 / 10%), 0 2cqw 5cqw rgb(4 30 110 / 32%); }
.mh-f img, .mh-g { position: absolute; inset: 0; width: 100%; height: 100%; display: block; border-radius: inherit; }
.mh-path { z-index: 1; left: 50cqw; top: 6cqw; width: 34cqw; aspect-ratio: 900 / 787; }
.mh-modal { z-index: 1; left: 41cqw; top: 4cqw; width: 52cqw; aspect-ratio: 1200 / 1138; }
.mh-g { opacity: 0; }
.mh-chart { z-index: 2; left: 38cqw; top: 9.5cqw; width: 57cqw; aspect-ratio: 1400 / 583; opacity: 1; }
.mh-press { position: absolute; z-index: 2; border-radius: .5cqw; background: rgb(8 20 60 / 22%); opacity: 0; pointer-events: none; }
.mh-mask { position: absolute; z-index: 1; background: #FFFFFF; }
/* As a chip appears, a soft ring in its colour settles around it */
.mh-glow { position: absolute; z-index: 2; border-radius: 999px; opacity: 0; pointer-events: none; }
.mh-glow--m { box-shadow: 0 0 0 .16cqw rgb(31 91 255 / 12%); } .mh-glow--d { box-shadow: 0 0 0 .16cqw rgb(229 72 77 / 12%); } .mh-glow--g { box-shadow: 0 0 0 .16cqw rgb(230 140 20 / 14%); } .mh-glow--f { box-shadow: 0 0 0 .16cqw rgb(31 157 85 / 13%); }
/* Phones and narrow columns: a square stage, the need on top, the frames below it */
@container (max-width: 767px) {
  .mh:not(.mh--card) .mh-q { left: 5cqw; top: 5cqw; width: 90cqw; padding: 3.4cqw 4cqw 4cqw; border-radius: 2.4cqw; }
  .mh:not(.mh--card) .mh-q__who { font-size: 3cqw; margin-bottom: 1.4cqw; gap: 1.4cqw; }
  .mh:not(.mh--card) .mh-q__t { font-size: 4.6cqw; }
  .mh:not(.mh--card) .mh-path { left: 8cqw; top: 33cqw; width: 84cqw; }
  .mh:not(.mh--card) .mh-modal { left: 4cqw; top: 32cqw; width: 92cqw; }
  .mh:not(.mh--card) .mh-chart { left: 4cqw; top: 40cqw; width: 92cqw; }
  .mh:not(.mh--card) .mh-f { border-radius: 1.8cqw; }
}
.mh-toggle { position: absolute; right: var(--space-3); bottom: var(--space-3); z-index: 5; }
"""

CARD_CSS = r"""
/* Landing card (landing_carousel.py): the hero's pieces inside the other cards' device footprint (11.5-88.5cqw) (the slot is a size container, so cqw is
   the slot's width); no stage colour, the card is Mensio blue already. Side cards are tinted through .ph-obj. */
.mh.mh--card { position: absolute; inset: 0; background: none; overflow: visible; }
.mh--card .mh-q { left: 12cqw; top: 9cqw; width: 37cqw; padding: 2cqw 2.4cqw 2.4cqw; border-radius: 1.4cqw; }
.mh--card .mh-q__who { font-size: 1.6cqw; margin-bottom: .9cqw; }
.mh--card .mh-q__t { font-size: 2.8cqw; }
.mh--card .mh-path { left: 46cqw; top: 6cqw; width: 40cqw; }
.mh--card .mh-modal { left: 40cqw; top: 3cqw; width: 48.5cqw; }
.mh--card .mh-chart { left: 19cqw; top: 25cqw; width: 69.5cqw; }
.mh--card .mh-f { border-radius: 1.2cqw; }
/* Side cards: each piece takes the carousel's tint (--cx-tint at --dim), like the other cards' media */
.mh--card .mh-q::after, .mh--card .mh-f::after { content: ""; position: absolute; inset: 0; z-index: 6; border-radius: inherit; background: var(--cx-tint); opacity: var(--dim, 0); pointer-events: none; }
"""

RIG_JS = r"""
  // Mensio animation rig: one 15.5s clock; render(t) sets every element, so pausing holds the exact frame
  window.mhRig = function (hero) {
    var T = 15500, FINAL = 14100;
    var chars = [].slice.call(hero.querySelectorAll('.mh-c')), card = hero.querySelector('.mh-q'), line = hero.querySelector('.mh-q__t'), caret = null, modal = hero.querySelector('[data-modal]');
    var press = hero.querySelector('[data-press]'), path = hero.querySelector('[data-f="choose-path"]'), chart = hero.querySelector('[data-f="chart"]');
    var g = {}; [].forEach.call(hero.querySelectorAll('.mh-g'), function (e) { g[e.dataset.f] = e; });
    var ph = {}, glow = {}, mask = {};
    ['m', 'd', 'g', 'f'].forEach(function (k) { ph[k] = hero.querySelector('[data-ph="' + k + '"]'); glow[k] = hero.querySelector('[data-glow="' + k + '"]'); mask[k] = hero.querySelector('[data-mask="' + k + '"]'); });
    // When each phrase flies (ms) and when its frame shows
    // Each phrase is marked (a 380ms sweep) once its step is in view; its chip fades in 380ms later
    var HL = { m: 3250, d: 5150, g: 7050, f: 8550 }, CHIPIN = 380;
    var STEPS = ['metrics', 'date-range', 'data-grouping', 'filters', 'review'];
    var WIN = { 'metrics': [2900, 5000], 'date-range': [4800, 6900], 'data-grouping': [6700, 8300], 'filters': [8200, 10300], 'review': [10100, 12000] };
    function cl(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
    function ease(v) { return v < .5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2; }
    function win(t, a, b, f) { f = f || 300; return Math.min(cl((t - a) / f), cl((b - t) / f)); }
    function render(t) {
      // Typing: a character every 30ms from 0.3s, each fading in over 45ms; the caret sits on the last settled one, blinks, then goes
      var CH = 30, T0 = 300, n = chars.length, done = T0 + n * CH, out = t >= 15200, endF = 1 - cl((t - 14800) / 400);
      chars.forEach(function (c, i) { c.style.opacity = out ? 0 : cl((t - T0 - i * CH) / 45); });
      var ci = Math.max(0, Math.min(n - 1, Math.floor((t - T0) / CH) - 1)), cn = t >= T0 && t < 2800 && !out ? chars[ci] : null;
      if (cn !== caret) { if (caret) caret.classList.remove('is-caret'); if (cn) cn.classList.add('is-caret'); caret = cn; }
      card.classList.toggle('is-done', t >= done); line.style.opacity = endF;
      ['m', 'd', 'f'].forEach(function (k) { ph[k].style.setProperty('--hl', ease(cl((t - HL[k]) / 380)).toFixed(3)); });
      var pin = ease(cl((t - 1700) / 450));
      path.style.opacity = t < 3300 ? pin : 0; path.style.transform = 'translateY(' + (1 - pin) * 2 + 'cqw)';
      var min = ease(cl((t - 2900) / 400)), mout = ease(cl((t - 11650) / 350)), mo = t < 2900 || t >= 12000 ? 0 : min * (1 - mout);
      modal.style.opacity = mo;
      // On Review the modal scrolls up until its footer clears the stage edge, then Save & Fetch is pressed (the footer stops above the Pause button)
      var over = modal.offsetTop + modal.offsetHeight - hero.clientHeight, pan = over > 0 ? (over + Math.max(.03 * hero.clientWidth, 58)) * ease(cl((t - 10550) / 550)) : 0;
      modal.style.transform = 'translateY(' + (1 - min) * 1.5 + 'cqw) translateY(' + (-pan).toFixed(1) + 'px) scale(' + (1 - .05 * mout) + ')';
      press.style.opacity = t < 11220 ? 0 : Math.min(cl((t - 11220) / 90), 1 - cl((t - 11380) / 160));
      STEPS.forEach(function (n, i) {
        var a = WIN[n][0], next = STEPS[i + 1], gone = next ? WIN[next][0] + 260 : Infinity;
        g[n].style.opacity = i === 0 ? (t < gone ? 1 : 0) : (t < a || t >= gone ? 0 : ease(cl((t - a) / 260)));
      });
      ['m', 'd', 'g', 'f'].forEach(function (k) {
        var c = HL[k] + CHIPIN, v = ease(cl((t - c) / 350));
        mask[k].style.opacity = 1 - v;
        var gl = t < c ? 0 : .8 * Math.min(cl((t - c) / 250), 1 - cl((t - c - 250) / 600));
        glow[k].style.opacity = gl; glow[k].style.transform = 'scale(' + (1.03 - .03 * v) + ')';
      });
      var co = win(t, 11650, 15200, 400); chart.style.opacity = co; chart.style.transform = 'translateY(' + (1 - cl((t - 11650) / 500)) * 2 + 'cqw) scale(' + (.97 + .03 * cl((t - 11650) / 500)) + ')';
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
        rest(); rig.render(0);
        load().then(function () {
          if (!active()) return;
          var start = null;
          (function frame(now) { if (start === null) start = now; var t = now - start;
            if (t >= rig.FINAL) { raf = 0; rig.render(rig.FINAL); return; }
            rig.render(t); raf = requestAnimationFrame(frame); })(performance.now());
        });
      }
      new MutationObserver(function () { if (active()) { if (!raf) play(); } else rest(); }).observe(shot, { attributes: true, attributeFilter: ['data-active'] });
      if (active()) play();
    });
  })();
"""

JS = RIG_JS + HERO_JS
