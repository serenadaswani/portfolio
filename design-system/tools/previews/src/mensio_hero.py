"""Mensio hero (Serena, 2026-12-01): "Say it, then build it." Floating frames on Mensio's blue stage (project art, as on
the landing card), no device. A brand partner's need types itself into a card; its key phrases light up in the colours
of Guided Setup's chips and fly into the modal, landing as its selections: media value -> Metrics, the last 30 days ->
Date range, Brand A -> Filters. After Review (Save & Fetch), the modal steps back and the finished line chart comes
forward beside the need. One 14s loop driven by a clock (render(t) sets every frame), so Pause holds the exact frame.

Frames are Serena's exports (mensio/Figma/Hero/*.png, 2x) converted to WebP in mensio/assets/screens/hero-*.webp.
The guided frames share one size (2054 x 1948 at 2x), so steps change in place. A white mask hides each chip until
its phrase lands. Reduced motion or no JS: the final frame (need + chart). Plays only in view; Pause/Play (WCAG 2.2.2).
"""
from lib import _l

A = 'assets/screens/'
OW, OH = 2054, 1948                      # guided modal export size (2x)
def _pc(x0, y0, x1, y1):                 # export px -> % of the frame
    return (round(x0 / OW * 100, 2), round(y0 / OH * 100, 2), round((x1 - x0) / OW * 100, 2), round((y1 - y0) / OH * 100, 2))
CHIP = {'m': _pc(478, 210, 958, 270), 'd': _pc(966, 210, 1390, 270), 'f': _pc(1398, 210, 1722, 270)}
GUIDED = [('metrics', 'm'), ('date-range', 'd'), ('filters', 'f'), ('review', '')]

# The need, word by word; phrases carry the chip they become (m metric, d date range, f filter)
SENTENCE = [('I', ''), ('need', ''), ('Brand A’s', 'f'), ('media value', 'm'), ('for', ''), ('the last 30 days.', 'd')]
PILL = {'m': 'media value', 'd': 'the last 30 days', 'f': 'Brand A'}

LABEL = ('Mensio Guided Setup, animated. A brand partner writes: I need Brand A’s media value for the last 30 days. '
         'Each phrase moves into Guided Setup as a selection, one step at a time: media value as the metric, the last 30 days '
         'as the date range, and Brand A as the brand filter. After Review and Save & Fetch, the finished line chart of '
         'Brand A’s media value over the last 30 days appears beside the request.')


def _rect(cls, r, extra=''):
    x, y, w, h = r
    return f'<span class="{cls}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"{extra}></span>'


def html(I):
    chars = lambda txt: ''.join(f'<i class="mh-c">{c}</i>' for c in txt)
    words = '<i class="mh-c"> </i>'.join(f'<span class="mh-w{" mh-ph mh-ph--" + k if k else ""}"{" data-ph=" + chr(34) + k + chr(34) if k else ""}>{chars(w)}</span>'
                     for w, k in SENTENCE)
    guided = ''.join(f'<img class="mh-g" data-f="{n}" src="{A}hero-{n}.webp" alt="" width="1200" height="1138" decoding="async">' for n, _ in GUIDED)
    masks = ''.join(_rect('mh-mask', CHIP[k], f' data-mask="{k}"') for _, k in GUIDED if k)
    pills = ''.join(f'<span class="mh-pill mh-pill--{k}" data-pill="{k}">{t}</span>' for k, t in PILL.items())
    return ('  <div class="cs-hero-well mh-wrap">'
            f'<div class="pm-media pm-media--21x9 mh" data-mh role="img" aria-label="{LABEL}">'
            f'<div class="mh-q"><p class="mh-q__who">{_l("user")}Brand partner</p><p class="mh-q__t">{words}</p></div>'
            f'<div class="mh-f mh-path" data-f="choose-path"><img src="{A}hero-choose-path.webp" alt="" width="900" height="787" decoding="async"></div>'
            f'<div class="mh-f mh-modal" data-modal>{guided}{masks}</div>'
            f'<div class="mh-f mh-chart" data-f="chart"><img src="{A}hero-chart.webp" alt="" width="1400" height="583" decoding="async"></div>'
            f'{pills}</div>'
            '<button type="button" class="pm-btn pm-btn--secondary pm-btn--icon pm-btn--sm mh-toggle" aria-pressed="false" aria-label="Pause animation" data-mh-toggle hidden>'
            f'<span class="mh-ic" data-ic="pause">{I["pause"]}</span><span class="mh-ic" data-ic="play" hidden>{I["play"]}</span></button></div>\n')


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
.mh-q__who .pm-icon { width: 1.3cqw; height: 1.3cqw; }
.mh-q__t { margin: 0; font-size: 2.05cqw; line-height: 1.35; font-weight: var(--weight-medium); letter-spacing: -.01em; color: #0F1726; }
.mh-c { font-style: normal; position: relative; }
/* Caret: solid while typing, blinking once the line is done, then gone */
.mh-c.is-caret::after { content: ""; position: absolute; right: -.08em; top: .12em; bottom: .08em; width: .09em; border-radius: 1px; background: #1F5BFF; }
.mh-q.is-done .mh-c.is-caret::after { animation: mh-blink 1s steps(1) infinite; }
@keyframes mh-blink { 50% { opacity: 0; } }
.mh-ph { border-radius: .3cqw; padding: 0 .15em; margin: 0 -.15em; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
/* Lit phrases take their chip's colours from the product: metric cobalt, date range red, filter green */
.mh-ph.is-lit.mh-ph--m { background: #E6EEFF; box-shadow: inset 0 -.18cqw 0 #1F5BFF; }
.mh-ph.is-lit.mh-ph--d { background: #FDECEC; box-shadow: inset 0 -.18cqw 0 #E5484D; }
.mh-ph.is-lit.mh-ph--f { background: #E7F6EC; box-shadow: inset 0 -.18cqw 0 #1F9D55; }
/* Frames: white product screens, lifted off the blue */
.mh-f { position: absolute; opacity: 0; border-radius: .9cqw; box-shadow: 0 .3cqw .8cqw rgb(0 0 0 / 10%), 0 2cqw 5cqw rgb(4 30 110 / 32%); }
.mh-f img, .mh-g { position: absolute; inset: 0; width: 100%; height: 100%; display: block; border-radius: inherit; }
.mh-path { z-index: 1; left: 50cqw; top: 6cqw; width: 34cqw; aspect-ratio: 900 / 787; }
.mh-modal { z-index: 1; left: 41cqw; top: 4cqw; width: 52cqw; aspect-ratio: 1200 / 1138; }
.mh-g { opacity: 0; }
.mh-chart { z-index: 2; left: 38cqw; top: 9.5cqw; width: 57cqw; aspect-ratio: 1400 / 583; opacity: 1; }
.mh-mask { position: absolute; z-index: 1; background: #FFFFFF; }
/* Flying phrases: they leave the card as the phrase and land as the chip */
.mh-pill { position: absolute; z-index: 4; left: 0; top: 0; display: flex; align-items: center; justify-content: center; white-space: nowrap; opacity: 0;
  border-radius: 999px; background: #FFFFFF; font-weight: var(--weight-medium); color: #0F1726; pointer-events: none;
  box-shadow: 0 .4cqw 1.2cqw rgb(4 30 110 / 30%); }
.mh-pill--m { box-shadow: inset 0 0 0 .15cqw #1F5BFF, 0 .4cqw 1.2cqw rgb(4 30 110 / 30%); }
.mh-pill--d { box-shadow: inset 0 0 0 .15cqw #E5484D, 0 .4cqw 1.2cqw rgb(4 30 110 / 30%); }
.mh-pill--f { box-shadow: inset 0 0 0 .15cqw #1F9D55, 0 .4cqw 1.2cqw rgb(4 30 110 / 30%); }
/* Phones and narrow columns: a square stage, the need on top, the frames below it */
@container (max-width: 767px) {
  .mh-q { left: 5cqw; top: 5cqw; width: 90cqw; padding: 3.4cqw 4cqw 4cqw; border-radius: 2.4cqw; }
  .mh-q__who { font-size: 3cqw; margin-bottom: 1.4cqw; gap: 1.4cqw; } .mh-q__who .pm-icon { width: 3.2cqw; height: 3.2cqw; }
  .mh-q__t { font-size: 4.6cqw; }
  .mh-path { left: 8cqw; top: 33cqw; width: 84cqw; }
  .mh-modal { left: 4cqw; top: 32cqw; width: 92cqw; }
  .mh-chart { left: 4cqw; top: 40cqw; width: 92cqw; }
  .mh-f { border-radius: 1.8cqw; }
}
.mh-toggle { position: absolute; right: var(--space-3); bottom: var(--space-3); z-index: 5; }
"""

JS = r"""
  // Mensio hero: one 14s clock; render(t) sets every element, so Pause holds the exact frame. Plays only in view.
  (function () {
    var hero = document.querySelector('[data-mh]'); if (!hero) return;
    var btn = document.querySelector('[data-mh-toggle]'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var T = 14000, FINAL = 12600;
    var chars = [].slice.call(hero.querySelectorAll('.mh-c')), card = hero.querySelector('.mh-q'), caret = null, modal = hero.querySelector('[data-modal]');
    var path = hero.querySelector('[data-f="choose-path"]'), chart = hero.querySelector('[data-f="chart"]');
    var g = {}; [].forEach.call(hero.querySelectorAll('.mh-g'), function (e) { g[e.dataset.f] = e; });
    var ph = {}, pill = {}, mask = {};
    ['m', 'd', 'f'].forEach(function (k) { ph[k] = hero.querySelector('[data-ph="' + k + '"]'); pill[k] = hero.querySelector('[data-pill="' + k + '"]'); mask[k] = hero.querySelector('[data-mask="' + k + '"]'); });
    // When each phrase flies (ms) and when its frame shows
    var FLY = { m: [3150, 3800], d: [5050, 5700], f: [6950, 7600] };
    var STEPS = ['metrics', 'date-range', 'filters', 'review'];
    var WIN = { 'metrics': [2900, 5000], 'date-range': [4800, 6900], 'filters': [6700, 8800], 'review': [8600, 10300] };
    function cl(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
    function ease(v) { return v < .5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2; }
    function win(t, a, b, f) { f = f || 300; return Math.min(cl((t - a) / f), cl((b - t) / f)); }
    function rel(el) { var r = el.getBoundingClientRect(), h = hero.getBoundingClientRect(); return { x: r.left - h.left, y: r.top - h.top, w: r.width, h: r.height }; }
    function render(t) {
      // Typing: a character every 30ms from 0.3s, each fading in over 45ms; the caret sits on the last settled one, blinks, then goes
      var CH = 30, T0 = 300, n = chars.length, done = T0 + n * CH, out = t >= 13700;
      chars.forEach(function (c, i) { c.style.opacity = out ? 0 : cl((t - T0 - i * CH) / 45); });
      var ci = Math.max(0, Math.min(n - 1, Math.floor((t - T0) / CH) - 1)), cn = t >= T0 && t < 2800 && !out ? chars[ci] : null;
      if (cn !== caret) { if (caret) caret.classList.remove('is-caret'); if (cn) cn.classList.add('is-caret'); caret = cn; }
      card.classList.toggle('is-done', t >= done);
      ['m', 'd', 'f'].forEach(function (k) { ph[k].classList.toggle('is-lit', t >= FLY[k][0] && t < 13700); });
      var pin = ease(cl((t - 1700) / 450));
      path.style.opacity = t < 3300 ? pin : 0; path.style.transform = 'translateY(' + (1 - pin) * 2 + 'cqw)';
      var min = ease(cl((t - 2900) / 400)), mout = ease(cl((t - 10000) / 350)), mo = t < 2900 || t >= 10350 ? 0 : min * (1 - mout);
      modal.style.opacity = mo;
      modal.style.transform = 'translateY(' + (1 - min) * 1.5 + 'cqw) scale(' + (1 - .05 * mout) + ')';
      STEPS.forEach(function (n, i) {
        var a = WIN[n][0], next = STEPS[i + 1], gone = next ? WIN[next][0] + 260 : Infinity;
        g[n].style.opacity = i === 0 ? (t < gone ? 1 : 0) : (t < a || t >= gone ? 0 : ease(cl((t - a) / 260)));
      });
      ['m', 'd', 'f'].forEach(function (k) {
        var a = FLY[k][0], b = FLY[k][1];
        mask[k].style.opacity = t < b ? 1 : 1 - cl((t - b) / 150);
        var p = pill[k];
        if (t < a - 50 || t > b + 250 || !mo) { p.style.opacity = 0; return; }
        var s = rel(ph[k]), e = rel(mask[k]), v = ease(cl((t - a) / (b - a)));
        var x = s.x + (e.x - s.x) * v, y = s.y + (e.y - s.y) * v, w = s.w + (e.w - s.w) * v, hh = s.h + (e.h - s.h) * v;
        var lift = Math.sin(Math.PI * v) * -0.06 * hero.clientWidth;
        p.style.left = x + 'px'; p.style.top = (y + lift) + 'px'; p.style.width = w + 'px'; p.style.height = hh + 'px';
        p.style.fontSize = (hh * .5) + 'px'; p.style.opacity = t <= b ? cl((t - a + 50) / 120) : 1 - cl((t - b) / 250);
      });
      var co = win(t, 10000, 13700, 400); chart.style.opacity = co; chart.style.transform = 'translateY(' + (1 - cl((t - 10000) / 500)) * 2 + 'cqw) scale(' + (.97 + .03 * cl((t - 10000) / 500)) + ')';
    }
    hero.mhRender = render;  // lets a frame be checked by hand
    if (still) { render(FINAL); return; }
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
