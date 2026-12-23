"""Mensio hero and landing card (Serena, 2026-12-01): "Say it, then build it", on the same laptop as the OmniSynkAI and
QA platform heroes (58 x 35.85 units; lid, silver rim, 16:10 screen, base). Inside the screen: the empty Data Explorer
(No Chart Data); Edit Chart is pressed and it dims as Guided Setup opens over it on Metrics, and a camera moves in so the chips and each step read: Metrics, Date range,
Data Grouping, Filters, Review. On Review the camera pans down to the footer and Save & Fetch is pressed; it pulls back
as the modal closes and the chart page appears (the empty state with the finished trend line card in its chart slot).

The brand partner's request is overlaid on the laptop's lower-left edge (not floating beside it): it types itself, and
as each step comes up the phrase it answers gets a marker sweep in its chip's colours (media value cobalt, the last 30
days red, Brand A green); the chip then fades in on the modal with a faint halo. Data Grouping (Brands) has no phrase,
so its orange chip just appears.

One clock (window.mhRig: render(t) sets every frame). Case-study hero: opens on the final frame, then loops while in view, Pause/Play (WCAG 2.2.2).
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
              f'<div class="md-page" data-page><img class="md-bg" src="{base}hero-empty-state.webp" alt="" width="1440" height="1024" decoding="sync" fetchpriority="high">'
              '<span class="md-page__slot"></span>'
              f'<img class="md-page__card" src="{base}hero-chart.webp" alt="" width="1400" height="583" decoding="sync" fetchpriority="high"></div>'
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
    device = _device(base).replace(' fetchpriority="high"', '')  # an Up next card sits far down the page: no head start
    return f'<div class="mh mh--card" data-mhc aria-hidden="true">{device}</div>'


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
/* The opening frame is never blank: tiny inline copies sit behind the two pictures it needs until those have loaded */
.md-page .md-bg { background: url("data:image/jpeg;base64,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PPanYVzYC7SSMDJyfrSFA3DYI96xd+tg4EcRx33da0oTK0StMArkfMByAaLBctjilqCiiwXP/9P249KcaaelONMBKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAD900ncUp+6aTuKQFOXULaCUwyEhhjsTnNJ/aVrllBJKdRj3xViVinzKhbntTI2Lt80ZXPUnFAFb+17H+8fyNaKOsiCRejDIo2LS496AFoppyBkZNKue9AH//1Pbj0pxpp6U40wEooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAP3TSE4waU/dNNYZwKAEMkeeetIZIx1IqhPpNrczGeQNuIwcMR7U06Paldh3Yzu+8euMU9BGluTpS5WshdDtVIYM+Qc/ePbtWtsNGgC5Wl3KOlN2GjYaNAP//V9uPSnGmnpTjTASiiigAooooAKKKKACiiigAooooAKKKKACiik/CgBaKTn0o59KAFoqF3IbA7VIp3KDTsFx1FFFIAooooAKKKKACiiigAooooAKKKKAA/dNITjBNKfummsM4oAduFG4VlXGmNPOZxNImRjap46Y/pTTpbldvnycNuBzyOCP607IRr7hRuFYx0qTHFzLn1zV63t3gQqzl8nILdh6UWQFvcKNwqPaaNposgP//W9uPSnGmnpTjTASiiigAooooAKKKKACiiigAooooAKKKKAIpG24A705mIYL602Vc4I7U2TPmLiqQixTFcMSB2qPexl2j8qbGWDN3pWC5M6qeTTqiDFo2JpYjlOaLASUUUUhhRRRQAUUUUAFFFFABRRRQAUUUUAB+6aTuKU/dNJ3FIClPPfRysIYg6DGDnH1pnn6jt3eUuQ2Nueox1/Orcqyn/AFZAOe9JGJgf3jAj2FADbWW4kVjcoIyDgAHOR61ayKTIoyKAFyKKaenHBpVoA//X9uPSnGmnpTjTASiiigAooooAKKKKACiiigAooooAKKKa5KoWAyQM4oAU9Kay7mDelZMepzvGxa3dGUA89OoB/Lr+FH9qzZCG2k3HOMdOOnPvQBqHCvvwaaGRSTzzWZLqk0TMv2d26Y2+6g81J/aTEK32d8MzL9MED9c07iL4ZdhRcnNSou1QKxX1aSEt5lu5VSRlfbP+FSwao0s6wNBIhY4BPTuf5ChsDXooopDCiiigAooooAKKKKACiiigAooooAD900ncUp+6aTuKQD6KKKACiiigAooooA//0Pbj0pxpp6U40wEooooAKKKKACiiigAooooAKKKKAIJTcBv3QBGO9N3XW3JRc8cZqzRQBV82fGAE3A9M0CS57qv4GnvbQyMWZck1Bc/YrWEzXLCNAMFifWmld2QnpuSNJchzhV259e1I0tyMlVUjPHNY39reHf8An4Xn604av4extFwmM57/AErX2FT+V/cR7SPc2DJcBQNq5JweeKTzLonhF496eLeBkGBleo59akjiSIYjGBWJoRB7koDsAbPr2qaMuVzIAD7U+igAooooAKKKKACiiigAooooAKKKKAA/dNJ3FKfumk7ikA+iiigAooooAKKKKAP/0fbj0pxpp6U40wEooooAKKKKACiiigAooooAKKKKACiiigArnfE9lc32l+VapvdZFbb6gV0VFXSqOE1NdCZxUouLPHm0fVTjFgRznt/jTX0TVnUqtiVJ78f417HRXpLNJ/yr8f8AM5Pqce5Wsongs4YZPvJGqn6gYqzRRXlt3dzsStoFFFFIYUUUUAFFFFABRRRQAUUUUAFFFFAAfumk7ilP3TSdxSAfRRRQAUUUUAFFFFAH/9L249KcaaelONMBKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAD900ncUp+6aTuKQD6KKKACiiigAooooA/9P249KcaaelONMBKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAD900ncUp+6aTuKQD6KKKACiiigAooooA/9T249KcaaaXJpgFFGTRk0gCijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaACijJoyaAA/dNJ3FByRijuKAH0UUUAFFFFABRRRQB//9X2+iiimAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUncUtJ3FAD6KKKQBRRRQAUUUUAf//Z") 0 0 / 100% 100% no-repeat; }
.md-page__card { background: url("data:image/jpeg;base64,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") 0 0 / 100% 100% no-repeat; }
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
    var user = false, inView = false, start = null, at = rig.FINAL, raf = 0, ready = false;  // opens on the finished chart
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
    render(at);
    Promise.all([].map.call(hero.querySelectorAll('img'), function (i) { return i.decode ? i.decode().catch(function () {}) : 0; }).concat(new Promise(function (r) { setTimeout(r, 900); }))).then(function () { ready = true; sync(); });  // hold the finished chart a beat, then loop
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
