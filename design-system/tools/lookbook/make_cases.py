"""The published case studies: the lookbook's voice over the builders' pages, with the page-turn transition.

The case-study builders (casestudy.py, casestudy_procense.py, casestudy_omnisynkai.py, casestudy_apple_public.py) write
<project>/base.html (git-ignored). This reads each one, restyles it (editorial type, colour plates, play-once motion,
the cross-document view transition (VT, below) that the landing's panels open into) and writes the published
<project>/index.html. The unlocked Apple page is encrypted into apple/locked/. Rerun after rebuilding a case study:

    python3 design-system/tools/lookbook/make_cases.py

(Promoted from prototypes/lookbook-3 on 2026-12-10: the pages were first built there, two folders below the root, and
are still assembled with those paths; to_site() re-points them for <project>/index.html at the end.)
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
PROJECTS = ['mensio', 'procense', 'omnisynkai', 'apple']
LOOK_ID = {'mensio': 'w-mensio', 'procense': 'w-procense', 'omnisynkai': 'w-omni', 'apple': 'w-apple'}
BACK_ID = {'mensio': 'work-mensio', 'procense': 'work-procense', 'omnisynkai': 'work-omni', 'apple': 'work-apple'}

# What morphs, per page: the lookbook panel's colour field grows into the hero's stage and its device flies into the
# hero's device (Mensio's request card too). Names are set only while a transition to or from the lookbook runs.
STAGE = {'mensio': '.mh-wrap .mh', 'procense': '.cs-hero-well', 'omnisynkai': '.cs-hero-well', 'apple': '.cs-hero-well'}
DEVICE = {'mensio': '.mh-wrap .md', 'procense': '.cs-hero-well .ph-obj', 'omnisynkai': '.oh-wrap .od', 'apple': '.aq-wrap .aq-lap'}
ANIM = {'procense': 'ph', 'omnisynkai': 'oh', 'apple': 'aq'}  # CSS-timeline heroes: without "<x>--anim" they show the final frame

VT = """<style>/* page-turn transition (prototype; the lookbook carries the same block) */
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
  ::view-transition-group(vt-stage), ::view-transition-group(vt-device), ::view-transition-group(vt-req) { animation-duration: .85s; animation-timing-function: cubic-bezier(.7, 0, .2, 1); }
  ::view-transition-old(vt-stage), ::view-transition-new(vt-stage) { height: 100%; object-fit: cover; }
  ::view-transition-old(vt-device), ::view-transition-new(vt-device) { height: 100%; object-fit: contain; }
  ::view-transition-old(root) { animation: vt-out .4s cubic-bezier(.4, 0, 1, 1) both; }
  ::view-transition-new(root) { animation: vt-in .5s cubic-bezier(0, 0, .2, 1) .35s both; }
  @keyframes vt-out { to { opacity: 0; } }
  @keyframes vt-in { from { opacity: 0; transform: translateY(16px); } }
}
html.vt-on %(stage)s { view-transition-name: vt-stage; }
html.vt-on %(device)s { view-transition-name: vt-device; }%(req)s
</style>
<script>
/* name the hero's stage and device only for a transition to or from the lookbook */
(function () {
  var CSX = /\\/(mensio|procense|omnisynkai|apple)\\/(index\\.html)?([#?]|$)/;
  function isLB(u) { return !!u && /\\/(index\\.html)?([#?]|$)/.test(u) && !CSX.test(u); }  /* the landing: the site root */
  function fromOrTo(e) { var a = e.activation || (window.navigation && navigation.activation); if (!a) return false;
    return isLB(a.from && a.from.url) || isLB(a.entry && a.entry.url); }
  /* arriving from the lookbook: the hero starts on the frame the panel left on */
  var a = window.navigation && navigation.activation;
  window.__fromLb = !!(a && a.from && isLB(a.from.url));
  addEventListener("pagereveal", function (e) { if (e.viewTransition && fromOrTo(e)) { document.documentElement.classList.add("vt-on"); e.viewTransition.finished.then(function () { document.documentElement.classList.remove("vt-on"); }); } });
  /* arrived from the lookbook: once the page has turned, tell the hero it may play (see REPLAY) */
  addEventListener("pagereveal", function (e) { if (!window.__fromLb) return; var go = function () { window.__lbArrived ? window.__lbArrived() : (window.__lbArrivedPending = true); };
    if (e.viewTransition) e.viewTransition.finished.then(go, go); else go(); });
  /* leaving for the lookbook, the hero flies into its panel only when the book opens on that panel (Back, Work);
     the name opens the cover, so the page simply turns */
  function toPanel(e) { var a = e.activation; if (!a || !a.entry) return true;
    return a.navigationType === "traverse" || /#(w-[a-z]+|work)$/.test(a.entry.url) || !isLB(a.entry.url); }
  addEventListener("pageswap", function (e) {
    if (!e.viewTransition || !fromOrTo(e) || !toPanel(e)) return;
    document.documentElement.classList.add("vt-on");
    %(hold)s  // leave on the final frame, the one the panel rests on
  });
  addEventListener("pageshow", function (e) { if (e.persisted) document.documentElement.classList.remove("vt-on"); });
})();
</script>
"""
# The lookbook's serif (Instrument Serif) for the case study's title, section headings and stat figures, so the pages read as part of the book
SERIF = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=swap">
<style>/* lookbook voice: titles in the serif */
html .cs-title, html .cs-h2, html .pr-tl__h, html .cs-tldr__h, html .pm-stats__value { font-family: "Instrument Serif", Georgia, serif; font-weight: 400; font-stretch: normal; letter-spacing: -.01em; }
html .cs-title { font-size: calc(var(--type-display-lg) * 1.2); line-height: 1.04; }
html .cs-h2, html .pr-tl__h, html .cs-tldr__h { font-size: clamp(30px, 2.7vw, 40px); line-height: 1.08; }  /* the serif sets smaller than the sans: one step up */
html .pm-stats__value { font-size: calc(var(--type-display-lg) * 1.2); line-height: 1; }
html .pm-stats--sm .pm-stats__value { font-size: calc(var(--type-h2) * 1.3); line-height: 1; }
</style>
"""
# Arriving from the lookbook, a CSS-timeline hero starts on the frame the panel left on (so the morph lands); a beat after the
# page has turned it fades its device out and plays from the start, as it does when the page is opened directly.
REPLAY = """<script>
(function () {
  var h = document.querySelector("[data-%(k)s]"), dev = document.querySelector("%(dev)s");
  if (!h || !window.__fromLb || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  window.__lbArrived = function () {
    window.__lbArrived = function () {};
    setTimeout(function () {
      var el = dev || h, out = el.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 280, easing: "ease-in", fill: "forwards" });
      out.finished.then(function () {
        h.classList.remove("%(k)s--anim"); void h.offsetWidth; h.classList.add("%(k)s--anim");
        el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 360, easing: "ease-out" }); out.cancel();
      });
    }, 700);
  };
  if (window.__lbArrivedPending) window.__lbArrived();
})();
</script>
"""
HOLD = {
    'mensio': 'var h = document.querySelector("[data-mh]"); if (h) { h.__hold = true; if (h.mhRender) h.mhRender(12000); }',
}
for p, k in ANIM.items():
    HOLD[p] = 'var h = document.querySelector("[data-%s]"); if (h) h.classList.remove("%s--anim");' % (k, k)

# Mensio's hero is a JS rig: hold it on its final frame while leaving, and start from that frame when arriving.
MENSIO_PATCH = [('    function frame(now) { if (start === null) start = now - at;', '    function frame(now) { if (hero.__hold) { render(rig.FINAL); raf = 0; return; } if (start === null) start = now - at;'), ('      var run = ready && inView && !user && !document.hidden;', '      var run = ready && !hero.__wait && inView && !user && !document.hidden;'), ("    render(0);\n    Promise.all([].map.call(hero.querySelectorAll('img')", "    var fromLb = !!window.__fromLb;\n    if (fromLb && !still) { at = rig.FINAL; ready = false; setTimeout(function () { hero.__wait = false; sync(); }, 900); hero.__wait = true; }\n    render(at);\n    Promise.all([].map.call(hero.querySelectorAll('img')")]


def to_site(s):
    """Re-point a page assembled for prototypes/lookbook-3/<project>.html to its home, <project>/index.html: one folder
    up instead of two, the landing at the root, and the other case studies in their own folders."""
    s = s.replace('"../../', '"../').replace("'../../", "'../").replace('(../../', '(../')
    s = re.sub(r'href="index\.html', 'href="../index.html', s)
    s = re.sub(r'href="(%s)\.html' % '|'.join(PROJECTS), r'href="../\1/index.html', s)
    assert 'lookbook-3' not in s and '"../../' not in s
    return s


def build(p):
    s = open(os.path.join(ROOT, p, 'base.html'), encoding='utf-8').read()
    s = s.replace('"../index.html#' + BACK_ID[p], '"index.html#' + LOOK_ID[p])  # All work -> the lookbook, open on this spread
    s = s.replace('"../index.html', '"index.html')
    for q in PROJECTS:
        s = s.replace('"../%s/index.html' % q, '"%s.html' % q)  # next reads -> the lookbook's copies
    s = s.replace('"../', '"../../').replace('(../', '(../../')  # sibling projects' files, from two folders down
    s = s.replace('"assets/', '"../../%s/assets/' % p).replace('(assets/', '(../../%s/assets/' % p)
    s = s.replace("'locked/", "'../../%s/locked/" % p)  # Apple's owner unlock
    req = '\nhtml.vt-on .mh-wrap .mh-q { view-transition-name: vt-req; }' if p == 'mensio' else ''
    vt = VT.replace('%(stage)s', STAGE[p]).replace('%(device)s', DEVICE[p]).replace('%(hold)s', HOLD[p]).replace('%(req)s', req)
    assert s.count('<link rel="canonical"') == 1, p
    s = s.replace('<link rel="canonical"', vt + SERIF + '<link rel="canonical"', 1)
    if p == 'mensio':
        for a, b in MENSIO_PATCH:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
    else:
        k = ANIM[p]
        a = '<script>(function(h){if(h&&!matchMedia('
        assert s.count(a) == 1 and ('h.classList.add("%s--anim")' % k) in s, p
        s = s.replace(a, '<script>(function(h){if(h&&!window.__fromLb&&!matchMedia(')
    if p in ANIM:  # the hero's player sets up even without the animation class, so adding it after the page turn starts it
        a = "document.querySelector('[data-%s].%s--anim')" % (ANIM[p], ANIM[p])
        assert s.count(a) == 1, (p, 'player')
        s = s.replace(a, "(matchMedia('(prefers-reduced-motion: reduce)').matches ? null : document.querySelector('[data-%s]'))" % ANIM[p])
    if p in ANIM:  # the one-shot heroes: after the page turn lands on the final frame, fade the device and play from the start
        s = s.rstrip() + '\n' + REPLAY.replace('%(k)s', ANIM[p]).replace('%(dev)s', DEVICE[p])
    s = editorial(p, s)
    s = to_site(s)
    if p == 'omnisynkai':  # The problem's heading pins only beside its first rows: the text sits in a block that ends at the v3 figure
        a = re.search(r'<h2 class="cs-h2" id="h-problem">.*?Sellers were spending their time, or their money, just to list products\.</h2>', s)  # may open with the section's question
        assert a, 'problem h2'
        a = a.group(0)
        s = s.replace(a, a.replace('products.</h2>', 'products.</span></h2>').replace('id="h-problem">', 'id="h-problem"><span class="cs-h2__pin">'))
    s = finish(p, s)
    open(os.path.join(ROOT, p, 'index.html'), 'w', encoding='utf-8').write(s)
    print('ok: %s/index.html' % p)
    return s


# Accessibility pass (Serena, 2026-12-23), on every case study
A11Y_CSS = """<style>
html[data-theme="dark"]:not(#lb-x):not(#lb-y) body .cs-view.cs-view .pr-flow__risk { color: #F0A08C !important; }  /* was 2.7:1 on the dark card */
html[data-theme="dark"]:not(#lb-x):not(#lb-y) body .cs-view.cs-view .om-stage .pr-flow__risk { color: #A99BFF !important; }
@media (prefers-color-scheme: dark) {
  html:not([data-theme="light"]):not(#lb-x):not(#lb-y) body .cs-view.cs-view .pr-flow__risk { color: #F0A08C !important; }
  html:not([data-theme="light"]):not(#lb-x):not(#lb-y) body .cs-view.cs-view .om-stage .pr-flow__risk { color: #A99BFF !important; }
}
/* small text buttons and the tour's bars keep their look but take a bigger tap area */
.cs-view .pm-btn--xs:not(.pm-btn--icon), .cs-view .ms-os__bar { position: relative; }
.cs-view .pm-btn--xs:not(.pm-btn--icon)::after, .cs-view .ms-os__bar::after { content: ""; position: absolute; inset: -12px 0; }
/* Back to top steps aside while the Up next panel is under it */
html.at-next .cs-top { visibility: hidden !important; }
</style>
"""
A11Y_JS = """
<script>
(function () { var n = document.querySelector('.cs-next'); if (!n || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (es) { document.documentElement.classList.toggle('at-next', es[es.length - 1].isIntersecting); }, { rootMargin: '0px 0px -80px 0px' }).observe(n); })();
</script>
"""


def _heading_levels(s):
    """An h4 straight under an h2 (sized for looks) is announced as level 3, so screen readers don't meet a skipped level."""
    parts = re.split(r'(<(?:script|style)\b.*?</(?:script|style)>)', s, flags=re.S); prev = [1]
    def f(m):
        n = int(m.group(1))
        if n == 4 and prev[0] in (2, 34) and 'aria-level' not in m.group(0):
            prev[0] = 34
            return m.group(0)[:3] + ' aria-level="3"' + m.group(0)[3:]
        prev[0] = n
        return m.group(0)
    return ''.join(x if i % 2 else re.sub(r'<h([1-6])\b[^>]*>', f, x) for i, x in enumerate(parts))


def finish(p, s):
    """The shared rhythm, atoms, even sizes and typefaces; the unlocked Apple page goes through it too."""
    s = _heading_levels(s.replace('<link rel="canonical"', A11Y_CSS + '<link rel="canonical"', 1)).rstrip() + A11Y_JS
    m = '<meta charset="utf-8">'  # the favicon: the wordmark's S on the card holder's cobalt (Serena, 2026-12-22)
    s = s.replace(m, m + '\n<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">\n<link rel="icon" href="../favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="../apple-touch-icon.png">', 1)
    if p in RHYTHM:
        m = '<meta charset="utf-8">'
        s = s.replace(m, m + '\n<style>' + RHYTHM[p] + '</style>', 1)
    if p in ATOM_PAGES and p != 'mensio':  # the same block reveal and reading-progress line as Mensio, from its own script
        src = open(os.path.join(ROOT, 'design-system/tools/previews/src/mensio_parts.py'), encoding='utf-8').read()
        js = re.search(r"  // Scroll reveal and reading progress.*?\n  \}\)\(\);\n", src, re.S).group(0).replace("'is-in'", "'rv-in'")  # its own class: OmniSynkAI's figures use is-in for their own draw-in
        s = s.rstrip() + '\n<script>\n' + js + '</script>\n'
    if p in EVEN_SIZES:  # text sizes on the 2px scale only (Serena, 2026-12-15): every odd px size in a font or font-size declaration moves to its even neighbour
        def _even(m):
            v = float(m.group(2))
            e = EVEN_MAP.get(v, 2 * round(v / 2))
            return m.group(1) + ('%d' % e) + 'px'
        s = re.sub(r'(font(?:-size)?\s*:\s*(?:[a-z-]+\s+)*?(?:\d{3}\s+)?)(\d+(?:\.\d+)?)px', _even, s)
        m = '<meta charset="utf-8">'
        s = s.replace(m, m + '\n<style>html:not(#lb-even), html:not(#lb-even) body { --type-label: 0.75rem; --type-micro: 0.75rem; --type-caption: 0.75rem; --type-body-lg: 1.125rem; --type-h3: 1.5rem; --type-h4: 1.125rem; }</style>', 1)
    if p in SERIF_TRIAL:
        fam, url, css = SERIF_TRIAL[p][:3]
        for old in ('"Source Serif 4"', "'Source Serif 4'", '"Instrument Serif"', "'Instrument Serif'"):
            s = s.replace(old, old[0] + fam + old[0])
        if len(SERIF_TRIAL[p]) > 3:  # a heavier serif weight for every 400 shorthand on the page (Serena: Newsreader a bit heavier)
            s = re.sub(r'\b400( [0-9.]+px(?:/[0-9.]+)? "%s")' % fam, r'%d\1' % SERIF_TRIAL[p][3], s)
        m = '<meta charset="utf-8">'
        s = s.replace(m, m + '\n<link rel="stylesheet" href="%s">\n<style>%s</style>' % (url, css), 1)
    if p in SANS_TRIAL:  # a sans trial on one page (Serena, 2026-12-15): every Instrument Sans becomes the trial face
        fam, url = SANS_TRIAL[p]
        s = s.replace('"Instrument Sans"', '"%s"' % fam).replace("'Instrument Sans'", "'%s'" % fam)
        m = '<meta charset="utf-8">'
        assert s.count(m) >= 1, p
        s = s.replace(m, m + '\n<link rel="stylesheet" href="%s">\n<style>:root { --font-sans: "%s", sans-serif; --font-meta: "%s", sans-serif; }%s</style>' % (url, fam, fam, TRIAL_CSS.get(fam, '')), 1)
    if p in SANS_TRIAL and p in SERIF_TRIAL:
        # Drop the font files the trials replaced (Serena, 2026-12-17): once no CSS names a family, its Google Fonts link goes.
        for fam, key in (('Instrument Sans', 'Instrument+Sans'), ('Instrument Serif', 'Instrument+Serif'), ('Source Serif 4', 'Source+Serif+4')):
            if re.search(r'["\']%s["\']' % fam, s):
                continue  # still named somewhere: keep its file
            s = re.sub(r'<link[^>]*href="https://fonts\.googleapis\.com/css2\?family=%s[^"]*"[^>]*>\n?' % re.escape(key), '', s)
    if re.search(r'class="[^"]*\bph-hw\b', s) and 'family=Caveat' not in s:  # the Procense card's handwriting (Up next) needs Caveat on every page that shows it
        m = '<meta charset="utf-8">'
        s = s.replace(m, m + '\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600&display=swap">', 1)
    return s


# ---- the lookbook's voice at the case study's opening and ending ----
# Opening: the lookbook's masthead (sticky, on paper), the hero full-bleed in the spread's colour, a tracked-caps
# eyebrow in place of the badges, and the facts set as a credits block. Ending: "Next", the next project's spread as
# it is in the book (colour, device, serif title, stat), which turns the page into that case study with the same
# morph as the lookbook; then the contents row and the lookbook's colophon.
BOOK = ['mensio', 'apple', 'omnisynkai', 'procense']
# the next spread: the next project in the book that this page has the device art for (Apple's laptop lives only in the book)
NEXT = {'mensio': 'omnisynkai', 'apple': 'procense', 'omnisynkai': 'procense', 'procense': 'mensio'}
SHOT = {'mensio': 'mensio', 'procense': 'procense', 'omnisynkai': 'omni'}
INFO = {  # name, kinds, year, the spread's line, stat, stat label, colour (the lookbook's :root fields)
    'mensio': ('Mensio', 'Web', '2026', 'Self-serve charts for customers, no analyst needed.', '~10 min', 'from question to chart, projected',
               'linear-gradient(150deg, #175CFF, #206CFD 45%, #3693F9)'),
    'apple': ('Apple', 'Internal tool', '2025', 'Simpler report creation for internal QA teams.', '30%', 'projected lift in adoption',
              'radial-gradient(90% 70% at 70% 10%, #3A3A3E, transparent 70%), #0E0E10'),
    'omnisynkai': ('OmniSynkAI', 'AI · Web', '2024', 'AI autofill that turns a blank listing into a finished one.', '60%', 'less time per listing',
                   'linear-gradient(150deg, #4745B0, #5B43E8 40%, #755CFB 70%, #9B94E0)'),
    'procense': ('Procense', 'Tablet', '2023', 'Paper batch records, rebuilt as one guided tablet flow.', '10%', 'faster batches at a Procense customer',
                 'radial-gradient(120% 90% at 80% 0%, #2B5A93, transparent 60%), #1B2026'),
}
# Phase 2: each study's diagrams take its project colour instead of the system cobalt (light theme; every value >= 4.5:1 on the paper and the plates)
ACC = {'mensio': '#1450DC', 'procense': '#2B5A93', 'omnisynkai': '#5B43E8', 'apple': '#4A4F57'}
BACK_ANCHOR = {'mensio': 'w-mensio', 'procense': 'w-procense', 'omnisynkai': 'w-omni', 'apple': 'w-apple'}

ED_CSS = """<script>/* arriving from another case study's Next spread: the hero starts on its final frame, as from the book */
(function () { var a = window.navigation && navigation.activation, f = a && a.from && a.from.url || "", here = location.pathname.split("/").pop();
  var CSX = /\\/(mensio|procense|omnisynkai|apple)\\/(index\\.html)?([#?]|$)/, m = CSX.exec(f), h = CSX.exec(location.href);
  if (m && (!h || m[1] !== h[1]) && a.navigationType === "push") window.__fromLb = window.__fromCs = true; })();
</script>
<style>/* lookbook voice: masthead, opening and ending (prototype; make_cases.py) */
html { overflow-x: clip; scroll-padding-top: 80px; }
.lb-caps { font-family: "Instrument Sans", sans-serif; font-weight: 400; font-size: 12px; line-height: 1.4; letter-spacing: .16em; text-transform: uppercase; }
/* masthead: the lookbook's, on paper */
.lb-mast { position: sticky; top: 0; z-index: 40; height: 64px; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 16px;
  padding: 0 clamp(16px, 2.6vw, 40px); color: var(--color-text-primary); background: color-mix(in srgb, var(--color-bg-canvas) 92%, transparent);
  backdrop-filter: blur(14px) saturate(1.3); -webkit-backdrop-filter: blur(14px) saturate(1.3); transition: box-shadow .4s; }
.lb-mast.is-scrolled { box-shadow: 0 1px 0 var(--color-border-subtle); }
.lb-mast a { color: inherit; text-decoration: none; }
.lb-mast nav { display: flex; gap: 26px; } .lb-mast nav a { padding: 12px 0; }
@media (hover: hover) { .lb-mast nav a:hover { text-decoration: underline; text-underline-offset: 6px; text-decoration-thickness: 1px; } }
.lb-mast__mark { font-size: 33px; line-height: 1; }
.lb-wm { display: inline-block; vertical-align: middle; width: 5.295em; height: .743em; overflow: visible; }
.lb-mast__r { justify-self: end; display: flex; gap: 18px; align-items: center; }
.lb-open { display: flex; gap: 8px; align-items: center; color: var(--color-text-secondary); }
.lb-dot { width: 7px; height: 7px; border-radius: 50%; background: #3FCB7E; }
.lb-mast #cs-theme { color: inherit; }
/* theme button (Serena, 2026-12-23): no pressed look; the icon is the mode it switches to; the tooltip shows on hover or keyboard focus only, below the bar */
.lb-mast #cs-theme .cs-theme__moon { display: inline-flex; } .lb-mast #cs-theme .cs-theme__sun { display: none; }
.lb-mast #cs-theme.is-dark .cs-theme__moon { display: none; } .lb-mast #cs-theme.is-dark .cs-theme__sun { display: block; }
.lb-mast .pm-tooltip-anchor:focus-within:not(:hover):not(:has(:focus-visible)) > .pm-tooltip, .lb-mast .pm-tooltip-anchor.is-dismissed > .pm-tooltip { visibility: hidden; opacity: 0; }
@media (max-width: 760px) { .lb-mast { grid-template-columns: auto 1fr; } .lb-mast__mark { order: -1; font-size: 27.5px; } .lb-mast nav { justify-self: end; gap: 16px; } .lb-mast__r { display: none; } }
@media (max-width: 374px) { .lb-mast nav { gap: 12px; } }
.cs-toc { top: 88px !important; }
/* under 1024px the page nav is a bar: dock it flush under the masthead, its paper running edge to edge */
@media (max-width: 1023px) { .cs-toc { top: 64px !important; z-index: 39 !important; background: var(--color-bg-canvas) !important;
  box-shadow: 0 0 0 100vmax var(--color-bg-canvas) !important; clip-path: inset(0 -100vmax) !important; } }
/* the stuck section nav on narrower screens sits on the paper, not white (the canvas token resolves to white inside the page) */
@media (max-width: 1023px) { html:not([data-theme="dark"]) body .cs-toc.cs-toc { background: #FAFAF9 !important; box-shadow: 0 0 0 100vmax #FAFAF9 !important; } }
/* opening: the hero runs edge to edge under the masthead, square, like the spread it grew from */
.cs-wrap { padding-top: 0 !important; }
.cs-hero-well { width: 100vw; max-width: none; margin-left: calc(50% - 50vw) !important; border-radius: 0; }
.cs-hero-well.pm-media, .cs-hero-well > .pm-media { border-radius: 0 !important; }  /* Mensio's stage rounds itself with a more specific rule */
.cs-kicker { margin: 0 0 var(--space-4); color: var(--color-text-secondary); }
/* the facts as a credits block: a rule, tracked caps labels */
.cs-facts { padding-top: var(--space-5); border-top: 1px solid var(--lb-hair); }
.cs-facts__list dt { margin-bottom: var(--space-2); font-size: 11px; line-height: 1.4; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); }
/* ending */
.cs-wrap { padding-bottom: 0 !important; }
.cs-end { margin-top: var(--space-24); }
.cs-end__head { display: flex; align-items: baseline; justify-content: space-between; gap: 24px; margin: 0 0 var(--space-6); }
.cs-end__k { margin: 0; font: 400 clamp(36px, 3.6vw, 56px)/1 "Instrument Serif", Georgia, serif; letter-spacing: -.01em; color: var(--color-text-primary); }
.cs-end__cue { display: inline-flex; align-items: center; gap: 8px; color: var(--color-text-secondary); }
.cs-end__cue svg { width: 14px; height: 14px; }
.cs-next { position: relative; display: block; width: 100vw; margin-left: calc(50% - 50vw); height: max(84svh, 560px); overflow: hidden; isolation: isolate; color: #fff; text-decoration: none; container: next / inline-size; }
.cs-next__bg { position: absolute; inset: 0; z-index: -3; transition: transform 1.4s cubic-bezier(.22, 1, .36, 1); }
.cs-next::after { content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none;
  background: linear-gradient(to top, rgba(6,8,12,.78) 0%, rgba(6,8,12,.45) 26%, rgba(6,8,12,0) 52%); }
.cs-next__dev { position: absolute; z-index: -2; left: 50%; top: 9%; width: min(60%, 860px); translate: -50% var(--lift, 0%); transition: translate 1.4s cubic-bezier(.22, 1, .36, 1); }
.cs-next__slot { position: relative; aspect-ratio: 16 / 10; container-type: size; }
@media (hover: hover) { .cs-next:hover .cs-next__bg { transform: scale(1.03); } .cs-next:hover .cs-next__dev { --lift: -1.2%; } }
.cs-next__txt { position: absolute; left: clamp(16px, 2.6vw, 40px); right: clamp(16px, 2.6vw, 40px); bottom: clamp(28px, 4vw, 56px); display: grid; grid-template-columns: 1fr auto; column-gap: 24px; }
.cs-next__eyebrow { grid-column: 1; margin: 0 0 14px; color: rgba(255,255,255,.72); }
.cs-next__title { grid-column: 1; margin: 0; font: 400 clamp(40px, 3.9vw, 62px)/1 "Instrument Serif", Georgia, serif; letter-spacing: -.01em; color: #fff; }
.cs-next__desc { grid-column: 1; margin: 14px 0 0; max-width: 40ch; font-size: 16px; line-height: 1.45; color: rgba(255,255,255,.82); text-wrap: pretty; }
.cs-next__stat { grid-column: 2; grid-row: 2 / span 2; align-self: start; text-align: right; }
.cs-next__stat b { display: block; font: 400 clamp(40px, 3.9vw, 62px)/1 "Instrument Serif", Georgia, serif; letter-spacing: -.01em; }
.cs-next__stat span { display: block; margin: 6px 0 0 auto; max-width: 11rem; font-size: 13px; line-height: 1.35; color: rgba(255,255,255,.7); }
.cs-next__go { display: inline-flex; align-items: center; gap: 8px; }
.cs-next__go svg { width: 14px; height: 14px; transition: translate .35s cubic-bezier(.22, 1, .36, 1); }
@media (hover: hover) { .cs-next:hover .cs-next__go svg { translate: 3px 0; } }
.cs-next:focus-visible { outline: 2px solid #fff; outline-offset: -6px; }
@media (max-width: 600px) { .cs-next__txt { grid-template-columns: 1fr; } .cs-next__stat { grid-column: 1; grid-row: auto; text-align: left; margin-top: 20px; } .cs-next__stat span { margin-left: 0; } .cs-next__dev { width: 94%; left: 53%; top: 10%; } }
/* contents: the cover's, every project with its kind and year; this one marked */
.cs-contents { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: clamp(12px, 2vw, 32px); margin-top: var(--space-12); padding-top: clamp(14px, 1.6vw, 20px); border-top: 1px solid var(--color-border-subtle); }
.cs-contents > * { display: grid; row-gap: 4px; color: var(--color-text-primary); text-decoration: none; transition: opacity .35s cubic-bezier(.22, 1, .36, 1); }
.cs-contents b { font: 400 clamp(20px, 1.8vw, 26px)/1.05 "Instrument Serif", Georgia, serif; }
.cs-contents small { font-size: 12px; color: var(--color-text-secondary); font-variant-numeric: tabular-nums; }
.cs-contents [aria-current] b { color: var(--color-text-tertiary); }
.cs-contents:has(a:is(:hover, :focus-visible)) > :not(:hover, :focus-visible) { opacity: .4; }
@media (hover: hover) { .cs-contents a:hover b { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 1px; } }
@media (max-width: 600px) { .cs-contents { grid-template-columns: repeat(2, minmax(0, 1fr)); row-gap: 20px; } }
.cs-foot { text-align: center; padding: 72px 0 48px; }
.cs-foot p { margin: 4px 0; font-size: 13px; color: var(--color-text-tertiary); }
.cs-foot .cs-foot__line { text-wrap: balance; margin: 0 0 14px; font: 400 14px/1.5 "Instrument Sans", sans-serif; color: var(--color-text-secondary); }
@media (prefers-reduced-motion: reduce) { .cs-next__bg, .cs-next__dev, .cs-next__go svg { transition: none; } }
/* Back to top: solid so figures and screens don't show through it */
html .pm-btn.cs-top { background: var(--color-bg-elevated); }
/* Back to top turns white while it floats over the next spread's colour */
html .pm-btn.cs-top.is-on-dark { color: #fff; background: rgb(255 255 255 / 12%); border-color: rgb(255 255 255 / 70%); box-shadow: none;
  backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
@media (hover: hover) { html .pm-btn.cs-top.is-on-dark:hover { background: rgb(255 255 255 / 22%); border-color: #fff; } }
html .pm-btn.cs-top.is-on-dark:focus-visible { outline-color: #fff; }
@media (prefers-reduced-motion: no-preference) { html .pm-btn.cs-top { transition: opacity var(--motion-duration-base) var(--motion-ease), transform var(--motion-duration-base) var(--motion-ease), color .3s, background-color .3s, border-color .3s; } }
/* ---- body: the book's paper, and its labels ---- */
/* paper: the lookbook's #FAFAF9 with its grain, light theme only (panels and figures stay white on it) */
:root[data-theme="light"] { --color-bg-canvas: #FAFAF9; }
@media (prefers-color-scheme: light) { :root:not([data-theme="dark"]) { --color-bg-canvas: #FAFAF9; } }
html:not([data-theme="dark"]) body { background-color: #FAFAF9 !important; }
@media (prefers-color-scheme: dark) { html:not([data-theme="light"]) body { background-color: var(--color-bg-canvas) !important; } }
html:not([data-theme="dark"]) body::before { content: ""; position: fixed; inset: 0; z-index: -1; pointer-events: none; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .35  0 0 0 0 .32  0 0 0 0 .28  .55 0 0 0 -.2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); background-size: 220px 220px; opacity: .35; }
@media (prefers-color-scheme: dark) { html:not([data-theme="light"]) body::before { display: none; } }
/* labels: the credits' tracked caps for every short wayfinding label (stat labels and card text stay sentence case) */
.cs-eyebrow, .cs-tldr__row dt, .pm-frame__index, .pr-tl__k, .pr-ig__k, .cs-sub__k, .ms-qi__k, .pm-toc__heading {
  font-family: "Instrument Sans", sans-serif !important; font-size: 11px !important; line-height: 1.5 !important; font-weight: 400 !important;
  letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
/* section labels are numbered, like chapters: "01 · OVERVIEW" */
[data-views] { counter-reset: cs-sec; }
/* pull quotes: the serif, large, no rule */
.cs-quote { padding-left: 0 !important; border-left: 0 !important; gap: var(--space-4) !important; margin-block: var(--space-8) !important; }
.cs-quote blockquote p { font: italic 400 clamp(28px, 2.6vw, 40px)/1.15 "Instrument Serif", Georgia, serif !important; letter-spacing: -.005em !important; color: var(--color-text-primary); text-wrap: balance; }
.cs-quote figcaption::before { content: "— "; }
:root { --lb-hair: var(--color-border-default); }  /* two kinds of line only: this hairline inside a block; the hero edge and section breaks carry the structure */
.cs-tldr__row, .cs-tldr__rows, .cs-tldr__body > *, .cs-view .pm-stats, .cs-view .pm-stats__item, .cs-view .pr-ig__head, .cs-view .om-fp__head { border-color: var(--lb-hair) !important; }
/* ---- Phase 1: type and containers. The body reads as a printed book: serif statements, hairline rules, plates; boxes stay only for UI ---- */
/* sub-heads in the serif */
html .cs-h3 { font: 400 clamp(24px, 2vw, 30px)/1.15 "Instrument Serif", Georgia, serif !important; letter-spacing: -.005em !important; margin-top: var(--space-10) !important; }
/* one reading measure on every page: Procense's column runs wider for its tablet screens, but its text stays at 760px */
html .cs-main > .cs-section > :is(.cs-eyebrow, .cs-h2, .cs-h3, .cs-prose, p, ul, ol) { max-width: 760px; }
/* Mensio's analyst board: the open finding's title in the serif, like every other heading */
html .cs-view .ms-cl__t { font: 500 18px/1.35 "Instrument Sans", sans-serif; letter-spacing: 0; }
/* a page with one section (the public Apple page) has nothing to navigate: the side nav keeps its place but shows nothing */
@media (min-width: 1024px) { html .cs-toc:not(:has(li + li)) { visibility: hidden; } }
@media (max-width: 1023px) { html .cs-toc:not(:has(li + li)) { display: none !important; } }
html .cs-eyebrow + .cs-h3 { margin-top: 0 !important; }
html .cs-sub__k + .cs-h3 { margin-top: var(--space-2) !important; }  /* its grid gap is 4px: 12px in all, as elsewhere */  /* a label sits right on its heading */
/* more labels in the credits' caps */
.pr-ns__label, .om-ns__label, .om-callout__k, .om-fp__k, .cs-rm__col, .pr-ig__head span, .om-fp__head span {
  font-family: "Instrument Sans", sans-serif !important; font-size: 11px !important; line-height: 1.5 !important; font-weight: 400 !important;
  letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
.pr-ns__label svg, .om-ns__label svg { display: none; }
.cs-rm__head .pm-badge { background: none !important; box-shadow: none !important; border: 0 !important; padding: 0 !important; height: auto !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
/* key statements: the serif on paper, set off by a cobalt rule (one per idea, never boxed) */
.cs-view :is(.pr-ns, .om-ns, .om-callout, .ms-qi) { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important;
  border-left: 2px solid var(--color-action-primary) !important; padding: var(--space-1) 0 var(--space-1) var(--space-6) !important; margin-block: var(--space-8) !important; }
.cs-view :is(.pr-ns__text, .om-ns__text, .om-callout__t, .ms-qi__t) { font: 400 clamp(24px, 2.1vw, 32px)/1.2 "Instrument Serif", Georgia, serif !important;
  letter-spacing: -.005em; color: var(--color-text-primary) !important; text-wrap: balance; max-width: 34em; margin-top: var(--space-2) !important; }
/* TL;DR: a standfirst under a printed rule, not a card */
html .cs-tldr { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important;
  padding: 0 !important; margin-top: 0 !important; grid-template-columns: minmax(0, 1fr) !important; }
.cs-tldr__head { position: absolute !important; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }  /* the tab names it; screen readers keep the heading */
.cs-tldr__row:first-child { padding-top: 0 !important; }
.cs-tldr__row dt { line-height: 26px !important; }  /* the text's line height: the caps label centres on its first line */
/* every stat row ruled like the TL;DR's: vertical hairlines between figures side by side, horizontal when stacked */
@media (min-width: 600px) {
  .cs-view .pm-stats:not(.cs-tldr__stats) > .pm-stats__item { border: 0 !important; padding: 0 var(--space-6) !important; }
  .cs-view .pm-stats:not(.cs-tldr__stats) > .pm-stats__item + .pm-stats__item { border-left: 1px solid var(--lb-hair) !important; }
  .cs-view .pm-stats:not(.cs-tldr__stats) > .pm-stats__item:first-child { padding-left: 0 !important; }
}
@media (max-width: 599px) {
  .cs-view .pm-stats:not(.cs-tldr__stats) { row-gap: 0 !important; }
  .cs-view .pm-stats:not(.cs-tldr__stats) > .pm-stats__item { border: 0 !important; border-top: 1px solid var(--lb-hair) !important; padding: var(--space-5) var(--space-4) var(--space-5) 0 !important; }
  .cs-view .pm-stats:not(.cs-tldr__stats) > .pm-stats__item:first-child { border-top: 0 !important; }
}
/* card grids become ruled columns: a hairline over each, no box (UI mockups, sticky notes, emails and annotation cards keep theirs) */
.cs-view :is(.pr-ig__in, .pr-ig__goal, .cs-pair > .pm-panel, .cs-rm__cell, .om-fp__goal, .cs-icard, .pr-cards .pr-card:not(.pr-note-card), .pr-tlg > .pr-card) {
  background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important;
  border-top: 1px solid var(--lb-hair) !important; padding: var(--space-4) 0 0 !important; transform: none !important; }
/* findings -> priorities (Serena, 2026-12-15: the stacked priority band read messy): a plain table, one hairline per row,
   no band; the goal cell is set like the finding */
html body .cs-view .om-fp .om-fp__row .om-fp__goal.om-fp__goal { border-top: 0 !important; padding: 0 !important; background: none !important; margin: 0 !important; display: grid !important; gap: var(--space-1); align-content: start; }
html body .cs-view .om-fp .om-fp__row { border-top: 1px solid var(--lb-hair) !important; border-bottom: 0 !important; padding-block: var(--space-6) !important; }
html body .cs-view .om-fp .om-fp__row:last-child { border-bottom: 1px solid var(--lb-hair) !important; }
/* Procense's learned -> goal table, set the same way: quiet insights, goals in the serif on the warm band */
html body .cs-view .pr-ig .pr-ig__row .pr-ig__goal.pr-ig__goal { border-top: 0 !important; background: var(--lb-plate) !important; padding: var(--space-5) var(--space-6) !important; gap: var(--space-1); justify-content: center; }
html body .cs-view .pr-ig .pr-ig__row .pr-ig__goal.pr-ig__goal.pr-ig__goal .pm-card__title { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; }
html body .cs-view .pr-ig .pr-ig__row .pr-ig__in.pr-ig__in.pr-ig__in h4 { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary); }
@container pr-ig (min-width: 700px) {
  html body .cs-view .pr-ig .pr-ig__list { gap: 0 !important; border-top: 1px solid var(--lb-hair); }
  html body .cs-view .pr-ig .pr-ig__row { align-items: center !important; padding-block: var(--space-6); }
  html body .cs-view .pr-ig .pr-ig__row .pr-ig__in.pr-ig__in { border-top: 0 !important; padding: 0 !important; }
  html body .cs-view .pr-ig .pr-ig__row .pr-ig__goal.pr-ig__goal { border-top: 0 !important; align-self: stretch; margin-block: calc(var(--space-6) * -1) !important; padding-block: var(--space-6) !important; }
  html body .cs-view .pr-ig .pr-ig__head > span:last-child { padding-left: var(--space-6); }
}
html body .cs-view .om-fp .om-fp__row .om-fp__goal h4 { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary); }
html body .cs-view .om-fp .om-fp__row .om-fp__c.om-fp__c:not(.om-fp__goal) h4 { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary); }

:root { --lb-plate: #F0EEE9; }
html[data-theme="dark"] { --lb-plate: var(--color-bg-surface); }
@media (prefers-color-scheme: dark) { html:not([data-theme]) { --lb-plate: var(--color-bg-surface); } }  /* the row rule already separates them */
.cs-view .cs-pair > .pm-panel > :is(.pm-panel__header, .pm-panel__body) { padding-inline: 0 !important; }
.cs-view .cs-pair > .pm-panel > .pm-panel__header { padding-top: 0 !important; }
/* serif is for headings, big numbers and one key statement per section; titles inside tables, grids and figures are sans */
.cs-view :is(.pr-ig__in h4, .pr-ig__goal .pm-card__title, .cs-pair .pm-panel__title, .cs-rm__t, .om-fp__c h4, .cs-icard h4, .pr-cards .pr-card:not(.pr-note-card) .pm-card__title, .pr-tlg .pm-card__title) {
  font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary); }
.cs-section .pr-cards .pr-card:not(.pr-note-card) .pr-card__thumb { border-radius: 0 !important; box-shadow: none !important; }
html:not([data-theme="dark"]) .cs-section .pr-cards .pr-card:not(.pr-note-card) .pr-card__thumb { background: #F0EEE9 !important; }
/* figures are plates: square, on a warm tone a step below the paper */
html:not([data-theme="dark"]) :is(.pm-frame__stage, .pr-tl__vis, .cs-section .cs-pair .pm-media) { background-color: #F0EEE9 !important; }
.pm-frame__stage, .pr-tl__vis, .cs-section .pm-media { border-radius: 0 !important; }
.pm-frame__caption { margin-top: var(--space-3) !important; }
/* figure system: diagrams are drawn on the page itself, ink on paper under a hairline, with no plate; only screenshots and video keep a plate */
html:not(#lb-x) body .cs-view.cs-view :is(.pm-frame__stage, .pr-tl__vis):not(:has(img, video)) { background: none !important; box-shadow: none !important; border: 0 !important; padding: var(--space-4) 0 0 !important; }
html:not(#lb-x) body .cs-view.cs-view :is(.om-swot__grid, .cs-qa) { background: none !important; border: 0 !important; padding-inline: 0 !important; }
/* inside a diagram: no panels, tints or shadows. Cards become ruled sections, lanes become hairlines, notes become text,
   and colour is ink plus one accent (the project's, for what the figure is about); coral stays for problems */
html body .cs-view.cs-view :is(.cs-tl__detail, .ms-cl, .pr-flow__note, .pr-pain .pr-note, .cs-qa__col, .om-swot__paper, .ms-st) {
  background: none !important; box-shadow: none !important; border: 0 !important; border-top: 1px solid var(--lb-hair) !important; border-radius: 0 !important; transform: none !important; }
html body .cs-view.cs-view :is(.cs-tl__detail, .ms-cl, .pr-flow__note, .pr-pain .pr-note, .cs-qa__col) { padding-inline: 0 !important; }
html body .cs-view.cs-view :is(.om-swot__paper, .ms-st) { padding: var(--space-3) 0 0 !important; }
html body .cs-view.cs-view .ms-st .ms-st__t { font: 400 var(--type-body-md)/var(--line-body-md) "Instrument Sans", sans-serif !important; color: var(--color-text-primary) !important; }
html body .cs-view.cs-view .ms-st .ms-st__k { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
html body .cs-view.cs-view .ms-map__plot { background: none !important; box-shadow: none !important; border-radius: 0 !important; border: 1px solid var(--lb-hair) !important; }
html body .cs-view.cs-view .ms-cl__q { background: none !important; border-radius: 0 !important; border-left: 1px solid var(--color-text-primary) !important; }
html body .cs-view.cs-view :is(.cs-tl__sum, .cs-tla__band) { background: none !important; border-radius: 0 !important; }
html body .cs-view.cs-view .cs-tla__band { border-block: 1px solid var(--lb-hair) !important; }
html body .cs-view.cs-view .cs-tl__band { fill: none !important; stroke: var(--lb-hair); stroke-width: 1px; stroke-dasharray: 680 120; rx: 0; ry: 0; }
html body .cs-view.cs-view .ms-wf { background: none !important; box-shadow: inset 0 0 0 1px var(--lb-hair) !important; border-radius: 0 !important; }
/* choices inside a figure (findings, journey steps) read as ruled entries: the chosen one gets an ink rule */
html body .cs-view.cs-view .ms-ins__b { background: none !important; box-shadow: none !important; border: 0 !important; border-top: 1px solid var(--lb-hair) !important; border-radius: 0 !important; padding-inline: 0 !important; }
html body .cs-view.cs-view .ms-ins__b[aria-pressed="true"] { border-top: 2px solid var(--color-text-primary) !important; }
html body .cs-view.cs-view .ms-ins__b[aria-pressed="false"] .ms-ins__t { color: var(--color-text-secondary); }
html body .cs-view.cs-view .ms-lr__seg:not(.is-current) { background: none !important; box-shadow: none !important; }
/* legend chips and tags: ink, not swatches */
html body .cs-view.cs-view .ms-st__chip.ms-st--a { background: var(--color-text-primary) !important; box-shadow: none !important; }
html body .cs-view.cs-view .ms-st__chip.ms-st--b { background: none !important; box-shadow: inset 0 0 0 1px var(--color-text-primary) !important; }
html body .cs-view.cs-view :is(.cs-qa, .ms-ex, .cs-tl, .pr-flow) .pm-badge { background: none !important; box-shadow: none !important; border: 0 !important; padding-inline: 0 !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
html body .cs-view.cs-view .cs-qa .cs-qa__col .pm-panel { box-shadow: none !important; border: 1px solid var(--lb-hair) !important; border-radius: 0 !important; }
/* a risk is a problem: coral text under a coral rule, no amber box */
html body .cs-view.cs-view .pr-flow__risk { background: none !important; box-shadow: none !important; border: 0 !important; border-top: 1px solid #C0533A !important; border-radius: 0 !important; padding-inline: 0 !important; color: #A8442E !important; }
html body .cs-view.cs-view .pr-flow__risk * { color: inherit !important; }
/* ---- lines have three jobs (2026-12-10) ----
   1. one hairline opens a block of page structure (section breaks, stat rows, sub-sections); figures don't get one, their caption marks them
   2. tables get one hairline per row across all columns, never one per cell
   3. an ink rule marks the chosen thing (tab, open finding, current step)
   plus one vertical rule, only for key statements (North Star, Insight and Problem callouts). Everything else is space and caps labels. */
html:not(#lb-x) body .cs-view.cs-view :is(.cs-tl__detail, .ms-cl, .pr-flow__note, .pr-pain .pr-note, .cs-qa__col, .om-swot__paper, .ms-st) { border-top: 0 !important; }
html:not(#lb-x) body .cs-view.cs-view .ms-ins__b { border-top: 2px solid transparent !important; }
html:not(#lb-x) body .cs-view.cs-view .ms-ins__b[aria-pressed="true"] { border-top-color: var(--color-text-primary) !important; }
html:not(#lb-x) body .cs-view.cs-view .pm-stats__item { border: 0 !important; }
html:not(#lb-x) body .cs-view.cs-view :is(.cs-pair > .pm-panel, .cs-icards > .pm-panel, .pr-cards .pr-card.pm-card--outlined, .cs-points--grid > li, .cs-points > li) { border: 0 !important; box-shadow: none !important; }
html:not(#lb-x) body .cs-view.cs-view .cs-rm__cell { border: 0 !important; box-shadow: none !important; }
html:not(#lb-x) body .cs-view.cs-view .cs-rm__list > .cs-rm__row { border-top: 1px solid var(--lb-hair) !important; }
html:not(#lb-x) body .cs-view.cs-view .ms-map__plot { border: 0 !important; border-left: 1px solid var(--color-border-strong) !important; border-bottom: 1px solid var(--color-border-strong) !important; }
/* single screens and recordings sit straight on the paper, like photographs on a page (they carry their own hairline edge);
   only compositions, several snippets arranged together, keep the warm plate (Mensio's bento and prototype viewer, Procense's arranged screens) */
html:not(#lb-x) body .cs-view.cs-view :is(.pm-frame__stage:has(img, video):not(:has(.ms-bento-wrap, .pr-pt, .ms-sg)), .cs-pair .pm-media) {
  background: none !important; padding: 0 !important; }
/* numbered notes above a screen are text, not cards: the coral number carries them */
html:not(#lb-x) body .cs-view.cs-view :is(.pr-notes > li, .pr-note-card) { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important; padding-inline: 0 !important; }
/* OmniSynkAI uses the same note for a design decision, not a problem: the project colour */
html body .cs-view.cs-view .om-stage .pr-flow__risk { border-top-color: var(--lb-acc) !important; color: var(--lb-acc) !important; }
html body .cs-view.cs-view :is(.ms-ex__s1, .ms-ex__s2) { background: none !important; box-shadow: none !important; border: 0 !important; padding-inline: 0 !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
/* stats sit plain, like the opening's (no tinted boxes) */
.cs-section .pm-stats__item.pm-panel { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important; padding: 0 var(--space-6) 0 0 !important; }
/* how to read it: two serif choices with their reading times, on one hairline; the chosen one in ink with a 1px underline */
.cs-views > [role="tablist"] { background: none !important; box-shadow: none !important; border-radius: 0 !important; padding: 0 !important; gap: var(--space-10) !important;
  justify-content: flex-start !important; border-bottom: 1px solid var(--lb-hair) !important; }
.cs-views { margin-top: var(--space-12) !important; }
.cs-views > [role="tablist"] > [role="tab"] { flex: 0 0 auto !important; display: inline-flex !important; align-items: baseline; gap: var(--space-3); height: auto !important; min-height: 44px;
  background: none !important; box-shadow: none !important; border-radius: 0 !important; padding: 0 0 var(--space-4) !important; margin-bottom: -1px;
  border-bottom: 1px solid transparent !important; color: var(--color-text-tertiary) !important; transition: color .2s, border-color .2s; }
.cs-rd__t { font: 400 clamp(24px, 2.1vw, 30px)/1.1 "Instrument Serif", Georgia, serif; letter-spacing: -.005em; }
.cs-rd__m { font: 400 11px/1.5 "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); }
.cs-views > [role="tablist"] > [role="tab"][aria-selected="true"] { color: var(--color-text-primary) !important; border-bottom-color: var(--color-text-primary) !important; }
@media (hover: hover) { .cs-views > [role="tablist"] > [role="tab"]:hover { color: var(--color-text-primary) !important; } }
/* tabs inside figures read like the TL;DR | Detailed switch: plain labels on a hairline, the chosen one in ink and underlined
   (no grey pill track, which read cold on the warm paper plates) */
html body .cs-view .pm-tabs--segmented:not(.cs-views) .pm-tabs__list { display: inline-flex !important; width: auto !important; max-width: 100%; gap: var(--space-6) !important;
  background: none !important; box-shadow: none !important; border-radius: 0 !important; padding: 0 !important; border-bottom: 1px solid var(--lb-hair) !important; }
html body .cs-view .pm-tabs--segmented:not(.cs-views) .pm-tabs__tab { flex: 0 0 auto !important; height: auto !important; min-height: 36px; padding: 0 0 var(--space-2) !important; margin-bottom: -1px;
  background: none !important; box-shadow: none !important; border-radius: 0 !important; border-bottom: 1px solid transparent !important;
  font: 400 14px/1.4 "Instrument Sans", sans-serif !important; color: var(--color-text-tertiary) !important; transition: color .2s, border-color .2s; }
html body .cs-view .pm-tabs--segmented:not(.cs-views) .pm-tabs__tab:is([aria-pressed="true"], [aria-selected="true"]) { color: var(--color-text-primary) !important; border-bottom-color: var(--color-text-primary) !important; }
@media (hover: hover) { html body .cs-view .pm-tabs--segmented:not(.cs-views) .pm-tabs__tab:hover { color: var(--color-text-primary) !important; } }
html body .cs-view .pm-tabs--segmented:not(.cs-views) { background: none !important; box-shadow: none !important; padding: 0 !important; border-radius: 0 !important; }
@media (max-width: 600px) { .cs-views > [role="tablist"] { gap: var(--space-6) !important; }
  .cs-views > [role="tablist"] > [role="tab"] { flex-direction: column; align-items: flex-start; gap: var(--space-1); } .cs-rd__t { font-size: 22px; } }
/* the book's own buttons are words: Pause / Play and "Read the full case study" */
.cs-view :is(.pm-btn--ghost, a.pm-btn--secondary[href="#overview"]) { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important;
  padding: 0 !important; height: auto !important; min-height: 0; font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase;
  color: var(--color-text-secondary) !important; text-decoration: underline; text-decoration-color: transparent; text-underline-offset: 4px; transition: color .2s, text-decoration-color .2s; }
.cs-view a.pm-btn--secondary[href="#overview"] { color: var(--color-text-primary) !important; text-decoration-color: currentColor; }
.cs-view a.pm-btn--secondary[href="#overview"]::after { content: "→"; margin-left: .5em; letter-spacing: 0; }
@media (hover: hover) { .cs-view :is(.pm-btn--ghost, a.pm-btn--secondary[href="#overview"]):hover { color: var(--color-text-primary) !important; text-decoration-color: currentColor; } }
@media (pointer: coarse) { .cs-view .pm-btn--ghost { min-height: 44px; } }
/* side nav: the current section is marked by an ink rule, not cobalt */
.pm-toc__item[aria-current] { border-left-color: var(--color-text-primary) !important; color: var(--color-text-primary) !important; }
.pm-toc__item[aria-current] { border-bottom-color: var(--color-text-primary); }
@media (max-width: 1023px) { .cs-toc .pm-toc__item[aria-current] { border-bottom-color: var(--color-text-primary) !important; } }
.cs-view .pr-cards .pr-card:not(.pr-note-card) > :is(.pm-card__title, .pm-card__summary) { padding-inline: 0 !important; }
/* ---- Phase 2: colour. Inside the story, the system's cobalt becomes the project's own colour; links go to ink; coral stays for annotations ---- */
html[data-theme="light"] [data-views], html:not([data-theme]) [data-views] {
  --color-action-primary: var(--lb-acc); --color-action-hover: color-mix(in srgb, var(--lb-acc) 85%, #000); --color-action-pressed: color-mix(in srgb, var(--lb-acc) 70%, #000);
  --color-action-selected-bg: color-mix(in srgb, var(--lb-acc) 9%, #FAFAF9); --color-action-selected-text: color-mix(in srgb, var(--lb-acc) 80%, #000);
  --color-selected-indicator: var(--lb-acc); --color-state-info: var(--lb-acc); --color-state-info-bg: color-mix(in srgb, var(--lb-acc) 9%, #FAFAF9);
  --cobalt-500: var(--lb-acc); --cobalt-600: color-mix(in srgb, var(--lb-acc) 85%, #000); --cobalt-700: color-mix(in srgb, var(--lb-acc) 70%, #000);
  --cobalt-200: color-mix(in srgb, var(--lb-acc) 30%, #FAFAF9); --cobalt-50: color-mix(in srgb, var(--lb-acc) 7%, #FAFAF9); }
/* no saved theme + dark OS: back to the system's dark tokens */
@media (prefers-color-scheme: dark) { html:not([data-theme]) [data-views] { --color-action-primary: var(--dark-accent); --color-action-hover: var(--dark-accent-hover); --color-action-pressed: var(--cobalt-700);
  --color-action-selected-bg: var(--dark-selected-bg); --color-action-selected-text: var(--dark-selected-text); --color-selected-indicator: var(--dark-accent); } }
/* links read as text: ink with a hairline underline that darkens on hover */
[data-views] { --color-text-link: var(--color-text-primary); --color-text-link-hover: var(--color-text-primary); --color-text-link-visited: var(--color-text-primary); }
[data-views] :is(.pm-link, .cs-prose a, .pm-meta-text a) { color: var(--color-text-primary) !important; text-decoration: underline !important; text-decoration-thickness: 1px !important;
  text-underline-offset: 3px !important; text-decoration-color: var(--color-border-strong) !important; transition: text-decoration-color .2s; }
@media (hover: hover) { [data-views] :is(.pm-link, .cs-prose a, .pm-meta-text a):hover { text-decoration-color: currentColor !important; } }
/* OmniSynkAI's version timeline: feedback and goal as captioned lines, not boxes; "Where I joined" as a caps note in the project colour */
.om-tl .om-tl__l { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important; padding: 0 !important;
  font-size: var(--type-body-md) !important; line-height: var(--line-body-md) !important; color: var(--color-text-secondary) !important; }
.om-tl .om-tl__l span { display: block; margin-bottom: 2px; font: 400 11px/1.5 "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); }
.om-tl .om-tl__l span::after { content: none; }
.om-tl .om-tl__v.is-mine .om-tl__l { color: var(--color-text-primary) !important; }
.om-tl .om-tl__v.is-mine .om-tl__l span { color: var(--color-action-primary); }
/* feedback: body sans in ink under its caps label (serif is kept for headings, numbers and key statements) */
.om-tl .om-tl__v:not(.is-mine) .om-tl__l { font: 400 var(--type-body-md)/var(--line-body-md) "Instrument Sans", sans-serif !important; color: var(--color-text-primary) !important; letter-spacing: 0; }
.om-tl .om-tl__v:not(.is-mine) .om-tl__l span { font-style: normal; margin-bottom: 6px; }
.om-tl .om-tl__me { background: none !important; box-shadow: none !important; padding: 0 !important; min-height: 0 !important; height: auto !important; align-self: start; align-items: flex-start !important; font: 400 11px/1.5 "Instrument Sans", sans-serif !important;
  letter-spacing: .16em; text-transform: uppercase; color: var(--color-action-primary) !important; }
.om-tl .om-tl__v::before { width: 1px !important; background: var(--lb-hair) !important; margin-left: .5px; }
/* audit fixes: point lists and minor heads in the serif; source tags as caps notes */
.cs-view :is(.cs-points h4, .cs-h4) { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary); }
.cs-view .cs-points--grid > li { border-top: 1px solid var(--lb-hair); padding-top: var(--space-4); }
.cs-view .om-fd__h .pm-badge { background: none !important; box-shadow: none !important; padding: 0 !important; min-height: 0; height: auto !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; white-space: nowrap; }
.cs-view .om-fd__h { align-items: baseline !important; }
.cs-view .ms-ex__txt > .pm-meta-text { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
/* the QA board is an illustration: it sits on a plate like every figure */
.cs-view .cs-qa { border-radius: 0 !important; padding: var(--space-6) !important; }
html:not([data-theme="dark"]) .cs-view .cs-qa { background: #F0EEE9 !important; }
html:not([data-theme="dark"]) .cs-view .cs-qa__col { background: color-mix(in srgb, #F0EEE9 88%, #000) !important; }
/* Apple: the confidential block is a full-bleed graphite plate, like the book's own Apple spread; the call to action is a caps link */
.cs-view .aq-veil { position: relative; width: 100vw; max-width: none; margin-left: calc(50% - 50vw) !important; box-sizing: border-box; border-radius: 0 !important; box-shadow: none !important;
  padding: var(--space-20) var(--lb-gut) !important; min-height: 0 !important; display: block !important; justify-items: start !important; place-items: normal start !important; overflow: hidden;
  background: radial-gradient(120% 140% at 85% 0%, #3A3D43 0%, #232529 55%, #1A1B1E 100%) !important; color: #fff; }
.cs-view .aq-veil { --lb-gut: max(16px, calc((100vw - 1120px) / 2)); }
.cs-view .aq-veil__art { opacity: .07; inset: var(--space-6) var(--lb-gut) !important; }
.cs-view .aq-veil__note { position: relative; width: auto !important; max-width: 40rem; background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important;
  padding: 0 !important; margin: 0 !important; justify-items: start !important; text-align: left !important; gap: var(--space-4) !important; }
.cs-view .aq-veil__icon { display: none !important; }
.cs-view .aq-veil__note::before { content: "Confidential"; font: 400 11px/1.5 "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: rgb(255 255 255 / 70%); }
.cs-view .aq-veil__note h3 { font: 400 clamp(30px, 2.7vw, 40px)/1.08 "Instrument Serif", Georgia, serif !important; letter-spacing: -.01em !important; color: #fff !important; }
.cs-view .aq-veil__note p { font-size: var(--type-body-md) !important; line-height: var(--line-body-md) !important; color: rgb(255 255 255 / 78%) !important; max-width: 32rem; }
.cs-view .aq-li { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important; padding: 0 !important; height: auto !important; min-height: 44px;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 1px;
  color: var(--color-text-primary) !important; text-decoration-color: currentColor; gap: var(--space-2) !important; }
.cs-view .aq-li svg { width: 12px !important; height: 12px !important; }
.cs-view .aq-veil .aq-li { color: #fff !important; margin-top: var(--space-2) !important; }
@media (hover: hover) { .cs-view .aq-li:hover { text-decoration-color: transparent; } }
@media (max-width: 600px) { .cs-view .aq-veil { padding-block: var(--space-16) !important; } }
.lb-mast [data-nda-lock] { margin: 0 !important; background: none !important; box-shadow: none !important; border: 0 !important; padding: 0 !important; height: auto !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; gap: 6px; }
.lb-mast [data-nda-lock] svg { width: 12px; height: 12px; }
.cs-foot .cs-colophon { margin: 0 !important; display: flex; align-items: center; justify-content: center; gap: var(--space-2); }
.cs-foot .aq-key__form { justify-content: center; margin: var(--space-3) auto 0 !important; }  /* Apple's owner lock attaches here */
/* SWOT: one project tint on a plate; the quadrant names carry the meaning */
.om-swot__grid { background: none !important; box-shadow: none !important; border-radius: 0 !important; }
html:not([data-theme="dark"]) .om-swot__grid { background: #F0EEE9 !important; }
.om-swot .om-swot__q:is(*, .om-swot__q--success, .om-swot__q--error, .om-swot__q--warning) { --tone: var(--lb-acc); --tone-bg: color-mix(in srgb, var(--lb-acc) 10%, #FFFDF8); }
.om-swot__q + .om-swot__q, .om-swot__q:nth-child(odd), .om-swot__q:nth-child(-n + 2) { border-color: var(--lb-hair) !important; }
/* sticky notes: warm paper tones (butter and blush), so they sit on the paper instead of glowing */
.ms-st--a { --st: #F5E6B2; } .ms-st--b { --st: #F1DCD2; }
/* turning to the next case study: the spread grows into its hero, as from the book */
html.vt-next .cs-next { view-transition-name: vt-stage; }
html.vt-next .cs-next__dev :is(.md, .ph-obj, .od) { view-transition-name: vt-device; }
</style>
"""

# turning from one case study to the next: name the spread (old page) and the hero (new page), as the lookbook does
ED_JS = """<script>
(function () {
  var a = window.navigation && navigation.activation, from = a && a.from && a.from.url || "";
  addEventListener("pagereveal", function (e) {
    if (!e.viewTransition || !window.__fromCs) return;
    document.documentElement.classList.add("vt-on");
    e.viewTransition.finished.then(function () { document.documentElement.classList.remove("vt-on"); });
  });
  addEventListener("pageswap", function (e) {
    var to = e.activation && e.activation.entry && e.activation.entry.url || "", next = document.querySelector(".cs-next");
    if (!e.viewTransition || !next || to.split("#")[0] !== next.href.split("#")[0]) return;
    document.documentElement.classList.add("vt-next");
  });
  addEventListener("pageshow", function (e) { if (e.persisted) document.documentElement.classList.remove("vt-next"); });
  var mast = document.querySelector(".lb-mast");
  var top = document.querySelector(".cs-top"), darks = document.querySelectorAll(".cs-next, .aq-veil, .lb-plate");  /* dark plates: the Next spread, Apple's confidential plate */
  function onScroll() {
    mast.classList.toggle("is-scrolled", scrollY > 8);
    if (top) { var b = top.getBoundingClientRect(), y = b.top + b.height / 2, on = false;
      [].forEach.call(darks, function (d) { var r = d.getBoundingClientRect(); if (r.height && y > r.top && y < r.bottom) on = true; });
      top.classList.toggle("is-on-dark", on); }
  }
  addEventListener("resize", onScroll);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
})();
</script>
"""

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def _div(s, start):
    """The element starting at s[start] (a <div ...>), through its matching </div>."""
    depth, i = 0, start
    while True:
        o, c = s.find('<div', i), s.find('</div>', i)
        if o != -1 and o < c:
            depth += 1; i = o + 4
        else:
            depth -= 1; i = c + 6
            if depth == 0:
                return s[start:i]


# ---- phase 3, motion: every looping visual plays once in view, then rests on its finished frame ----
# The step tours stop on their last step instead of wrapping; Mensio's two step loops stop complete; the CSS loops (Mensio's
# wireframes, Procense's thumbnails) run one cycle up to the frame they hold complete (see ONCE_JS). Each Pause control
# works while its visual plays and fades away once it rests.
ONCE = [
    ('timer = setTimeout(function () { if (canRun()) show((cur + 1) % N); tick(); }, STEP);',
     'timer = setTimeout(function () { if (canRun() && cur >= N - 1) { stopped = true; syncBtn(); window.lbReplay && lbReplay(tog, function () { stopped = false; show(0); syncBtn(); tick(); }); return; } if (canRun()) show(cur + 1); tick(); }, STEP);'),
    ('timer = setTimeout(function () { show(cur < N - 1 ? cur + 1 : 0, cur < N - 1 ? 450 : 600); tick(); }, STEP);',
     'timer = setTimeout(function () { if (cur >= N - 1) { stopped = true; syncBtn(); window.lbReplay && lbReplay(tog, function () { stopped = false; show(0, 450); syncBtn(); tick(); }); return; } show(cur + 1, 450); tick(); }, STEP);'),
    ("items[i].classList.add('is-done'); t = setTimeout(function () { i = 0; tick(); }, 1400); }",
     "items[i].classList.add('is-done'); running = false; ol.__done = true; rest(); window.lbReplay && lbReplay(document.querySelector('[data-pause=\"bento\"]'), function () { ol.__done = false; i = 0; running = true; tick(); }); }"),
    ("else { t = setTimeout(function () { i = 0; tick(); }, 1400); }",
     "else { running = false; wz.__done = true; window.lbReplay && lbReplay(document.querySelector('[data-pause=\"wiz\"]'), function () { wz.__done = false; i = 0; render(); running = true; tick(); }); }"),
    ("msLoop('wiz', wz, function () { if (!running) {", "msLoop('wiz', wz, function () { if (!running && !wz.__done) {"),
    ("msLoop('bento', ol, function () { if (!running) {", "msLoop('bento', ol, function () { if (!running && !ol.__done) {"),
]
# Tab bars that can't fit (four or five tabs on phones) scroll with snap and a soft fade on the side that has more,
# so a cut-off tab reads as "more this way", not as a clipping error (Serena, 2026-12-17).
TABS_CSS = ('.cs-main .pm-tabs__list.is-over { scroll-snap-type: x proximity; scroll-padding-inline: 3px; }'
            ' .cs-main .pm-tabs__list.is-over > * { scroll-snap-align: start; flex-shrink: 0; }'
            ' .cs-main .pm-tabs__list.is-over:not(.is-end) { -webkit-mask-image: linear-gradient(to right, #000 calc(100% - 48px), transparent); mask-image: linear-gradient(to right, #000 calc(100% - 48px), transparent); }'
            ' .cs-main .pm-tabs__list.is-over.is-mid { -webkit-mask-image: linear-gradient(to right, transparent, #000 48px, #000 calc(100% - 48px), transparent); mask-image: linear-gradient(to right, transparent, #000 48px, #000 calc(100% - 48px), transparent); }'
            ' .cs-main .pm-tabs__list.is-over.is-end { -webkit-mask-image: linear-gradient(to left, #000 calc(100% - 48px), transparent); mask-image: linear-gradient(to left, #000 calc(100% - 48px), transparent); }')
TABS_JS = """<script>
(function () {
  function fit(l) { var o = l.scrollWidth > l.clientWidth + 1, x = l.scrollLeft, end = x + l.clientWidth >= l.scrollWidth - 2;
    l.classList.toggle('is-over', o); l.classList.toggle('is-end', o && end); l.classList.toggle('is-mid', o && x > 2 && !end); }
  function all() { document.querySelectorAll('.cs-main .pm-tabs__list').forEach(fit); }
  document.querySelectorAll('.cs-main .pm-tabs__list').forEach(function (l) {
    l.addEventListener('scroll', function () { fit(l); }, { passive: true });
    l.addEventListener('click', function (e) { var t = e.target.closest('button, [role=tab]'); if (t && l.classList.contains('is-over')) t.scrollIntoView({ block: 'nearest', inline: 'nearest' }); });
  });
  window.addEventListener('resize', all); window.addEventListener('load', all); all();
  if (window.MutationObserver) new MutationObserver(all).observe(document.body, { attributes: true, subtree: true, attributeFilter: ['hidden', 'class'] });
})();
</script>
"""
ONCE_JS = """<script>
/* phase 3: a control fades away once its visual has played and rests */
window.lbRest = function (b) { if (!b || b.__rest) return; b.__rest = true; if (document.activeElement === b) b.blur();
  b.setAttribute("tabindex", "-1"); b.setAttribute("aria-hidden", "true"); b.style.transition = "opacity .5s"; b.style.opacity = "0";
  setTimeout(function () { b.style.visibility = "hidden"; }, 500); };
/* when a visual has played once, its control offers Replay instead of disappearing; one click restarts it and the
   control goes back to being its Pause */
window.lbReplay = function (b, restart) { if (!b || b.__rp) return; b.__rp = true;
  var html = b.innerHTML, lab = b.getAttribute("aria-label"), pr = b.getAttribute("aria-pressed"), ic = b.querySelector("[data-pause-icon]"),
      R = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>';
  b.innerHTML = ic ? '<span data-pause-icon>' + R + '</span><span data-pause-label>Replay</span>' : R + "<span>Replay</span>";
  b.setAttribute("aria-label", "Replay animation"); b.removeAttribute("aria-pressed");
  b.addEventListener("click", function h(e) { e.stopImmediatePropagation(); b.removeEventListener("click", h, true); b.__rp = false; b.innerHTML = html;
    if (lab) b.setAttribute("aria-label", lab); else b.removeAttribute("aria-label"); if (pr !== null) b.setAttribute("aria-pressed", pr); restart(); }, true); };
/* CSS loops: one cycle, up to the frame each holds complete, then rest there */
(function () {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches || !document.getAnimations) return;
  var ROOTS = [["[data-anim]", function (d) { return d > 6500 ? 1 : .88; }, "[data-anim-toggle]"]];
  function arm() {
    ROOTS.forEach(function (r) {
      document.querySelectorAll(r[0]).forEach(function (root) {
        var an = root.getAnimations({ subtree: true }).filter(function (a) { return a.effect && a.effect.getTiming().iterations === Infinity; });
        if (!an.length) return;
        an.forEach(function (a) { a.effect.updateTiming({ iterations: r[1](a.effect.getTiming().duration), fill: "forwards" }); });
        (function watch() { Promise.all(an.map(function (a) { return a.finished; })).then(function () {
          lbReplay(root.querySelector(r[2]) || document.querySelector(r[2]), function () { an.forEach(function (a) { a.currentTime = 0; }); watch(); }); }, function () {}); })();
      });
    });
  }
  arm(); addEventListener("load", arm);
  document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener("click", function () { setTimeout(arm, 30); }); });
})();
/* Mensio's explored -> final wireframes: each plays once when it is in view, with its own Pause / Replay in its top row
   (one shared Pause under all three sat far from them and faded out while they played off screen) */
(function () {
  var root = document.querySelector("[data-exs]"); if (!root) return;
  var shared = document.querySelector('[data-pause="exs"]'); if (shared) shared.closest(".ms-ctl").remove();
  if (matchMedia("(prefers-reduced-motion: reduce)").matches || !document.getAnimations) return;
  var SVG = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">';
  var IC = { pause: SVG + '<rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/></svg>',
             play: SVG + '<polygon points="6 3 20 12 6 21 6 3"/></svg>',
             replay: SVG + '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>' };
  var LB = { pause: "Pause", play: "Play", replay: "Replay" };
  function setUp(fig) {
    if (fig.__lb) return;
    var an = fig.getAnimations({ subtree: true }).filter(function (a) { return a.effect && a.effect.getTiming().iterations === Infinity; });
    if (!an.length) return; fig.__lb = true; var gen = fig.__gen = (fig.__gen || 0) + 1;
    an.forEach(function (a) { a.effect.updateTiming({ iterations: .84, fill: "forwards" }); a.pause(); a.currentTime = 0; });
    var top = fig.querySelector(".ms-ex__top"), b = document.createElement("button"), state = "idle", inView = false, held = false;
    b.type = "button"; b.className = "pm-btn pm-btn--ghost pm-btn--xs ms-ex__btn";
    function show(k) { b.innerHTML = IC[k] + "<span>" + LB[k] + "</span>"; b.setAttribute("aria-label", LB[k] + " animation"); }
    function play() { an.forEach(function (a) { a.play(); }); state = "playing"; show("pause");
      Promise.all(an.map(function (a) { return a.finished; })).then(function () { if (state === "playing") { state = "done"; show("replay"); } }, function () {}); }
    function pause() { an.forEach(function (a) { a.pause(); }); state = "paused"; show("play"); }
    b.addEventListener("click", function () {
      if (state === "playing") { pause(); held = true; }
      else if (state === "done") { an.forEach(function (a) { a.currentTime = 0; }); held = false; play(); }
      else { held = false; play(); } });
    show("pause"); var bd = top.querySelector(".pm-badge"); if (bd) bd.style.marginLeft = "auto"; top.appendChild(b);
    new IntersectionObserver(function (es, obs) { if (fig.__gen !== gen) { obs.disconnect(); return; } inView = es[0].isIntersecting;
      if (inView && !held && (state === "idle" || state === "paused")) play();
      else if (!inView && state === "playing") { pause(); } }, { threshold: .5 }).observe(fig.querySelector(".ms-ex__fig") || fig);
  }
  function arm() { root.querySelectorAll(".ms-ex").forEach(setUp); }
  arm(); addEventListener("load", arm);
  /* key-turn tabs: a hidden figure has no running animations, so each one is set up afresh when its tab opens */
  root.querySelectorAll(".ms-at__tabs [data-at]").forEach(function (t) { t.addEventListener("click", function () { setTimeout(function () {
    root.querySelectorAll(".ms-ex").forEach(function (f) { if (f.hidden) return; var old = f.querySelector(".ms-ex__btn"); if (old) old.remove(); f.__lb = false; setUp(f); });
  }, 30); }); });
  document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener("click", function () { setTimeout(arm, 30); }); });
})();
</script>
"""

# ---- phase 4: colour plates. The solution opens on the shipped screen set on the project's spread colour, as in the book ----
PLATE = {  # image (from this folder), width, height, alt, caption, device
    'mensio': ('../../mensio/assets/screens/new-metrics.webp', 1440, 1024, 'Guided Setup’s Metrics step, the redesigned chart builder.', 'Final design · Guided Setup', 'web'),
    'procense': ('../../procense/assets/screens/landscape-qc-tests.webp', 1536, 1152, 'The QC tests screen of the Digital Forms application on a tablet.', 'Final design · QC tests', 'tablet'),
    'omnisynkai': ('../../omnisynkai/assets/screens/03-listing-autofilled.jpg', 2000, 1480, 'A listing filled in by AI autofill, with the AI-written content highlighted.', 'Final design · An autofilled listing', 'web'),
}
PLATE_CSS = """<style>/* phase 4: colour plates */
.lb-plate { position: relative; margin: var(--space-20) 0; padding: clamp(48px, 6vw, 104px) clamp(24px, 5vw, 88px) clamp(40px, 5vw, 72px); background: var(--lb-pbg); color: #fff; box-sizing: border-box; overflow: hidden; }
.lb-plate__shot { display: block; width: 100%; max-width: 920px; height: auto; border-radius: 8px; box-shadow: 0 30px 80px -20px rgb(0 0 0 / 45%), 0 8px 24px -8px rgb(0 0 0 / 30%); }
.lb-plate--tablet .lb-plate__shot { max-width: 820px; border: clamp(8px, 1.1vw, 14px) solid #0D0F12; border-radius: clamp(16px, 2vw, 26px); box-sizing: border-box; }
.lb-plate figcaption { margin-top: var(--space-6); font: 400 11px/1.5 "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: rgb(255 255 255 / 78%); }
</style>
"""
# ---- targeted refinements, one page at a time (Serena reviews each before it is carried to the other pages) ----
_P = 'html:not(#lb-x) body .cs-view.cs-view'
# tab sets in figures, one style on every case study (started on Mensio, carried over 2026-12-10)
TABS_CSS = '<style>' + '''
/* every tab set in a figure matches the slider's Before / After: caps text, no track line, an ink rule under the chosen one only */
%(P)s .pm-tabs .pm-tabs__list { border-bottom: 0 !important; gap: var(--space-8) !important; height: auto !important; min-height: 0 !important; padding: 0 0 2px !important; overflow-y: visible !important; }
%(P)s .pm-tabs .pm-tabs__tab { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase;
  color: var(--color-text-secondary) !important; padding: 0 0 var(--space-1) !important; min-height: 32px; }
%(P)s .pm-tabs .pm-tabs__tab:is([aria-selected="true"], [aria-pressed="true"]) { color: var(--color-text-primary) !important; border-bottom-color: var(--color-text-primary) !important; }
%(P)s .pm-tabs .pm-tabs__tab { background: none !important; box-shadow: none !important; border-radius: 0 !important; border-top: 0 !important; border-inline: 0 !important; border-bottom: 1px solid transparent !important; gap: 6px; }
%(P)s .pm-tabs .pm-tabs__tab .pm-meta-text { font: inherit !important; letter-spacing: inherit !important; color: inherit !important; }
@media (hover: hover) { %(P)s .pm-tabs .pm-tabs__tab:hover { color: var(--color-text-primary) !important; } }
/* the Before / After slider's two buttons: the same caps text and ink rule */
%(P)s :is(.cs-ba__side .pm-btn, .pm-tabs .pm-tabs__tab) { transition: none !important; }
%(P)s .cs-ba__side .pm-btn { background: none !important; box-shadow: none !important; border: 0 !important; border-radius: 0 !important; padding: 0 0 var(--space-1) !important;
  height: auto !important; min-height: 32px; border-bottom: 1px solid transparent !important; font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em;
  text-transform: uppercase; color: var(--color-text-secondary) !important; gap: 6px !important; }
%(P)s .cs-ba__side .pm-btn svg { width: 12px !important; height: 12px !important; }
%(P)s .cs-ba__side .pm-btn[aria-pressed="true"] { color: var(--color-text-primary) !important; border-bottom-color: var(--color-text-primary) !important; }
@media (hover: hover) { %(P)s .cs-ba__side .pm-btn:hover { color: var(--color-text-primary) !important; } }
''' % {'P': _P} + '</style>'
SHARED_CSS = """<style>/* Case-study refinements first made on Mensio (2026-12-10), shared by every case study */
%(P)s [data-lb-item]:has(:is(.cs-expand, .pr-expand)) img { cursor: zoom-in; }
%(P)s .pm-btn--on-image:is(.cs-expand, .pr-expand) { opacity: 0; transition: opacity .2s; }
%(P)s [data-lb-item]:hover .pm-btn--on-image:is(.cs-expand, .pr-expand), %(P)s .pm-btn--on-image:is(.cs-expand, .pr-expand):focus-visible { opacity: 1; }
@media (hover: none) { %(P)s .pm-btn--on-image:is(.cs-expand, .pr-expand) { opacity: 1; } }
/* hovering the icon itself: a solid ink square (the stock hover goes transparent with a white outline, which vanishes on the paper) */
@media (hover: hover) { %(P)s .pm-btn--on-image:is(.cs-expand, .pr-expand):hover { background: rgb(11, 18, 32) !important; border-color: transparent !important; } }
/* Labels, the editorial way: small, sentence case, no tracking. Section labels keep the tracked caps; every other label is
   sentence case. Caps also stay on figure numbers, tabs and the Before/After buttons. */
html:not(#lb-x):not(#lb-y) body :is(.cs-eyebrow, .pm-toc__heading, .cs-sub__k, .ms-br__k, .ms-fm__key, .ms-fm__more, .ms-fm__tabs button, .ms-ex__s1, .ms-ex__s2, .pm-badge, .lb-plate figcaption, .pm-frame__stage .pm-btn > span, .ms-ex__txt .pm-meta-text) {
  text-transform: none !important; letter-spacing: 0 !important; font-size: 12px !important; line-height: 1.5 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section > .cs-eyebrow { text-transform: uppercase !important; letter-spacing: .16em !important; font-size: 11px !important; font-weight: 400 !important; color: var(--color-text-secondary) !important; }  /* section labels keep the tracked caps */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-sub__k { font-size: 14px !important; font-weight: 500 !important; color: var(--color-text-primary) !important; }
/* One type scale: 40 serif heading and stat, 28 serif subheading and callout, 18 / 16 / 14 / 13 / 12 sans */
html:not(#lb-x):not(#lb-y) body .cs-view .pm-stats__value { font-size: clamp(30px, 2.7vw, 40px) !important; }
html:not(#lb-x):not(#lb-y) body .cs-view :is(.cs-h3, .ms-qi__t, .ms-fm__fig) { font-size: clamp(24px, 2vw, 28px) !important; }
html:not(#lb-x):not(#lb-y) body .cs-view .cs-quote blockquote p { font-size: clamp(24px, 2vw, 28px) !important; }
html:not(#lb-x):not(#lb-y) body .cs-view :is(.ms-fm__t, .cs-facts dd, .cs-tl__facts dd) { font-size: 16px !important; }
html:not(#lb-x):not(#lb-y) body .cs-facts dd { font-size: 16px !important; }
html:not(#lb-x):not(#lb-y) body .cs-view .ms-fm__who { font-size: 12px !important; }
/* TL;DR / Detailed: the same pattern as every other tab set here, an ink line under the selected view only, no full-width rule */
html:not(#lb-x):not(#lb-y) body .cs-views > [role="tablist"] { border-bottom: 0 !important; overflow: visible !important; padding-bottom: 2px !important; }
html:not(#lb-x):not(#lb-y) body .cs-views > [role="tablist"] > [role="tab"] { margin-bottom: 0 !important; }
html:not(#lb-x):not(#lb-y) body .cs-views > [role="tablist"] > [role="tab"][aria-selected="true"] { border-bottom: 1px solid var(--color-text-primary) !important; }
/* Design QA cards take the 8px corners of the page's other rounded containers */
html:not(#lb-x):not(#lb-y) body .cs-view .cs-qa .pm-panel--sm { border-radius: 8px !important; }
/* Asset plates: a cool light grey instead of the beige (light mode only; dark mode keeps its surface colour) */
html[data-theme="light"] { --lb-plate: #EDEFF2; }
@media (prefers-color-scheme: light) { html:not([data-theme]) { --lb-plate: #EDEFF2; } }
/* the same selectors as the shared beige rules, so anything those leave bare (finding map, compact Design QA) stays bare */
html:not([data-theme="dark"]) :is(.pm-frame__stage, .pr-tl__vis, .cs-section .cs-pair .pm-media) { background-color: var(--lb-plate) !important; }
html:not([data-theme="dark"]) .cs-view .cs-qa { background: var(--lb-plate) !important; }
html:not([data-theme="dark"]) .cs-view .cs-qa__col { background: color-mix(in srgb, var(--lb-plate) 88%%, #000) !important; }
/* Run-in labels in prose ("What's next:") use the system's medium weight, never bold */
html:not(#lb-x):not(#lb-y) body .cs-view .cs-section p strong { font-weight: 500 !important; }
/* Facts row: the role in one line; skills as filled grey chips */
html:not(#lb-x) body .cs-facts .cs-skill-list { list-style: none !important; margin: 0 !important; padding: 0 !important; display: flex; flex-wrap: wrap; gap: 6px; }
html:not(#lb-x) body .cs-facts .cs-skill { list-style: none; margin: 0; font: 400 13px/1 "Instrument Sans", sans-serif; color: var(--color-text-secondary); padding: 6px 10px; border: 0; border-radius: 6px; background: var(--lb-plate); }  /* filled chips, no outline */
html:not([data-theme="dark"]) .cs-section .pr-cards .pr-card:not(.pr-note-card) .pr-card__thumb { background: var(--lb-plate) !important; }
/* one radius rule for every grey container: 8px, like Mensio's plates (stages, thumbs, goal cells, QA board, notes) */
html:not(#lb-x):not(#lb-y) body .cs-view.cs-view :is(.pm-frame__stage, .pr-tl__vis, .cs-section .pm-media, .pr-card__thumb, .pr-ig__goal, .om-fp__goal, .cs-qa, .ms-wf--paths, .lb-plate) { border-radius: 8px !important; }
/* title + description lists in a row, Mensio's finding-map style: a strong rule over each item, then the title and its line */
html:not(#lb-x):not(#lb-y) body .cs-view.cs-view .cs-points--grid > li { border: 0 !important; border-top: 1px solid var(--color-border-strong) !important; padding-top: var(--space-5) !important; }
/* step-note labels (Error risk, Delay risk, Design decision) and the TL;DR risk badges sit in the light grey container, no rule;
   their text keeps its colour (coral #A8442E for risks, 5.1:1 on the grey; the project accent for decisions) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view.cs-view .pr-flow__risk { background: var(--lb-plate) !important; border: 0 !important; border-radius: 8px !important; padding: var(--space-3) var(--space-4) !important; box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view.cs-view .pr-tlf__r { background: var(--lb-plate) !important; box-shadow: none !important; border-radius: 6px !important; padding: 3px 8px !important; color: #A8442E !important; }
/* one caps label: section labels, key-statement labels (Design goal, Our North Star, The opportunity, What I learned) and the facts row
   all share 11px tracked caps in the secondary grey (2026-12-10) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body :is(.ms-qi__k, .pr-ns__label, .om-ns__label, .om-callout__k, .cs-facts__list dt) { text-transform: uppercase !important; letter-spacing: .16em !important; font-size: 11px !important; line-height: 1.5 !important; font-weight: 400 !important; color: var(--color-text-secondary) !important; }
/* ---- wide layout (2026-12-14, after byclaireli.com): from 1280px the page centres on the work. The section nav sits in the
   empty left margin, the header and every figure share one centred media width (up to 1120px), and reading text keeps a
   centred 680px column. Below 1280px the earlier layout stands (nav column at 1024-1279, sticky tabs below). ---- */
@media (min-width: 1280px) {
  :root { --cs-m: min(1040px, calc(100vw - 400px)); --cs-t: 680px; }
  html:not(#lb-x) body .cs-wrap { max-width: none !important; padding-inline: 0 !important; }
  html:not(#lb-x) body .cs-wrap > :is(.cs-head, .cs-facts, .cs-end), html:not(#lb-x) body .cs-views > .pm-tabs__list,
  html:not(#lb-x) body #view-tldr > * { width: var(--cs-m) !important; max-width: none !important; margin-inline: auto !important; box-sizing: border-box; }
  html:not(#lb-x) body .cs-view > .cs-body { grid-template-columns: minmax(0, 1fr) var(--cs-m) minmax(0, 1fr) !important; gap: 0 !important; }
  html:not(#lb-x) body .cs-view > .cs-body > .cs-toc { grid-column: 1; justify-self: start; margin-left: 32px !important; width: calc((100vw - var(--cs-m)) / 2 - 48px); }
  html:not(#lb-x) body .cs-view > .cs-body > .cs-main { grid-column: 2; max-width: none !important; }
  html:not(#lb-x):not(#lb-y) body .cs-main > .cs-section > :is(.cs-eyebrow, .cs-h2, .cs-h3, .cs-prose, p, ul, ol, .cs-quote, .pm-panel--callout, .pm-panel--accent, .om-callout, .cs-pair:not(:has(.pm-media, img, video))) {
    max-width: var(--cs-t) !important; margin-left: 0 !important; margin-right: auto !important; box-sizing: border-box; }
  html:not(#lb-x):not(#lb-y) body .cs-view .lb-plate { margin-left: 0 !important; margin-right: 0 !important; border-radius: 8px !important; }  /* the colour plate stays inside the column too */
  html:not(#lb-x) body .cs-view > .cs-body > .cs-toc .pm-toc__item { font-size: 13px !important; line-height: 1.45 !important; }  /* the margin nav stays compact, one line per section */
}
/* before/after sliders fill their figure on every page (a centring stage had shrunk Procense's to its caption width) */
html:not(#lb-x) body .cs-view.cs-view .cs-ba { justify-self: stretch; width: 100%%; }
/* SWOT: each note sits on the grey plate as a small card (the grid itself stays on the paper) */
html:not(#lb-x):not(#lb-y) body .cs-view.cs-view .om-swot__paper { background: var(--ms-card, #F2F4F7) !important; border-top: 0 !important; border-radius: 8px !important; padding: var(--space-3) !important; aspect-ratio: auto; height: 100%%; }
html:not(#lb-x) body .cs-view.cs-view .om-swot__note { transform: none !important; }
html:not(#lb-x) body .cs-view.cs-view .om-swot__notes { align-items: stretch; padding-inline: 0 !important; }
</style>
<script>/* Clicking a screenshot opens it larger, as its (now quiet) View larger button does */
document.addEventListener("click", function (e) { var img = e.target.closest && e.target.closest(".cs-view [data-lb-item] img"); if (!img) return;
  var b = img.closest("[data-lb-item]").querySelector("[data-lb-open]"); if (b) b.click(); });
</script>
""" % {'P': _P}

# Sans trials, one page at a time (Serena, 2026-12-15: Manrope with the Source Serif 4 headings, OmniSynkAI first).
# Remove a page's entry to go back to Instrument Sans.
# Schibsted Grotesk's tabular figures also set colons and full stops at figure width (wide gaps in meta text), so its trial
# turns tabular figures off everywhere.
TRIAL_CSS = {'Schibsted Grotesk': ' html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w) body * { font-variant-numeric: normal !important; }'}
# Pages whose text sizes are rounded onto the even scale, and how odd sizes round (secondary text steps down, so body
# 16 stays dominant; 11 steps up to the 12 floor).
EVEN_SIZES = {'omnisynkai'}
# One spacing rhythm (Serena, 2026-12-15, OmniSynkAI): 80px between sections (80 above and below each hairline; plates
# 80 from their neighbours; was 48, read tight), 80px from a section's opening text to its first visual, 40px between elements, 48px before a sub-heading, 8px from a sub-heading to its text, 16px
# from a stat row to its source line.
_Q = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u) body .cs-view .cs-section .ms-qi.ms-qi--pair'
_F = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u) body .cs-view .om-fp'
_R = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u) body .cs-main'
RHYTHM = {'omnisynkai': (
    _R + ' { row-gap: 80px !important; }'
    + _R + ' > .cs-section { margin-top: 0 !important; margin-bottom: 0 !important; padding-top: 80px !important; padding-bottom: 0 !important; }'
    + _R + ' > :is(.cs-glance, .lb-plate) + .cs-section { padding-top: 0 !important; }'
    + _R + ' > .cs-glance + .cs-section[id] { padding-top: 80px !important; }'
    + _R + ' > :is(.lb-plate, .cs-glance) { margin-top: 0 !important; margin-bottom: 0 !important; }'
    + _R + ' > .cs-section > :not(.cs-h2) { margin-bottom: 0 !important; }'
    + _R + ' > .cs-section > * + * { margin-top: 40px !important; }'
    + _R + ' > .cs-section > :is(.cs-h2, .cs-eyebrow) + *, ' + _R + ' > .cs-section > .cs-h2 { margin-top: 0 !important; }'
    + _R + ' > .cs-section > * + .cs-h3 { margin-top: 48px !important; }'
    + _R + ' > .cs-section > .cs-h2 + .cs-prose + :not(.cs-prose, .cs-h3, .pm-meta-text, .cs-points) { margin-top: 80px !important; }'  # the section's opening text to its first visual: 80px (Serena)
    + _R + ' > .cs-section > .cs-h3 + * { margin-top: 8px !important; }'
    + _R + ' > .cs-section > :is(.pm-stats, .om-impact) + .pm-meta-text { margin-top: 16px !important; }'
    # the solution's before/after spans the whole content width from 1280px, 80px above the three seller questions;
    # the lessons use the section's left/right layout (Serena, 2026-12-15)
    + '@media (min-width: 1280px) { ' + _R + ' > .cs-section > .pm-frame:has(.cs-ba) { grid-column: 1 / -1 !important; } }'
    + _R + ' > .cs-section > .pm-frame:has(.cs-ba) + .om-asks { margin-top: 80px !important; }'
    + '@media (min-width: 1280px) { ' + _R + ' > .cs-section > .pm-frame .cs-ba { max-width: 880px; margin-inline: auto; } }'  # smaller screen, centred on the full-width plate (Serena)
    + _R + ' > .cs-section > .ms-learn { margin-top: 80px !important; padding-top: 80px !important; border-top: 1px solid var(--lb-hair, var(--color-border-subtle)) !important; }'  # the reflection opens like a section: hairline, 80px each side (Serena)
    + _R + ' .ms-learn .ms-learn__h { margin-bottom: 8px !important; }'
    + _R + ' .ms-learn .ms-learn__body > p { margin-bottom: 40px !important; }'
    + _R + ' .ms-learn .ms-learn__body > p:last-child { margin-bottom: 0 !important; }'
    # paired key statements side by side, each on its own rule; from 1280px they span the section on its two columns
    + ' ' + _Q + ' { display: grid !important; grid-template-columns: minmax(0, 1fr) !important; row-gap: 40px !important; padding: 0 !important; border-left: 0 !important; }'
    + ' ' + _Q + ' > .ms-qi__i { grid-column: auto !important; padding: 4px 0 4px 24px; border-left: 2px solid var(--color-text-primary); }'
    + ' ' + _Q + ' .ms-qi__t { max-width: 26em !important; }'
    + ' @media (min-width: 768px) { ' + _Q + ' { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) !important; column-gap: 48px !important; } }'
    # audit fixes (Serena, 2026-12-15): screenshot plates 16px like the other plates (cards 12, small items 8); stat row to source 16 everywhere
    + ' ' + _R + ' .pm-frame:has(> .pm-frame__stage :is(img, video)) { border-radius: 16px !important; }'
    + ' ' + _R + ' .cs-glance .pm-stats + .pm-meta-text { margin-top: 16px !important; }'
    # The problem keeps its heading pinned beside everything up to the v3 figure (the first full-width row), as other sections do
    + ' @media (min-width: 1280px) { ' + _R + ' > #problem > .cs-h2 { position: static !important; grid-row: 1 / span 9 !important; align-self: stretch !important; } ' + _R + ' > #problem > .cs-h2 > .cs-h2__pin { display: block; position: sticky; top: 96px; } }'
    # findings (Serena, 2026-12-15): the source as a badge; the design priorities in one grey column (rows touch, so the
    # cells read as one band, rounded at its top and bottom; hairlines run through the table as before)
    + ' ' + _F + ' .om-fp__src { margin-top: 12px !important; }'
    + ' ' + _F + ' .om-fp__src .pm-badge { letter-spacing: 0; text-transform: none; }'
    + ' @media (min-width: 768px) {'
    + ' ' + _F + ' .om-fp__head { padding-bottom: 0 !important; border-bottom: 0 !important; align-items: end; }'
    + ' ' + _F + ' .om-fp__head > span { padding-bottom: 12px; }'
    + ' ' + _F + ' .om-fp__head > span:last-child { padding: 20px 24px 12px !important; background: var(--ms-card, #F2F4F7); border-radius: 12px 12px 0 0; margin-bottom: -1px; position: relative; z-index: 1; }'
    + ' ' + _F + ' .om-fp__row.om-fp__row { padding-block: 0 !important; border-top: 0 !important; border-bottom: 0 !important; }'  # no row lines (Serena): space and the grey column carry the table
    + ' ' + _F + ' .om-fp__row > * { padding-block: 24px; align-self: stretch; }'
    + ' ' + _F + ' .om-fp__row > .om-fp__arrow { margin-top: 0; padding-top: 27px; }'
    + ' ' + _F + ' .om-fp__row .om-fp__goal.om-fp__goal { padding: 24px !important; background: var(--ms-card, #F2F4F7) !important; border-radius: 0 !important; margin-bottom: -1px !important; position: relative; z-index: 1; }'
    + ' ' + _F + ' .om-fp__row.om-fp__row:last-child { border-bottom: 0 !important; }'
    + ' ' + _F + ' .om-fp__row:last-child .om-fp__goal.om-fp__goal { border-radius: 0 0 12px 12px !important; }'
    + ' }'
    # sections with full-width rows keep their heading static at the top; it spans the first two rows on the right so a
    # short intro doesn't leave a gap under it
    + '@media (min-width: 1280px) { ' + _R + ' > .cs-section:has(> :is(.ms-feats, .ms-learn, .om-asks)) > .cs-h2 { grid-row: 1 / span 2 !important; margin-bottom: 0 !important; } }'
)}
# Mensio takes OmniSynkAI's refinements (Serena, 2026-12-15: 'Start with Mensio'): the same rhythm, minus the
# OmniSynkAI-only pinned Problem heading (Mensio's #problem is a different section)
RHYTHM['mensio'] = re.sub(r' @media \(min-width: 1280px\) \{ [^{]*#problem > \.cs-h2 \{[^}]*\} [^{]*\{[^}]*\} \}', '', RHYTHM['omnisynkai'])
assert '#problem' not in RHYTHM['mensio'] and 'row-gap: 80px' in RHYTHM['mensio']
RHYTHM['mensio'] += _R + ' > .cs-section > * + .cs-sub { margin-top: 48px !important; }'  # labelled sub-blocks open like sub-headings
RHYTHM['mensio'] += _R + ' .ms-fm .ms-fm__fig.ms-fm__fig { font-size: 32px !important; }'  # the findings' figures match the stat rows
# Mensio pilot (Serena, 2026-12-17, after bradleyziffer.com; DRAFT copy): a question over each section heading, goals up front
# scored at the end, one big-number moment, and tradeoff notes. Mensio only until Serena reviews it.
_MP = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u):not(#lb-t) body .cs-main'
_PILOT = ''  # shared by every page that takes the pilot's parts (Mensio, then OmniSynkAI, 2026-12-17)
_PILOT += ''.join(_MP + r for r in [
    ' .cs-h2 .cs-q { display: block; margin: 0 0 8px; font: 500 14px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--ms-th-blue) !important; }',
    ' :is(.ms-goals__k, .ms-to__k) { margin: 0 0 16px !important; font: 400 12px/18px "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase; color: var(--color-text-secondary) !important; }',
    ' :is(.ms-goals__l, .ms-score__l) { list-style: none; margin: 0 !important; padding: 0 !important; display: grid; gap: 24px; }',
    ' :is(.ms-goals__l, .ms-score__l) > li { margin: 0; padding: 16px 0 0; border-top: 1px solid var(--color-border-subtle); }',
    ' .ms-goals__h { margin: 0 0 4px !important; font: 500 16px/24px "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary) !important; }',
    ' :is(.ms-goals__l, .ms-score__l) p { margin: 0 !important; font: 400 14px/21px "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; }',
    ' .ms-score__l .ms-score__st { display: inline-flex; align-items: center; gap: 8px; margin: 4px 0 8px !important; font-size: 12px !important; line-height: 18px !important; letter-spacing: .16em !important; text-transform: uppercase; color: var(--color-text-primary) !important; }',
    ' .ms-score__st i { width: 8px; height: 8px; border-radius: 50%; flex: none; box-shadow: inset 0 0 0 1px var(--color-text-secondary); }',
    ' .ms-score__st[data-st="done"] i { background: var(--color-text-primary); box-shadow: none; }',
    ' .ms-big__row { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 32px; align-items: start; }',
    ' .ms-big__n { margin: 0 !important; font: 400 112px/.9 "Source Serif 4", Georgia, serif !important; letter-spacing: -.03em !important; color: var(--color-text-primary) !important; }',
    ' .ms-big__t p { margin: 0 !important; font: 400 16px/26px "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; }',
    ' .ms-big__t .ms-big__h { margin: 0 0 8px !important; font: 400 24px/1.3 "Source Serif 4", Georgia, serif !important; letter-spacing: -.01em !important; color: var(--color-text-primary) !important; text-wrap: balance; }',
    ' .ms-to { margin: 0; padding: 4px 0 4px 20px; border-left: 1px dashed var(--color-border-strong); max-width: 600px; background: none; }',
    ' .ms-to .ms-to__k { margin-bottom: 6px !important; }',
    ' .ms-to__t { margin: 0 !important; font: 400 14px/22px "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; }',
    ' .ms-big + .pm-stats { margin-top: 40px !important; }',
])
_PILOT += '@media (min-width: 640px) { ' + _MP + ' :is(.ms-goals__l, .ms-score__l) { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; } }'
# card sets read as one: rows line up across cards (subgrid), so a title that wraps never pushes its neighbour's text out of line
# (Serena, 2026-12-17: card copy a set width and height, clean on web)
_PILOT += ''.join(_MP + r for r in [
    ' .ms-goals__l > li { display: grid; grid-row: span 2; grid-template-rows: subgrid; row-gap: 4px; align-content: start; }',
    ' .ms-score__l > li { display: grid; grid-row: span 3; grid-template-rows: subgrid; row-gap: 8px; align-content: start; }',
    ' .ms-score__l .ms-score__st { margin: 0 !important; }',
    ' :is(.ms-goals__l, .ms-score__l) .ms-goals__h { margin: 0 !important; text-wrap: balance; max-width: 12em; }',  # every goal title on two lines, so no column has a gap under its title
    ' .ms-fm__cols > li { grid-row: span 2; grid-template-rows: subgrid !important; row-gap: 24px !important; align-content: start !important; }',
    ' .ms-fm__cols .ms-fm__t { text-wrap: pretty !important; margin: 0 !important; }',
    ' .ms-fm__cols .ms-fm__stat { align-self: end; margin: 0 !important; }',
    ' .ms-big__t { max-width: 34em; }',
    ' .ms-big > .ms-goals__k { margin-bottom: 32px !important; }',  # the label clears the big serif's tall ascenders (Serena, 2026-12-17)
])
_PILOT += '@media (max-width: 639px) { ' + _MP + ' .ms-big__row { grid-template-columns: minmax(0, 1fr); gap: 16px; } ' + _MP + ' .ms-big__n { font-size: 80px !important; } }'
RHYTHM['mensio'] += _PILOT
RHYTHM['omnisynkai'] += _PILOT.replace('--ms-th-blue', '--om-q') + _MP + ' { --om-q: #5B43E8; }' + '@media (prefers-color-scheme: dark) { html:not([data-theme="light"]) body .cs-main { --om-q: #A99BFF !important; } } html[data-theme="dark"] body .cs-main { --om-q: #A99BFF !important; }'
RHYTHM['omnisynkai'] += ''.join(_MP + r for r in [' .ms-score__l .ms-score__fig { margin: 0 !important; font: 500 32px/1.1 "Instrument Sans", sans-serif !important; letter-spacing: -.02em !important; color: var(--color-text-primary) !important; }',
    ' .ms-score + .om-source { margin-top: 16px !important; }'])
# a heading with no intro text sits straight over the full-width rows: 80px to the first one, like any opening text to its visual
RHYTHM['mensio'] += '@media (min-width: 1280px) { ' + _R + ' > .cs-section > .cs-h2.cs-h2:has(+ .ms-feats) { grid-row: 1 !important; margin-bottom: 80px !important; } }'
EVEN_SIZES.add('mensio')
# One definition per atom, read by every case study in ATOM_PAGES (Serena, 2026-12-15: absolute parity; Mensio and
# OmniSynkAI so far). Layout and page-only components stay in their builders; type, colour, radius and padding live here.
_A = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u) body .cs-wrap '
def _atom(sel, css):
    return ' ' + _A + ':is(' + sel + ') { ' + ' '.join(d.strip() + ' !important;' for d in css.split(';') if d.strip()) + ' }'
ATOMS = ''.join((
    # text: caps label 12/18, meta 12/18, small 14/21, body 16/26, card title 16/1.4, figure 32
    _atom('.pm-frame__index, .cs-sub__k, .ms-fm__key, .ms-qi__k, .ms-learn__k, .ms-os__bl, .om-ask__k, .om-lim__k, .om-lin__k, .om-fp__head > span',
          'font-size: 12px; font-weight: 400; line-height: 18px; letter-spacing: .16em; text-transform: uppercase'),
    _atom('.om-lin__card:not(.om-lin__card--brief) .om-lin__k', 'color: var(--color-text-secondary)'),
    _atom('.pm-meta-text, .ms-map__title, .ms-map__ax > span, .ms-map__lbl > small, .cs-tl__facts dt, .ms-lr__lab, .om-swot__tag, .om-lin__me', 'line-height: 18px'),
    _atom('.ms-fm__lab, .om-lim__od, .ms-spec__list > li, .om-lim__in li > span, .om-lim__o, .om-lin__q', 'font-size: 14px; line-height: 21px'),
    _atom('.ms-exb__txt > p, .ms-feat__txt > p, .ms-learn__body > p, .om-ask__p, .om-lg__d', 'font-size: 16px; line-height: 26px'),
    _atom('.pm-panel__title, .om-swot__head h4, .pr-note__t', 'font-size: 16px; font-weight: 500; line-height: 1.4'),
    _atom('.ms-fm .ms-fm__fig', 'font-size: 32px; letter-spacing: -.02em; color: var(--color-text-primary)'),
    _atom('.om-ask__q', 'line-height: 1.25'),
    _atom('.cs-main figcaption.pm-frame__caption > span:not(.pm-frame__index), .lb-plate > figcaption', 'font-size: 14px; line-height: 21px'),
    _atom('.cs-main figcaption.pm-frame__caption:not(.ms-exb__c *)', 'margin-top: 16px; padding-top: 0'),
    # the description under the title runs as wide as the title's column
    _atom('.cs-head .cs-subtitle', 'max-width: 612px; text-wrap: pretty'),
    # badges and numbers: badge 12/400; a number in a circle 12/500; annotation and map circles 24, step circles 28
    _atom('.cs-main .pm-badge', 'font-weight: 400'),
    _atom('.ms-map__n, .ms-lr__n > b, .ms-sg__n > b, .om-lg__n, .om-mk__n, .pr-flow__n', 'font-weight: 500'),
    _atom('.ms-map__n, .ms-lr__n', 'width: 24px; height: 24px'),
    _atom('.pr-flow__n', '--ring: var(--color-bg-canvas)'),  # the gap round a step circle is the surface it sits on
    _atom('.ms-sg:not(.is-expanded) .ms-sg__rail', '--color-bg-sunken: var(--ms-card, #F2F4F7)'),
    _atom('.pr-flow__n', 'width: 28px; height: 28px; margin-block: 2px'),
    # containers: card 12px radius and 20px padding on the one grey; screens inside a plate 8px with a hairline ring
    _atom('.pr-flow__risk', 'background: var(--ms-card, #F2F4F7); border-radius: 12px; padding: 20px'),
    _atom('.om-lin__card', 'padding: 20px'),
    _atom('.om-ask__plate', 'padding: 24px') .replace(' html', ' @media (max-width: 767px) { html', 1) + ' }',
    _atom('.om-ask__plate', 'padding: 56px').replace(' html', ' @media (min-width: 1024px) { html', 1) + ' }',
    _atom('.ms-shot, .om-shot', 'border-radius: 8px'),
    _atom('.ms-sg__video, .om-video', 'box-shadow: 0 0 0 1px rgba(16, 24, 40, .08)'),
    # below 1024px the section links scroll away and the current-section label alone stays under the masthead
    _atom('.cs-toc', 'position: static').replace(' html', ' @media (max-width: 1023px) { html', 1) + ' }',
    # below 1280px the section grid adds a 24px row gap; a sub-heading still sits 8px over its text
    ' @media (max-width: 1279px) { ' + _R + ' > .cs-section > .cs-h3 + * { margin-top: -16px !important; } }',
    _atom('.pm-btn--ghost.pm-btn--xs, .pm-btn--ghost.pm-btn--xs > span', 'letter-spacing: 0; text-transform: none'),  # Pause and Play read the same everywhere
    # one hairline colour for page structure
    _atom('.cs-section > .ms-learn, .cs-points > li', 'border-top-color: var(--color-border-subtle)'),
    _atom('.cs-head__rule', 'background: var(--color-border-subtle)'),
))
ATOM_PAGES = ('mensio', 'omnisynkai', 'procense', 'apple')  # apple: the public page and the unlocked one (build_apple_full)
RHYTHM['apple'] = RHYTHM['mensio']
# the pilot's parts in Apple's ink grey; a scorecard with no status rows (Serena, 2026-12-17)
RHYTHM['apple'] += _MP + ' { --ms-th-blue: #4A4F57; } html[data-theme="dark"] body .cs-main { --ms-th-blue: #B8BDC6 !important; } @media (prefers-color-scheme: dark) { html:not([data-theme="light"]) body .cs-main { --ms-th-blue: #B8BDC6 !important; } }' + _MP + ' .ms-score__l--plain > li { grid-row: span 2; }'
EVEN_SIZES.add('apple')
RHYTHM['procense'] = RHYTHM['mensio']  # Procense joins on the same rhythm (Serena, 2026-12-15)
# the pilot's parts (in RHYTHM['mensio']) in Procense's blue; four goals score two by two (Serena, 2026-12-17)
RHYTHM['procense'] += _MP + ' { --ms-th-blue: #2B5A93; } html[data-theme="dark"] body .cs-main { --ms-th-blue: #8FB4E3 !important; } @media (prefers-color-scheme: dark) { html:not([data-theme="light"]) body .cs-main { --ms-th-blue: #8FB4E3 !important; } }'
RHYTHM['procense'] += _MP + ' .ms-score__l--plain > li { grid-row: span 2; }'  # no status row: the label says how each goal shipped (Serena, 2026-12-17)
RHYTHM['procense'] += '@media (min-width: 640px) { ' + _MP + ' .ms-score__l:has(> li:nth-child(4)) { grid-template-columns: repeat(2, minmax(0, 1fr)); row-gap: 8px; } ' + _MP + ' .ms-score__l:has(> li:nth-child(4)) > li:nth-child(n+3) { margin-top: 32px; } }'  # a margin, not row-gap: a subgrid would spread the gap into its own rows
EVEN_SIZES.add('procense')
for _p in ATOM_PAGES:
    RHYTHM[_p] += ATOMS
for _p, _c in (('omnisynkai', '#5B43E8'), ('procense', '#2B5A93'), ('apple', 'var(--color-text-secondary)')):
    RHYTHM[_p] += ' html:not(#lb-a):not(#lb-b).ms-rv .rv.rv-in { opacity: 1 !important; transform: none !important; }'
    RHYTHM[_p] += ' html .ms-prog i { background: ' + _c + ' !important; }'  # the reading line takes the project's colour
# Procense's own components on the shared atoms (Serena, 2026-12-15)
_G = 'html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w):not(#lb-v):not(#lb-u) body .cs-wrap .cs-view.cs-view .pr-ig'
RHYTHM['procense'] += ''.join((
    ' html:not(#lb-a) { --lb-plate: var(--ms-card, #F2F4F7) !important; }',  # one grey for every plate and card
    # annotation dots in ink like the other two (were coral); white with an ink ring in dark mode; the paper form stays light
    _atom('.cs-views', '--color-annotation: var(--color-text-primary); --color-text-on-annotation: var(--color-bg-canvas)'),
    _atom('.pr-paper', '--color-annotation: #0B1220; --color-text-on-annotation: #fff'),
    _atom('.pr-mk--n', 'box-shadow: 0 0 0 var(--ring, 2px) var(--color-text-on-annotation)'),
    _atom('.pr-note-card .pm-card__summary', 'font-size: 16px; line-height: 26px; padding-inline: 0'),
    _atom('.pr-note-card :is(.pm-card__title, .pr-note-card__btn)', 'padding-inline: 0'),
    _atom('.pr-ig__k, .pr-ig__head > span', 'font-size: 12px; line-height: 18px; letter-spacing: .16em; color: var(--color-text-secondary)'),
    _atom('.pr-anim-btn, .pr-anim-btn > span', 'letter-spacing: 0; text-transform: none'),
    _atom('.pr-card__thumb', 'border-radius: 12px'),
    _atom('.pr-sketches img', 'border-radius: 8px'),
    _atom('.cs-pair > .pm-panel:not(:has(img))', 'padding-top: 0'),
    # the before/after spans the full width, so this heading holds still instead of sliding over it
    ' @media (min-width: 1280px) { ' + _R + ' > .cs-section:has(> .pm-frame .cs-ba) > .cs-h2 { position: static !important; grid-row: 1 / span 2 !important; margin-bottom: 0 !important; } }',
    # goals: one continuous grey column, no lines, as OmniSynkAI's findings
    ' @media (min-width: 768px) { '
    + _G + ' { row-gap: 0 !important; } ' + _G + ' .pr-ig__head { margin-bottom: 0 !important; padding-bottom: 0 !important; border: 0 !important; align-items: end !important; } '
    + _G + ' .pr-ig__head > span { padding-bottom: 12px !important; } '
    + _G + ' .pr-ig__head > span:last-child { padding: 20px 24px 12px !important; background: var(--ms-card, #F2F4F7); border-radius: 12px 12px 0 0; } '
    + _G + ' .pr-ig__list { border-top: 0 !important; margin-top: 0 !important; } '
    + _G + ' .pr-ig__row.pr-ig__row { border: 0 !important; align-items: start !important; } '
    + _G + ' .pr-ig__row .pr-ig__goal.pr-ig__goal { border-radius: 0 !important; justify-content: start !important; } '
    + _G + ' .pr-ig__row:last-child .pr-ig__goal.pr-ig__goal { border-radius: 0 0 12px 12px !important; } '
    + _G + ' .pr-ig__row > .pr-ig__arrow { margin-top: 3px !important; } }',
))
# Apple's public page: the LinkedIn link belongs to the text above it; 80px to the blurred plate
# SWOT notes as the unlocked Apple page's stickies (Serena, 2026-12-15): square paper, soft shadow, text then source; one
# colour per quadrant, repeated on its marker. Paper stays light in dark mode.
RHYTHM['omnisynkai'] += ''.join(_atom(q, '--nt: %s; --nr: %s' % c) for q, c in (
    ('.om-swot .om-swot__q--success', ('#D5ECD5', '#86B586')), ('.om-swot .om-swot__q--error', ('#F7D6DE', '#C98A9A')),
    ('.om-swot .om-swot__q--info', ('#D8E7F8', '#7F9FC4')), ('.om-swot .om-swot__q--warning', ('#FAEDB3', '#C9AF45')))) + ''.join((
    _atom('.om-swot .om-swot__sw', 'background: var(--nt); box-shadow: inset 0 0 0 1px var(--nr)'),
    _atom('.om-swot .om-swot__notes', 'gap: 8px'),
    _atom('.om-swot .om-swot__note .om-swot__paper', 'background: var(--nt); border-radius: 0; padding: 12px; gap: 12px; justify-content: space-between; box-sizing: border-box; box-shadow: 0 1px 1px rgb(16 24 40 / 6%), 0 6px 10px -6px rgb(16 24 40 / 22%)'),
    _atom('.om-swot .om-swot__note .om-swot__txt', 'font-size: 14px; line-height: 20px; font-weight: 400; color: #1F2430'),
    _atom('.om-swot .om-swot__note .om-swot__tag', 'font-size: 12px; line-height: 18px; color: #4A5160')))
RHYTHM['apple'] += _R + ' > .cs-section > .cs-h2 + .cs-prose + .aq-cta.aq-cta.aq-cta.aq-cta { margin-top: 8px !important; }' + _R + ' > .cs-section > .aq-cta + .aq-plate.aq-plate { margin-top: 80px !important; }'
EVEN_MAP = {9.0: 10, 11.0: 12, 11.5: 12, 13.0: 12, 15.0: 14, 17.0: 16, 19.0: 18, 21.0: 20, 23.0: 24, 25.0: 24, 27.5: 28, 33.0: 32}
SANS_TRIAL = {'omnisynkai': ('Manrope', 'https://fonts.googleapis.com/css2?family=Manrope:wght@400..700&display=swap')}  # Schibsted Grotesk and Libre Franklin also tried (2026-12-15)
# Serif trials: every Source Serif 4 / Instrument Serif on the page becomes this face, with extra CSS (Serena, 2026-12-15:
# Fraunces Light with its soft axis up, paired with Manrope).
SERIF_TRIAL = {'omnisynkai': ('Newsreader', 'https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800&display=swap',
    ' html { font-optical-sizing: auto; }'
    ' html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w) body :is(.cs-end__k, .cs-next__title, .cs-end b, .cs-next b) { font-weight: 400 !important; }'
    ' html:not(#lb-x):not(#lb-y):not(#lb-z):not(#lb-w) body .cs-title { font-weight: 400 !important; }')}  # Fraunces Light (soft) tried first; Newsreader at 500 (Serena, 2026-12-15)
SANS_TRIAL['mensio'] = SANS_TRIAL['omnisynkai']
SERIF_TRIAL['mensio'] = SERIF_TRIAL['omnisynkai']
SANS_TRIAL['procense'] = SANS_TRIAL['omnisynkai']
SERIF_TRIAL['procense'] = SERIF_TRIAL['omnisynkai']
SANS_TRIAL['apple'] = SANS_TRIAL['omnisynkai']
SERIF_TRIAL['apple'] = SERIF_TRIAL['omnisynkai']
EDITORIAL = {'procense': 'mensio', 'omnisynkai': 'mensio', 'apple': 'mensio'}  # pages that share Mensio's layout block
PAGE_CSS = {
    'mensio': """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400..700&display=swap"><style>/* ---- Mensio trial (2026-12-14, Serena): editorial calm. One family, Instrument Sans, everywhere (Serena: no third typeface);
   the title and section headings are 500 at text sizes so a heading sits on one line. One 720px column beside the
   nav; diagrams sit open on the paper; screens and recordings sit in a soft card with the caption inside; figure switches are block tabs. ---- */
@media (min-width: 1280px) { html:root:not(#lb-x) { --cs-m: 720px; --cs-t: 720px; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-title { font: 400 clamp(30px, 2.8vw, 40px)/1.15 "Source Serif 4", Georgia, serif !important; letter-spacing: -.015em !important; font-optical-sizing: auto; text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-h2, .cs-tldr__h, .pr-tl__h) { font: 400 clamp(20px, 1.6vw, 23px)/1.3 "Source Serif 4", Georgia, serif !important; letter-spacing: -.01em !important; font-optical-sizing: auto; text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-h3 { font: 500 17px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; margin-top: var(--space-10) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.pm-stats__value, .cs-tl__facts dd b, .ms-fm .ms-fm__fig) { font: 500 28px/1.1 "Instrument Sans", sans-serif !important; letter-spacing: -.01em !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.ms-qi__t, .pr-ns__text, .om-callout__t) { font: 500 18px/1.45 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-quote blockquote p { font: 500 21px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub { margin-top: var(--space-12) !important; gap: var(--space-2) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub .cs-sub__k { font: 400 13px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; text-transform: none !important; color: var(--color-text-tertiary) !important; margin: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub :is(h3, h4, .cs-sub__t) { font: 500 21px/1.35 "Instrument Sans", sans-serif !important; letter-spacing: -.01em !important; margin: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub + :is(.pm-stats, .cs-prose, .ms-nc) { margin-top: var(--space-6) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub + .pm-stats + .cs-sub { margin-top: var(--space-16) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-views > .pm-tabs__list .pm-tabs__tab { font-family: "Instrument Sans", sans-serif !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-views > .pm-tabs__list .pm-tabs__tab > :first-child { font: 500 17px/1.3 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main .cs-section { padding-block: var(--space-12) !important; }
/* diagrams: open on the paper, no plate, no hairline */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .pm-frame > .pm-frame__stage:not(:has(img, video)) { background: none !important; padding: 0 !important; border: 0 !important; box-shadow: none !important; }
/* screens and recordings: one soft card a shade off the paper, the caption inside it */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .pm-frame:has(> .pm-frame__stage :is(img, video)) { background: var(--ms-card) !important; border-radius: 12px !important; padding: var(--space-6) var(--space-6) var(--space-5) !important; box-sizing: border-box; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .pm-frame:has(> .pm-frame__stage :is(img, video)) > .pm-frame__stage { background: none !important; padding: 0 !important; border-radius: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .pm-frame:has(> .pm-frame__stage :is(img, video)) > figcaption { margin-top: var(--space-4) !important; }
:root { --ms-card: #F2F0EC; }  /* soft warm plate (Audrey's); was #F1F1EF, then #EFECE6 */ html[data-theme="dark"] { --ms-card: var(--color-bg-surface); }
@media (prefers-color-scheme: dark) { html:not([data-theme]) { --ms-card: var(--color-bg-surface); } }
/* big image plates (Serena: "big images that work as the plates, like an editorial"): from 1440px (clear of the side nav) a screen card runs 120px past the
   720px text column on each side (960 wide, Claire Li's media width); diagrams stay at the text width */
/* (retired 2026-12-14: Bradley layout) */
/* spotlight annotations (trial on The old builder): the screen dims behind a clear box around the part a note is about; one at a time,
   the first by default, the hovered or focused note's otherwise. Numbers are small ink tags, not coral badges. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spot { position: absolute; transform: none !important; margin: 0 !important; padding: 0 !important; background: none !important; border: 0 !important; border-radius: 6px;
  box-shadow: 0 0 0 1.5px rgba(255, 255, 255, .95), 0 0 0 200vmax rgba(24, 28, 38, .38); opacity: 0; transition: opacity .25s ease; cursor: default; z-index: 1; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spot__n { display: none !important; position: absolute; left: -2px; bottom: calc(100%% + 6px); min-width: 20px; height: 20px; padding: 0 6px; box-sizing: border-box; border-radius: 4px;
  background: #fff; color: var(--color-text-primary); font: 600 12px/20px "Instrument Sans", sans-serif; text-align: center; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann__img:has(.ms-spot) { overflow: hidden; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann:not(:has(.ms-spot:is(.is-hover, :focus-visible, .is-flash))) .ms-spot:first-of-type,
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spot:is(.is-hover, :focus-visible, .is-flash) { opacity: 1; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann:has(.ms-spot) .pr-mk--key { background: none !important; color: var(--color-text-tertiary) !important; box-shadow: none !important; border: 1px solid var(--color-border-strong) !important; font-weight: 500 !important; }
@media (prefers-reduced-motion: reduce) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spot { transition: none; } }
/* the side nav keeps to its own margin, so its links never sit over a wide card (they were 312px wide and caught clicks on the old builder's Start tab) */
@media (min-width: 1280px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body > .cs-toc { width: 172px !important; } }
/* the Guided Setup colour plate is a big editorial plate: 1040px from 1440px, with a slimmer inner margin so the screen fills it */
/* (retired 2026-12-14: Bradley layout) */
/* ---- Blended layout (2026-12-14, Serena: "blend the best parts of Audrey and Andrea, with Bradley's variation in layouts").
   Andrea Vollendorf: one 720px reading column, the section list in the left margin, serif headings under small caps labels,
   stats in outlined cards. Audrey Leo: a hero plate first, then the title, one-line description and four meta columns; key points
   as soft cards; key statements as one centred card. Bradley Ziffer: wide rows that break out of the column (the hero, the six
   design decisions as alternating screen + text rows, the big outcome numbers) and the lesson beside a sticky question.
   Wide rows are --ms-wide: up to 960px, kept clear of the side nav. ---- */
:root { --ms-wide: 100%%; }
@media (min-width: 1280px) { :root { --ms-wide: min(960px, 100vw - 440px); } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap { display: flex !important; flex-direction: column; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-hero-well { order: 1; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head { order: 2; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts { order: 3; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-views { order: 4; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-end { order: 5; }
/* hero plate (Audrey, Bradley) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-hero-well { width: var(--ms-wide, 100%%) !important; max-width: none !important; margin: var(--space-6) auto 0 !important; border-radius: 16px !important; overflow: hidden; }
@media (max-width: 1023px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-hero-well { width: auto !important; margin-inline: 0 !important; border-radius: 12px !important; } }
/* title, description, meta (Audrey) in the reading column (Andrea) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > :is(.cs-head, .cs-facts) { width: var(--cs-m, 100%%) !important; max-width: 100%% !important; margin-inline: auto !important; box-sizing: border-box; text-align: left !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head { padding: var(--space-12) 0 0 !important; margin-bottom: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-kicker { margin: 0 0 var(--space-4) !important; }
/* subtitle: one line under the title saying what the project is; the dek follows as the longer intro (Serena, 2026-12-15) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-subtitle { margin: var(--space-3) 0 0 !important; max-width: 60ch; font: 400 17px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; text-wrap: balance; }
/* header with a subtitle (Serena, 2026-12-15): title and subtitle 12px apart, a hairline under them, then the dek;
   the facts' labels in the title's ink, their values in the subtitle's grey */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head:has(.cs-subtitle) { row-gap: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-head__rule { height: 1px; margin: var(--space-8) 0 0; background: var(--lb-hair, var(--color-border-subtle)); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-head__rule + .cs-dek { margin-top: var(--space-8) !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body:has(.cs-subtitle) .cs-wrap > .cs-facts dt { color: var(--color-text-primary) !important; font-size: 16px !important; line-height: 22px !important; }
/* the facts sit flush right: the column shrinks to its longest line, which ends on the hero's right edge (Serena, 2026-12-15) */
@media (min-width: 1280px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body:has(.cs-subtitle) .cs-wrap > .cs-facts.cs-facts { justify-self: end !important; width: max-content !important; max-width: 100%% !important; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body:has(.cs-subtitle) .cs-wrap > .cs-facts dd { color: var(--color-text-secondary) !important; font-size: 14px !important; line-height: 22px !important; }
/* text sizes on even steps only (Serena, 2026-12-15): subtitle 14, dek 16 */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-subtitle.cs-subtitle { font-size: 14px !important; line-height: 22px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head:has(.cs-subtitle) .cs-dek.cs-dek { font-size: 16px !important; line-height: 26px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-subtitle + .cs-dek { margin-top: var(--space-8) !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-title { margin: 0 !important; max-width: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-dek { margin: var(--space-4) 0 0 !important; max-width: 60ch; font: 400 15px/1.6 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; text-wrap: pretty; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts { margin-top: var(--space-10) !important; padding: 0 0 var(--space-10) !important; border: 0 !important; border-bottom: 1px solid var(--color-border-subtle) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts .cs-facts__list { display: grid !important; grid-template-columns: repeat(2, minmax(0, 1fr)) !important; gap: var(--space-5) var(--space-6) !important; border: 0 !important; padding: 0 !important; }
@media (min-width: 640px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts .cs-facts__list { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; max-width: 480px; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts .cs-facts__list > div { border: 0 !important; padding: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dt { font: 400 12px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; text-transform: none !important; color: var(--color-text-tertiary) !important; margin: 0 0 6px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dd { display: block; margin: 0 !important; font: 400 15px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-skill-list { display: block !important; padding: 0 !important; margin: 0 !important; list-style: none; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-skill-list > .cs-skill { display: block !important; background: none !important; padding: 0 !important; border: 0 !important; font: inherit !important; color: inherit !important; }
/* At a glance: the three points as soft cards (Audrey), the stats as outlined cards (Andrea) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance { border-bottom: 0 !important; padding-bottom: 0 !important; }
@media (min-width: 640px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows { gap: var(--space-3) !important; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows > div { background: var(--ms-card); border-radius: 12px; padding: var(--space-5); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows dt { font: 600 15px/1.4 "Instrument Sans", sans-serif !important; color: var(--color-text-primary) !important; margin: 0 0 6px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows dd { font: 400 14px/1.55 "Instrument Sans", sans-serif !important; margin: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance .cs-glance__stats { margin-top: var(--space-3) !important; display: grid !important; grid-template-columns: repeat(3, minmax(0, 1fr)) !important; gap: var(--space-3) !important; border: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance .cs-glance__stats > * { border: 1px solid var(--color-border-subtle) !important; border-radius: 12px; padding: var(--space-5) !important; margin: 0 !important; }
/* blocks that are size containers would shrink to nothing in the section grid: give them the column (OmniSynkAI's version timeline) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .om-tl { width: 100%%; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .ms-learn.ms-learn--cards, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section .ms-learn.ms-learn--cards { grid-template-columns: minmax(0, 1fr) !important; row-gap: var(--space-8) !important; width: auto; margin-inline: 0; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main .ms-learn.ms-learn--cards .ms-learn__q { position: static !important; }
/* text to cards: 40px, so a paragraph never sits on a card's edge (Serena, 2026-12-15) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section > .cs-prose + :is(.cs-points--grid, .om-fp, .om-lessons) { margin-top: var(--space-10) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .ms-learn + .om-credit { margin-top: var(--space-12) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .om-asks + * { margin-top: var(--space-16) !important; }
/* the three stats sit under the three cards, column for column (Serena, 2026-12-15) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-glance .cs-glance__stats { column-gap: var(--space-3) !important; }
/* key statements: one centred card (Audrey's How might we) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi { background: var(--ms-card) !important; border: 0 !important; border-radius: 12px !important; box-shadow: none !important; padding: var(--space-10) var(--space-8) !important; text-align: center; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi::before { display: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi .ms-qi__k { margin: 0 0 var(--space-3) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi .ms-qi__t { font: 400 22px/1.35 "Source Serif 4", Georgia, serif !important; max-width: 30ch; margin-inline: auto !important; text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi .ms-qi__t + .ms-qi__k { margin-top: var(--space-8) !important; }
/* the six design decisions: alternating rows, wide (Bradley) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section .ms-feats { width: var(--ms-wide, 100%%); margin-inline: calc((100%% - var(--ms-wide, 100%%)) / 2); display: grid; gap: var(--space-16); margin-block: var(--space-10); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat { display: grid; gap: var(--space-5); align-items: center; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__media { background: var(--ms-card); border-radius: 16px; padding: clamp(20px, 3vw, 40px); display: grid; place-items: center; overflow: hidden; min-height: 220px; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__media img { width: 100%%; height: auto; border-radius: 8px; box-shadow: 0 0 0 1px rgba(16,24,40,.06), 0 12px 28px -14px rgba(16,24,40,.25); background: #fff; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg { width: 100%%; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg .ms-seg-steps { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-5) var(--space-3); }
@media (min-width: 560px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg .ms-seg-steps { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg .ms-seg-steps__bar { height: 6px; background: #fff; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg .ms-seg-steps__bar i { width: 100%%; background: #175CFF; opacity: calc(.35 + var(--k, 0) * .13); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg li:nth-child(2) { --k: 1; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg li:nth-child(3) { --k: 2; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg li:nth-child(4) { --k: 3; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg li:nth-child(5) { --k: 4; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg li:nth-child(6) { --k: 5; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__seg .ms-seg-steps__lab { color: var(--color-text-primary); font-size: 12px; line-height: 1.35; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__h { margin: 0 0 var(--space-3) !important; font: 400 23px/1.3 "Source Serif 4", Georgia, serif !important; color: var(--color-text-primary); text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__txt p { margin: 0; font: 400 15px/1.6 "Instrument Sans", sans-serif; color: var(--color-text-secondary); text-wrap: pretty; }
@media (min-width: 768px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat { grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr); gap: var(--space-10); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat:nth-child(even) { grid-template-columns: minmax(0, 1fr) minmax(0, 1.65fr); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat:nth-child(even) > .ms-feat__media { order: 2; }
}
/* what I learned, beside a sticky question (Bradley) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section .ms-learn { margin-top: var(--space-16); display: grid; gap: var(--space-6); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__q { margin: 0; font: 400 22px/1.3 "Source Serif 4", Georgia, serif; color: var(--color-text-tertiary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__h { margin: 0 0 var(--space-3) !important; font: 400 23px/1.3 "Source Serif 4", Georgia, serif !important; color: var(--color-text-primary); text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__body > p { margin: 0 0 var(--space-10); font: 400 16px/1.6 "Instrument Sans", sans-serif; color: var(--color-text-secondary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__body > p:last-child { margin-bottom: 0; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-learn__body .ms-learn__k { margin: 0 0 var(--space-2) !important; font: 400 12px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase; color: var(--color-text-secondary) !important; }
@media (min-width: 1024px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-section .ms-learn { width: var(--ms-wide, 100%%); margin-inline: calc((100%% - var(--ms-wide, 100%%)) / 2); grid-template-columns: minmax(0, 1fr) minmax(0, 1.7fr); gap: var(--space-12); align-items: start; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__q { position: sticky; top: 120px; }
}
/* the outcome in big numbers (Bradley) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body #reflection .pm-stats { border: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body #reflection .pm-stats__value { font: 400 clamp(48px, 5vw, 72px)/1 "Source Serif 4", Georgia, serif !important; letter-spacing: -.02em !important; }
/* captions: the figure number in tracked caps, then the line, on one baseline */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-frame > .pm-frame__caption { display: flex !important; align-items: baseline; gap: 14px; font: 400 13px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-frame > .pm-frame__caption > .pm-frame__index { flex: none; color: var(--color-text-secondary) !important; }
/* the nav: the section list (Andrea), no heading; fixed in the left margin from 1280px; fades out after the story */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-toc .pm-toc__heading { display: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body > .cs-toc { transition: opacity .25s ease; }
html.cs-toc-off body .cs-view > .cs-body > .cs-toc { opacity: 0; pointer-events: none; }
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body > .cs-toc { position: fixed !important; left: 32px !important; top: 112px !important; width: 168px !important; margin: 0 !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-toc .pm-toc__item { white-space: nowrap !important; }
}
@media (prefers-reduced-motion: reduce) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body > .cs-toc { transition: none; } }
/* ---- Bradley Ziffer's page, from 1280px (2026-12-14, Serena: "make it look a bit more like Bradley's"). One wide page
   (--pw, up to 1248px) with no side nav: the hero plate across it; the serif title and description with the project details in a
   column on the right; then every section as two columns: its label pinned on the left (sticky, as an outlined pill) and the
   content in a right column (--rc); the design decisions, the lesson and the hero span the whole width. Below 1280px the reading
   column above stays. ---- */
@media (min-width: 1280px) {
  :root { --pw: min(1248px, 100vw - 96px); --rc: calc(var(--pw) * .6); --lc: calc(var(--pw) - var(--rc) - 48px); --ms-wide: var(--pw); }
  html:root:not(#lb-x) { --cs-m: var(--pw); --cs-t: var(--rc); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body > .cs-toc { display: none !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view > .cs-body { grid-template-columns: minmax(0, 1fr) var(--pw) minmax(0, 1fr) !important; }
  /* header: title and description left, project details right */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap { display: grid !important; grid-template-columns: minmax(0, 1fr) calc(var(--pw) - 300px) 300px minmax(0, 1fr); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > * { grid-column: 1 / -1; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-hero-well { grid-column: 2 / 4; width: auto !important; margin: var(--space-4) 0 0 !important; border-radius: 20px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head { grid-column: 2; grid-row: 2; width: auto !important; max-width: none !important; margin-inline: 0 !important; justify-self: stretch; padding: var(--space-10) var(--space-12) 0 0 !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts { grid-column: 3; grid-row: 2; width: auto !important; margin: 0 !important; padding: var(--space-10) 0 0 !important; border: 0 !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-title { font-size: 36px !important; line-height: 1.15 !important; max-width: 30ch !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-dek { max-width: 52ch; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts .cs-facts__list { grid-template-columns: minmax(0, 1fr) !important; gap: var(--space-5) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dt { font: 400 19px/1.3 "Source Serif 4", Georgia, serif !important; color: var(--color-text-primary) !important; margin-bottom: 4px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dd { color: var(--color-text-secondary) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-views { grid-row: 3; }
  /* sections: label pinned left, content right */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > :is(.cs-section, .cs-glance) { display: grid !important; grid-template-columns: var(--lc) var(--rc); column-gap: 48px; row-gap: 0; align-items: start; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > :is(.cs-section, .cs-glance) > * { grid-column: 2; max-width: none !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-eyebrow, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-glance > .cs-glance__h { grid-column: 1; grid-row: 1 / span 60; align-self: start; position: sticky; top: 96px;
    justify-self: start; margin: 0 !important; padding: 0 !important; border: 0; border-radius: 0;
    font: 400 24px/1.2 "Source Serif 4", Georgia, serif !important; letter-spacing: -.01em !important; text-transform: none !important; max-width: 14ch; color: var(--color-text-primary) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-eyebrow::before { display: none !important; }
  /* sections with full-width rows keep the label at their top only, so the rows never pass under it and stay in order */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section:has(> :is(.ms-feats, .ms-learn, .om-asks)) > .cs-eyebrow { grid-row: 1 / span 2; position: static; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .lb-plate { border-radius: 20px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-h2 { font-size: 30px !important; line-height: 1.25 !important; }
  /* figures stay inside the right column */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-main > .cs-section > .pm-frame, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .lb-plate { margin-left: 0 !important; margin-right: 0 !important; width: auto !important; }
  /* full-width rows: the design decisions and the lesson */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > :is(.ms-feats, .ms-learn, .om-asks) { grid-column: 1 / -1; width: auto !important; margin-inline: 0 !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .ms-feats { margin-block: var(--space-12) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat { grid-template-columns: minmax(0, 2fr) minmax(0, 1fr) !important; gap: var(--space-12) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat:nth-child(even) { grid-template-columns: minmax(0, 1fr) minmax(0, 2fr) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__media { border-radius: 20px !important; padding: 48px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__h { font-size: 30px !important; line-height: 1.2 !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-feat__txt p { font-size: 16px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .ms-learn { grid-template-columns: var(--lc) var(--rc) !important; column-gap: 48px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__q { justify-self: start; padding: 10px 18px; border: 1px solid var(--color-border-default); border-radius: 999px; font-size: 19px !important; color: var(--color-text-primary) !important; top: 96px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__h { font-size: 30px !important; }
}
/* ---- Mensio fixes (2026-12-14, Serena) ----
   Type: Source Serif 4 for headings only, Instrument Sans for everything else (the shared Up next block used Instrument Serif,
   a third face; the Role / Timeline labels and the Impact numbers were serif). */
html:not(#lb-x):not(#lb-y):not(#lb-z) body :is(.cs-end__k, .cs-next__title, .cs-next__stat b, .cs-contents b) { font-family: "Source Serif 4", Georgia, serif !important; font-weight: 400 !important; letter-spacing: -.015em !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dt { font: 400 13px/1.4 "Instrument Sans", sans-serif !important; color: var(--color-text-tertiary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dd { font: 400 15px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body #reflection .pm-stats__value { font: 500 clamp(40px, 4vw, 56px)/1 "Instrument Sans", sans-serif !important; letter-spacing: -.02em !important; }
/* stats: number on top, label under it, every card top-aligned (the stat items are a reversed column, so flex-end is the top) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .pm-stats__item { justify-content: flex-end !important; }
/* a white canvas in light mode: no paper tint or grain; soft neutral cards */
html[data-theme="light"]:not(#lb-x):not(#lb-y):not(#lb-z) body { background: #fff !important; }
html[data-theme="light"]:not(#lb-x) { --color-bg-canvas: #fff; --ms-card: #F5F5F4; }
@media (prefers-color-scheme: light) {
  html:not([data-theme="dark"]):not(#lb-x):not(#lb-y):not(#lb-z) body { background: #fff !important; }
  html:not([data-theme="dark"]):not(#lb-x) { --color-bg-canvas: #fff; --ms-card: #F5F5F4; }
}
/* ---- Section headings take the labels' place, from 1280px (Serena, 2026-12-14: Bradley has no section labels, it reads less
   cookie-cutter). The caps label is hidden (the nav keeps the section names); the h2 sits pinned in the left column; sub-headings stay right. ---- */
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-eyebrow { display: none !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-h2 { grid-column: 1; grid-row: 1 / span 60; align-self: start; position: sticky; top: 96px; margin: 0 !important;
    font: 400 28px/1.25 "Source Serif 4", Georgia, serif !important; letter-spacing: -.015em !important; text-wrap: balance; max-width: 15em !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-glance > .cs-glance__h { font-size: 28px !important; line-height: 1.25 !important; letter-spacing: -.015em !important; max-width: none; }
  /* sections with full-width rows: heading at their top only, so the rows never pass under it */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section:has(> :is(.ms-feats, .ms-learn, .om-asks)) > .cs-h2 { grid-row: 1; position: static; margin-bottom: var(--space-8) !important; }
  /* the first item on the right starts level with the heading */
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-h2 + * { margin-top: 0 !important; }
}
/* ---- Mensio pass 3 (Serena, 2026-12-14) ---- */
/* header: serif labels over sans values; description one step up the scale (body-lg) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dt { font: 400 16px/1.35 "Source Serif 4", Georgia, serif !important; color: var(--color-text-secondary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-head .cs-dek { font-size: var(--type-body-lg) !important; line-height: 1.6 !important; }
/* one hairline opens each section; nothing else gains a line */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > :is(.cs-section, .cs-glance) + :is(.cs-section, .cs-glance) { border-top: 1px solid var(--color-border-subtle) !important; padding-top: var(--space-16) !important; margin-top: var(--space-16) !important; }
/* room between text and the figures that follow or precede it */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > :is(.cs-prose, p, .cs-h3, .cs-sub) + :is(figure, .pm-frame, .cs-pair, .lb-plate, .ms-at, .ms-exs, .pm-stats, .ms-qi) { margin-top: var(--space-10) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > :is(figure, .pm-frame, .cs-pair, .lb-plate, .ms-at, .pm-stats, .ms-qi) + * { margin-top: var(--space-12) !important; }
/* one stat style everywhere: plain, number over label, no cards or rules */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats { display: grid !important; grid-template-columns: minmax(0, 1fr) !important; gap: var(--space-6) !important; border: 0 !important; padding: 0 !important; background: none !important; box-shadow: none !important; }
@media (min-width: 560px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats__item { display: flex !important; flex-direction: column-reverse !important; justify-content: flex-end !important; gap: var(--space-2) !important; height: auto !important; min-height: 0 !important;
  padding: 0 !important; border: 0 !important; border-radius: 0 !important; background: none !important; box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats__item::before, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats__item::after, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats::before { display: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats__value, html:not(#lb-x):not(#lb-y):not(#lb-z) body #reflection .pm-stats__value { margin: 0 !important; font: 500 36px/1.1 "Instrument Sans", sans-serif !important; letter-spacing: -.02em !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats__label { margin: 0 !important; font: 400 14px/1.45 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; text-wrap: pretty; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-proj { display: block; margin-top: var(--space-4) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-proj + * { margin-top: var(--space-12) !important; }
/* the Design goal (and Insight) callout: full width, left-aligned soft card */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi { max-width: none !important; width: auto !important; margin-inline: 0 !important; padding: var(--space-8) !important; text-align: left !important; justify-items: start !important;
  background: var(--ms-card) !important; border: 0 !important; border-radius: 12px !important; box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi::before { display: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi__k { margin: 0 0 var(--space-3) !important; text-align: left !important; font: 500 12px/1.3 "Instrument Sans", sans-serif !important; letter-spacing: .08em !important; text-transform: uppercase; color: var(--color-text-tertiary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi .ms-qi__t { margin: 0 !important; text-align: left !important; max-width: 30ch; font: 400 24px/1.3 "Source Serif 4", Georgia, serif !important; letter-spacing: -.01em !important; color: var(--color-text-primary) !important; }
/* the reflection: no pill (not in the system); one serif line on the left, sans headings on the right */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__q { padding: 0 !important; border: 0 !important; border-radius: 0 !important; font: 400 28px/1.25 "Source Serif 4", Georgia, serif !important; letter-spacing: -.015em !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-learn__h { font: 500 20px/1.35 "Instrument Sans", sans-serif !important; letter-spacing: -.01em !important; }
/* Navigating the mess: a bento, one long cell over two equal ones */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb { display: grid; gap: var(--space-6); grid-template-columns: minmax(0, 1fr); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__c { margin: 0; display: grid; gap: var(--space-6); align-content: start; padding: var(--space-6); border-radius: 16px; background: var(--ms-card); }
@media (min-width: 768px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__c--long { grid-column: 1 / -1; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); align-items: center; gap: var(--space-10); }
}
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__media { display: grid; gap: var(--space-3); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__txt { display: grid; gap: var(--space-2); align-content: start; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__txt .pm-frame__index { font: 500 12px/1.3 "Instrument Sans", sans-serif; letter-spacing: .08em; text-transform: uppercase; color: var(--color-text-tertiary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__h { margin: 0; font: 500 20px/1.3 "Instrument Sans", sans-serif; letter-spacing: -.01em; color: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .ms-exb__txt p { margin: 0; font-size: 15px; line-height: 1.55; color: var(--color-text-secondary); text-wrap: pretty; }
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .cs-prose + .ms-exs { margin-top: var(--space-12) !important; }
}
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi { grid-template-columns: minmax(0, 1fr) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi > * { grid-column: 1 !important; justify-self: start !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > .cs-section > .pm-stats + .cs-proj { margin-top: var(--space-4) !important; }
/* ---- Mensio type ladder (Serena, 2026-12-14). Serif for three steps only; sans for the rest.
   Display 36 serif · H2 28 serif · Statement 24 serif (one key line per section) · Stat 32 sans 500 · H3 20 sans 500 ·
   H4 16 sans 500 · Body 16 · Small 14 (cards, stat labels, captions) · Meta 13 · Caps 12 ---- */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats .pm-stats__value, html:not(#lb-x):not(#lb-y):not(#lb-z) body #reflection .pm-stats .pm-stats__value { font: 500 32px/1.1 "Instrument Sans", sans-serif !important; letter-spacing: -.02em !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-h3, .cs-sub .cs-h3, .ms-feat__h, .ms-exb__h, .ms-learn__h), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat .ms-feat__h, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .cs-quote blockquote p, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-quote blockquote p {
  font: 500 20px/1.35 "Instrument Sans", sans-serif !important; letter-spacing: -.01em !important; color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.ms-fm__t, .pr-note-card__btn, .pm-panel__title), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-glance dt { font: 500 16px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.ms-exb__txt p, .ms-feat__txt p), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-facts dd { font: 400 16px/1.55 "Instrument Sans", sans-serif !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.pm-stats__label, .pm-card__summary, .pm-frame__caption, .cs-ba__side p), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-glance dd { font-size: 14px !important; line-height: 1.5 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.pm-frame__index, .ms-exb__txt .pm-frame__index, .ms-qi__k) { font: 500 12px/1.3 "Instrument Sans", sans-serif !important; letter-spacing: .08em !important; text-transform: uppercase !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-proj { font-size: 13px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-panel .pm-panel__title, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats .pm-stats__label { font-size: 16px !important; font-weight: 500 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .pm-stats .pm-stats__label { font-size: 14px !important; font-weight: 400 !important; }
/* Insight + Design goal (Serena, 2026-12-14): the heading sits 8px over its text; the goal drops the grey box for the
   system's key-statement rule (one 2px ink rule on the left), its line on one row where it fits */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section > .cs-h3 { margin-bottom: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section > .cs-h3 + * { margin-top: var(--space-2) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section > .cs-h3 + :is(.cs-prose, p) { line-height: 1.6 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .ms-qi { padding: var(--space-1) 0 var(--space-1) var(--space-6) !important; background: none !important; border-radius: 0 !important;
  border-left: 2px solid var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .ms-qi .ms-qi__k { margin-bottom: var(--space-2) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .ms-qi .ms-qi__t { max-width: none !important; text-wrap: balance; }
/* ---- Mensio containers (Serena, 2026-12-14): one family. Plates (anything holding a visual: figures, the bento, solution
   screens, the hero and colour plates) = 16px radius; cards (text: At a glance points, What we assumed / found, the four
   findings) = 12px; both on the soft grey (--ms-card), never an outline or shadow. Key statements use the rule, not a box. ---- */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap > .cs-hero-well, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.lb-plate, .ms-feat__media, .ms-exb__c), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-main .pm-frame { border-radius: 16px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-glance__rows > div, .cs-glance dl > div, .pm-panel:not(.ms-qi)) { border-radius: 12px !important; border: 0 !important; box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-fm__col { padding: var(--space-5) !important; border: 0 !important; border-radius: 12px !important; background: var(--ms-card) !important; box-shadow: none !important; }
/* Caps labels, the landing's (Serena, 2026-12-14): Instrument Sans 12px 400, .16em tracking, uppercase, secondary grey.
   Kicker, FIG. numbers, sub-section labels (Impact on analysts…), callout labels and the board's key. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap .lb-caps, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-sub__k, .pm-frame__index, .ms-qi__k, .ms-fm__key, .ms-exb__txt .pm-frame__index), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-qi .ms-qi__k {
  font: 400 12px/1.3 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase !important; color: var(--color-text-secondary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-wrap .cs-next .cs-next__eyebrow.lb-caps { color: #fff !important; }  /* on the project colour: white like its title, in both themes (Serena, 2026-12-23) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-sub__k { display: block; margin-bottom: var(--space-2) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.pm-frame__caption, .ms-exb__txt, figcaption) .pm-frame__index { color: var(--color-text-secondary) !important; letter-spacing: .16em !important; font-weight: 400 !important; }
/* Rhythm, from 1280px (Serena, 2026-12-14): every other section opens out to one full-width figure, so the page alternates
   wide / column / column / wide: Overview's before/after, the old builder's annotated screens (the request timeline scales up too far wide); then the bento, solution rows
   and reflection. Those sections keep their heading at the top (static), so the wide figure never passes under it. */
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main > :is(#overview) > .cs-h2 { grid-row: 1; position: static; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main:has(.ms-feats) > :is(#overview) > .pm-frame { grid-column: 1 / -1 !important; margin-top: var(--space-12) !important; margin-bottom: var(--space-4) !important; }
}
/* Serena, 2026-12-14: the old builder reads left to right like Step by step (screens toggle and notes on the left, the screen
   on the right); the Guided Setup screen sits centred on its blue plate; Step by step (Fig. 09) spans the page. From 1280px. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .lb-plate .lb-plate__shot { display: block; margin-inline: auto !important; }
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-main:has(.ms-feats) > #solution > :is(.pm-frame, .cs-sub:has(+ .pm-frame)) { grid-column: 1 / -1 !important; }
}
/* old builder notes share the full width, so one note never wraps into a narrow third (Serena, 2026-12-14) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body #oldbuilder .ms-ann__cards { grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body #oldbuilder .ms-ann__cards .pm-card__summary { max-width: 52ch; }
/* the four finding cards: two rows each (title, figure), not four; the empty rows made them twice as tall (Serena, 2026-12-14) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-fm__cols { row-gap: var(--space-5) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-fm__cols > .ms-fm__col { grid-row: span 2 !important; row-gap: var(--space-4) !important; }
/* old builder notes: selectable (Serena, 2026-12-14). The selected note is in ink with a filled number, the others muted;
   its area stays lit with a coral outline (annotation coral marks up screenshots), and hovering another note previews it */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready .ms-spot { box-shadow: 0 0 0 2px var(--color-annotation), 0 0 0 200vmax rgba(24, 28, 38, .30); cursor: pointer; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready:not(:has(.ms-spot:is(.is-hover, :focus-visible, .is-flash))) .ms-spot:first-of-type { opacity: 0; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready:not(:has(.ms-spot:is(.is-hover, :focus-visible, .is-flash))) .ms-spot.is-sel { opacity: 1; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready .pr-note-card { cursor: pointer; transition: opacity .2s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready:has(.ms-spot) .pr-note-card:not(.is-sel):not(.is-hover):not(:focus-within) { opacity: .5; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready:has(.ms-spot) .pr-note-card.is-sel .pr-mk--key { background: var(--color-text-primary) !important; color: var(--color-bg-canvas) !important; border-color: var(--color-text-primary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready .pr-note-card .pr-note-card__btn { cursor: pointer; }
@media (prefers-reduced-motion: reduce) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-ann.is-sel-ready .pr-note-card { transition: none; } }
/* asset plates: a faint glow of the hero's blue at the top that fades into the canvas at the bottom, so the plate
   dissolves into the page (Serena, 2026-12-14: more depth, a quiet nod to the hero). Text cards stay soft grey. */
:root { --ms-plate: radial-gradient(130%% 90%% at 18%% 0%%, rgba(54, 147, 249, .11), rgba(54, 147, 249, 0) 62%%), linear-gradient(180deg, #F3F6FB 0%%, #F7F8FA 55%%, rgba(255, 255, 255, 0) 100%%); }
html[data-theme="dark"] { --ms-plate: radial-gradient(130%% 90%% at 18%% 0%%, rgba(54, 147, 249, .16), rgba(54, 147, 249, 0) 62%%), linear-gradient(180deg, var(--color-bg-surface) 0%%, rgba(0, 0, 0, 0) 100%%); }
@media (prefers-color-scheme: dark) { html:not([data-theme]) { --ms-plate: radial-gradient(130%% 90%% at 18%% 0%%, rgba(54, 147, 249, .16), rgba(54, 147, 249, 0) 62%%), linear-gradient(180deg, var(--color-bg-surface) 0%%, rgba(0, 0, 0, 0) 100%%); } }
/* Asset plates (Serena, 2026-12-14): a hero-blue gradient and a warm stone stock were tried and dropped (not editorial;
   the stone read yellow on white). Screens sit on a flat cool mist, the two wide figures too (ink plates for them were tried
   and dropped, Serena 2026-12-14: too bold, and they re-themed the product UI dark). Screens are crisp prints: a hairline, no soft shadow. */
:root { --ms-stock: #F2F4F7; --ms-ink: #15171C; }
html[data-theme="light"]:not(#lb-x), html:not([data-theme]):not(#lb-x) { --ms-card: #F2F4F7; }  /* text cards match the plates (cool, not warm) */
@media (prefers-color-scheme: dark) { html:not([data-theme]):not(#lb-x) { --ms-card: var(--color-bg-surface); } }
html[data-theme="dark"] { --ms-stock: var(--color-bg-surface); --ms-ink: #0B0C0F; }
@media (prefers-color-scheme: dark) { html:not([data-theme]) { --ms-stock: var(--color-bg-surface); --ms-ink: #0B0C0F; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.ms-feat__media, .ms-exb__c), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-section .pm-frame:has(> .pm-frame__stage :is(img, video)) { background: var(--ms-stock) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat__media img { box-shadow: 0 0 0 1px rgba(16, 24, 40, .08) !important; }
/* motion + reading progress (Serena, 2026-12-14). One easing for the page. */
html.ms-rv .rv { opacity: 0; transform: translateY(14px); transition: opacity .6s cubic-bezier(.2, .7, .2, 1), transform .7s cubic-bezier(.2, .7, .2, 1); }
html.ms-rv .rv:is(.pm-frame, .ms-feat, .ms-exb__c, .lb-plate) { transform: translateY(14px) scale(.985); transform-origin: 50%% 0; }
html.ms-rv .rv.is-in { opacity: 1; transform: none; }
.ms-prog { position: absolute; left: 0; right: 0; bottom: -1px; height: 2px; opacity: 0; transition: opacity .3s ease; pointer-events: none; }
.ms-prog.is-on { opacity: 1; }
.ms-prog i { display: block; height: 100%%; background: #206CFD; transform-origin: 0 50%%; transform: scaleX(0); }
.ms-now { position: absolute; left: 0; right: 0; top: calc(100%% + 1px); padding: 10px max(16px, env(safe-area-inset-left)); background: var(--color-bg-canvas);
  box-shadow: 0 1px 0 var(--color-border-subtle); font: 400 12px/16px "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase;
  color: var(--color-text-secondary); opacity: 0; transform: translateY(-4px); transition: opacity .3s ease, transform .3s ease; pointer-events: none; }
.ms-now.is-on { opacity: 1; transform: none; }
@media (min-width: 1024px) { .ms-now { display: none; } }
@media (min-width: 768px) { .ms-now { padding-inline: 40px; } }
@media (prefers-reduced-motion: reduce) { .ms-prog, .ms-now { transition: none; } }
/* spec callouts on the solution crops (Serena, 2026-12-14, after byclaireli.com): a coral dot on the UI, a hairline leader
   running right through empty space, and the decision named in a margin column beside the crop, like a designer's redline
   (round 2 below: ink, not coral). From 1280px; below, the notes become a list under the crop. They draw in once. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec { position: relative; width: 100%%; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__img { position: relative; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__img > img { display: block; width: 100%%; height: auto; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__tags { position: absolute; inset: 0; pointer-events: none; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__t { position: absolute; height: 0; right: -28px; border-top: 1px solid var(--color-annotation); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__dot { position: absolute; left: -4px; top: -4.5px; width: 8px; height: 8px; border-radius: 50%%; background: var(--color-annotation); box-shadow: 0 0 0 3px rgba(255, 255, 255, .95); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__lab { position: absolute; left: calc(100%% + 8px); top: 0; translate: 0 -50%%; width: 132px; font: 500 12px/1.35 "Instrument Sans", sans-serif; color: var(--color-annotation); text-wrap: balance; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__list { list-style: none; margin: var(--space-4) 0 0; padding: 0; display: grid; gap: var(--space-2); width: 100%%; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__list li { position: relative; padding-left: 18px; font: 400 14px/1.45 "Instrument Sans", sans-serif; color: var(--color-text-secondary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__list li::before { content: ""; position: absolute; left: 0; top: .5em; width: 8px; height: 8px; border-radius: 50%%; background: var(--color-annotation); }
@media (max-width: 1279px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__tags { display: none; } }
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec { padding-right: 168px; box-sizing: border-box; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat__media:has(.ms-spec) { padding-right: 24px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__list { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; margin: 0; }
}
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat__media:has(.ms-spec) { display: block; }
html.ms-spec-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec:not(.is-shown) .ms-spec__t { opacity: 0; }
html.ms-spec-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec.is-shown .ms-spec__t { animation: ms-spec-line .5s cubic-bezier(.4, 0, .2, 1) both; animation-delay: calc(var(--i) * .3s + .15s); }
html.ms-spec-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec.is-shown .ms-spec__lab { animation: ms-spec-lab .4s ease both; animation-delay: calc(var(--i) * .3s + .5s); }
@keyframes ms-spec-line { from { clip-path: inset(-12px 100%% -12px -12px); } to { clip-path: inset(-12px -200px -12px -12px); } }
@keyframes ms-spec-lab { from { opacity: 0; } to { opacity: 1; } }
/* spec callouts, round 2 (Serena, 2026-12-14): ink, not coral (the case study is moving away from orange); notes are filled
   ink tags with white 14px text (inverse in dark mode); the dot and leader are ink too. The crops run larger: from 1280px the
   solution rows give the media 2.4 parts to the text's 1, and the plate's padding is trimmed. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__t { border-top-color: var(--color-text-primary) !important; right: -14px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__dot { background: var(--color-text-primary) !important; box-shadow: 0 0 0 3px var(--ms-stock) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__lab { left: 100%% !important; width: max-content !important; max-width: 172px; padding: 0 0 0 8px; background: none;
  color: var(--color-text-primary) !important; font: 500 16px/1.35 "Instrument Sans", sans-serif !important; text-wrap: balance; box-sizing: border-box; }
/* round 3 (Serena, 2026-12-15): plain ink text on the plate, no filled tag; on the solution crops, pointing at a label, its line or
   its dot fades the other one (the screen never dims) */
/* the screens are white in both themes, so the dot and the line over them stay ink; only the last 14px, on the plate, follow the theme */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__dot { background: #101828 !important; box-shadow: 0 0 0 3px #F2F4F7 !important; }
@media (min-width: 1280px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__t { border-image: linear-gradient(to left, var(--color-text-primary) 14px, #101828 14px) 1; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view [data-spec] .ms-spec__dot { box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view [data-spec] .ms-spec__t { pointer-events: auto; transition: opacity .2s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view [data-spec] .ms-spec__t::before { content: ""; position: absolute; inset: -11px 0 -10px -12px; }
@media (hover: hover) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view [data-spec]:has(.ms-spec__t:hover) .ms-spec__t:not(:hover) { opacity: .3; } }
@media (prefers-reduced-motion: reduce) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view [data-spec] .ms-spec__t { transition: none; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec__list li::before { background: var(--color-text-primary) !important; }
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-spec { padding-right: 180px !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat__media:has(.ms-spec) { padding: 32px 12px 32px 32px !important; }
}
@media (min-width: 1280px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat:has(.ms-spec) { grid-template-columns: minmax(0, 2.4fr) minmax(0, 1fr) !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-feat:has(.ms-spec):nth-child(even) { grid-template-columns: minmax(0, 1fr) minmax(0, 2.4fr) !important; }
}
/* the thesis diagram, round 3 (Serena): one family, aligned rows, equal straight connectors, no rules in the panel. Round 2: serif only for the analyst's questions (italic); the request is body sans
   italic in secondary grey; the goal side is the highlight: a Mensio-blue tinted panel holding Guided Setup's steps as rows (sans
   500, ink) with a blue node where each connector lands and a blue caps label. Hairlines are ink at low opacity. No caption: the
   Design goal right above already says it. Draws itself once: request, branches, questions, connectors, then nodes and steps. */
:root { --ms-th-blue: #1A5BD9; --ms-th-tint: rgba(32,108,253,.07); }
html[data-theme="dark"]:not(#lb-x) { --ms-th-blue: #7EA8FF; --ms-th-tint: rgba(32,108,253,.16); }
@media (prefers-color-scheme: dark) { html:not([data-theme]):not(#lb-x) { --ms-th-blue: #7EA8FF; --ms-th-tint: rgba(32,108,253,.16); } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th { margin: var(--space-12) 0 0; color: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__svg { display: block; width: 100%%; height: auto; overflow: visible; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__panel { fill: var(--ms-th-tint); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__k { font: 400 11px "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; fill: var(--color-text-secondary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__k--gs { fill: var(--ms-th-blue); font-weight: 500; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__req { font: italic 400 15px "Instrument Sans", sans-serif; fill: var(--color-text-secondary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__q { font: 400 15px "Instrument Sans", sans-serif; fill: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__s { font: 500 15px "Instrument Sans", sans-serif; fill: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__node { fill: var(--ms-th-blue); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ln { fill: none; stroke: var(--color-border-default); stroke-width: 1; stroke-linecap: round; stroke-linejoin: round; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ln--to { }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__list { display: none; }
@media (max-width: 639px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__svg { display: none; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__list { display: block; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.ms-th__k2) { margin: 0 0 var(--space-2); font: 400 11px/1.4 "Instrument Sans", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__k2--two { display: flex; justify-content: space-between; gap: var(--space-4); margin-top: var(--space-6); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__k2--two span:last-child { color: var(--ms-th-blue); font-weight: 500; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__lreq { margin: 0; font: italic 400 16px/1.5 "Instrument Sans", sans-serif; color: var(--color-text-secondary); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__list ol { list-style: none; margin: 0; padding: 0; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__list li { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-4); padding: var(--space-3) 0; border-top: 1px solid var(--color-border-subtle); }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__lq { font: 400 15px/1.4 "Instrument Sans", sans-serif; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ls { font: 500 14px/1.4 "Instrument Sans", sans-serif; white-space: nowrap; padding: 2px 10px; border-radius: 4px; background: var(--ms-th-tint); }
}
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th:not(.is-drawn) .ms-th__ln { stroke-dasharray: 1; stroke-dashoffset: 1; }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th:not(.is-drawn) :is(.ms-th__q, .ms-th__s, .ms-th__req, .ms-th__node, .ms-th__panel) { opacity: 0; }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-drawn :is(.ms-th__req, .ms-th__panel) { animation: ms-th-fade .8s cubic-bezier(.22, 1, .36, 1) both; }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-drawn .ms-th__ln { stroke-dasharray: 1; animation: ms-th-draw .7s cubic-bezier(.22, 1, .36, 1) both; animation-delay: calc(.3s + var(--i) * .07s); }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-drawn .ms-th__ln--to { animation-duration: .9s; animation-delay: calc(1s + (var(--i) - 7) * .07s); }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-drawn .ms-th__q { animation: ms-th-in .7s cubic-bezier(.22, 1, .36, 1) both; animation-delay: calc(.55s + var(--i) * .07s); }
html.ms-th-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-drawn :is(.ms-th__s, .ms-th__node) { animation: ms-th-in .7s cubic-bezier(.22, 1, .36, 1) both; animation-delay: calc(1.5s + var(--i) * .08s); }
@keyframes ms-th-in { from { opacity: 0; transform: translateX(-6px); } to { opacity: 1; transform: none; } }
@keyframes ms-th-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes ms-th-fade { from { opacity: 0; } to { opacity: 1; } }
/* thesis hover trace (Serena, 2026-12-14; replaces the flow loops): the diagram draws in once and rests; pointing at a
   question or a step draws its path in blue (request -> question, then question -> step), lights the step and dims the rest. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__hit { fill: transparent; pointer-events: all; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ov { fill: none; stroke: var(--ms-th-blue); stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; pointer-events: none; transition: stroke-dashoffset .3s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ov.is-on { stroke-dashoffset: 0; transition: stroke-dashoffset .45s cubic-bezier(.22, 1, .36, 1); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__ov[data-c].is-on { transition-delay: .18s; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th :is(.ms-th__q, .ms-th__s, .ms-th__req) { transition: fill .3s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th__node { transform-box: fill-box; transform-origin: center; transition: transform .35s cubic-bezier(.22, 1, .36, 1); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-trace .ms-th__q:not(.is-on), html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-trace .ms-th__s:not(.is-on) { fill: var(--color-text-tertiary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-trace .ms-th__s.is-on { fill: var(--ms-th-blue); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th.is-trace .ms-th__node.is-on { transform: scale(1.5); transition-delay: .45s; }
@media (prefers-reduced-motion: reduce) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-th :is(.ms-th__ov, .ms-th__node, .ms-th__q, .ms-th__s) { transition: none !important; } }
/* What we assumed / found, stacked (Serena, 2026-12-14: the email was too small to read): each panel takes the full column and
   its evidence well runs 2:1, so the brand partner's email (laid out horizontally, message left, pull right) shows near full
   size and the analyst's session (about 2:1 itself) fills its well. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev { grid-template-columns: minmax(0, 1fr) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev :is(.cs-mailwell, .cs-clip) { aspect-ratio: 2 / 1 !important; height: auto !important; padding-top: 0 !important; }
@media (max-width: 639px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev .cs-mailwell { aspect-ratio: 4 / 5 !important; } }
/* the old builder as a self-playing tour (Serena, 2026-12-14; replaces the scroll-through and its box outlines): marks use the
   solution's spec callouts (ink dot, hairline leader, filled ink tag in the margin from 1280px; dots only below); one problem
   lit at a time; story-style progress bars (one per problem, fill while it plays) + Prev / Pause / Next as secondary buttons. */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__where { display: none !important; margin: 0 0 var(--space-4); font: 500 15px/1.4 "Instrument Sans", sans-serif; color: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__where > span { grid-area: 1 / 1; opacity: 0; transition: opacity .3s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__where > span.is-on { opacity: 1; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__shot:not([hidden]) { animation: ms-os-in .45s ease both; }
@keyframes ms-os-in { from { opacity: 0; } to { opacity: 1; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__img img { display: block; width: 100%%; height: auto; border-radius: 8px; box-shadow: 0 0 0 1px rgba(16,24,40,.08); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__img .cs-expand { top: auto !important; bottom: 10px !important; right: 10px !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; margin: 0; padding: 0; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec__t { opacity: 0; transition: opacity .3s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec__t.is-on { opacity: 1; }
html.ms-spec-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec:not(.is-shown) .ms-spec__t.is-on { opacity: 1; animation: ms-spec-line .5s cubic-bezier(.4, 0, .2, 1) both; }
html.ms-spec-anim html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec .ms-spec__t.is-on .ms-spec__lab { animation: ms-spec-lab .4s ease .35s both; }
@media (max-width: 1279px) {
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec__tags { display: block !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec__t { border-top-color: transparent !important; }
  html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os .ms-spec__lab { display: none !important; }
}
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__now { display: grid; margin-top: var(--space-5); }
@media (min-width: 1280px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__now { display: none; } }  /* the tags name each problem; the text shows only where tags are dots */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__nt { grid-area: 1 / 1; opacity: 0; visibility: hidden; transform: translateY(6px); transition: opacity .35s ease, transform .35s ease, visibility 0s .35s; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__nt.is-on { opacity: 1; visibility: visible; transform: none; transition: opacity .35s ease, transform .35s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__nh { display: flex; align-items: center; gap: 10px; margin: 0; font: 500 18px/1.35 "Instrument Sans", sans-serif; color: var(--color-text-primary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__nh b { flex: none; display: inline-grid; place-items: center; width: 22px; height: 22px; border-radius: 50%%; background: var(--color-bg-inverse);
  color: var(--color-text-inverse); font: 500 12px/1 "Instrument Sans", sans-serif; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__nd { margin: 4px 0 0 32px; font: 400 15px/1.5 "Instrument Sans", sans-serif; color: var(--color-text-secondary); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__ctl { margin-top: var(--space-5); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bars { display: flex; gap: 16px; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bar { flex: 1; min-width: 0; display: grid; gap: 10px; align-content: end; padding: 4px 0; border: 0; background: none; cursor: pointer; border-radius: 4px; text-align: left; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bl { font: 500 11px/1.3 "Instrument Sans", sans-serif; letter-spacing: .1em; text-transform: uppercase; color: var(--color-text-tertiary); transition: color .3s ease; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bar:is(.is-on, :hover) .ms-os__bl { color: var(--color-text-primary); }
@media (max-width: 639px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bl { display: none; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bars { gap: 6px; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bar i { display: block; height: 3px; border-radius: 2px;
  background: linear-gradient(to right, var(--color-text-primary) calc(var(--p, 0) * 100%%), var(--color-border-default) 0); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__bar:focus-visible { outline: 2px solid var(--color-focus-ring, #206CFD); outline-offset: 2px; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__btns { display: flex; gap: var(--space-2); margin-left: auto; flex: none; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-osf > figcaption.ms-os__fc { display: flex !important; align-items: center; gap: 16px; }
@media (max-width: 639px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-osf > figcaption.ms-os__fc { flex-wrap: wrap; } html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__fc > :not(.ms-os__btns):not(.pm-frame__index) { flex: 1 1 60%%; } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os__ipl { display: none; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os.is-paused .ms-os__ip { display: none; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .ms-os.is-paused .ms-os__ipl { display: inline-block; }
/* the TL;DR | Detailed switch is gone on this page (Serena, 2026-12-14): the hidden attribute must win over the tab styles */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-views > [role="tablist"][hidden] { display: none !important; }
/* At a glance: three short rows and the projected numbers at the top of Detailed */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance { margin: 0 0 var(--space-4); padding-bottom: var(--space-12); border-bottom: 1px solid var(--color-border-default); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__h { margin: 0 0 var(--space-6) !important; font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase; color: var(--color-text-secondary) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows { display: grid; gap: var(--space-6); margin: 0; grid-template-columns: minmax(0, 1fr); }
@media (min-width: 640px) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-8); } }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows dt { font: 500 14px/1.4 "Instrument Sans", sans-serif; color: var(--color-text-primary); margin: 0 0 var(--space-2); }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance__rows dd { font: 400 15px/1.55 "Instrument Sans", sans-serif; color: var(--color-text-secondary); margin: 0; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance .cs-glance__stats { margin-top: var(--space-10) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-glance .cs-proj { margin-top: var(--space-3) !important; }
/* What we assumed / What we found: two captioned cards, the evidence on top and its point underneath */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev { gap: var(--space-5) !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev > .pm-panel { display: flex !important; flex-direction: column; background: var(--ms-card) !important; border-radius: 12px !important; padding: var(--space-5) var(--space-5) var(--space-5) !important; border: 0 !important; box-shadow: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev > .pm-panel > .pm-panel__body { display: contents !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev > .pm-panel > .pm-panel__body > :is(.pm-media, .cs-mailwell, .cs-clip) { order: -1; margin: 0 0 var(--space-4) !important; background: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev > .pm-panel > .pm-panel__header { order: 0; margin: 0 !important; padding: 0 !important; border: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev .pm-panel__title { font: 500 15px/1.4 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; text-transform: none !important; color: var(--color-text-primary) !important; margin: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view .cs-pair--ev > .pm-panel > .pm-panel__body > p { order: 1; font: 400 14px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; margin: 2px 0 0 !important; }
/* block tabs: a quiet track with the chosen tab raised in white (figure switches only; the TL;DR | Detailed switch keeps its place) */
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) { display: inline-flex !important; gap: 2px !important; padding: 3px !important; background: rgba(28, 37, 54, .06) !important; border-radius: 8px !important; border: 0 !important; box-shadow: none !important; width: auto !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) > button { font: 500 13px/1.3 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; text-transform: none !important; color: var(--color-text-secondary) !important;
  padding: 6px 12px !important; border-radius: 6px !important; border: 0 !important; background: none !important; box-shadow: none !important; text-decoration: none !important; min-height: 0 !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) > button::before, html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) > button::after { display: none !important; }
html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) > button:is([aria-selected="true"], [aria-pressed="true"], .is-on, .is-active) { background: var(--color-bg-elevated) !important; color: var(--color-text-primary) !important; box-shadow: 0 1px 2px rgba(16, 24, 40, .10), 0 0 0 1px rgba(16, 24, 40, .04) !important; }
@media (hover: hover) { html:not(#lb-x):not(#lb-y):not(#lb-z) body .cs-view :is(.cs-section .pm-tabs__list, .ms-fm__tabs) > button:not([aria-selected="true"], [aria-pressed="true"], .is-on, .is-active):hover { color: var(--color-text-primary) !important; } }
/* Mensio: figure controls are one quiet family. Switches are underlined text, playback and labels are caps text,
   and "View larger" is the picture itself (zoom cursor); its icon only appears on hover or keyboard focus */
%(P)s .ms-bc__chip { background: none !important; box-shadow: none !important; border: 0 !important; padding: 0 !important; min-height: 0; height: auto !important;
  font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important;
  text-decoration: underline; text-decoration-color: transparent; text-underline-offset: 4px; }
@media (hover: hover) { %(P)s .ms-bc__chip:hover { color: var(--color-text-primary) !important; text-decoration-color: currentColor; } }
/* Journey diagram (Fig. 02): numbers in the dots, never checks (they tie to the step card); lane names are caps row headers;
   step labels are small and grey, only the current one in ink; the facts row is quieter, with no dividers */
%(P)s .cs-tl .cs-tl__ck { display: none !important; }
%(P)s .cs-tl .cs-tl__dot.is-done .cs-tl__dn { opacity: 1 !important; }
%(P)s .cs-tl .cs-tl__lane { font: 400 10px "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; fill: var(--color-text-secondary) !important; }
%(P)s .cs-tl .cs-tla__lane { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary) !important; }
%(P)s .cs-tl .cs-tl__lbl { font-family: "Instrument Sans", sans-serif !important; font-size: 11.5px !important; fill: var(--color-text-tertiary) !important; font-weight: 400 !important; }
%(P)s .cs-tl .cs-tl__lbl.is-on { fill: var(--color-text-primary) !important; font-weight: 500 !important; }
%(P)s .cs-tl .cs-tl__loop-t { font-family: "Instrument Sans", sans-serif !important; font-size: 11px !important; fill: var(--color-text-tertiary) !important; }
%(P)s .cs-tl .cs-tl__facts { gap: var(--space-1) var(--space-5) !important; }
%(P)s .cs-tl .cs-tl__facts > div { border-left: 0 !important; padding: 0 !important; }
%(P)s .cs-tl .cs-tl__facts dd { font: 500 15px/1.4 "Instrument Sans", sans-serif !important; }
%(P)s .cs-tl .cs-tl__facts dt { font: 400 13px/1.4 "Instrument Sans", sans-serif !important; color: var(--color-text-tertiary) !important; }
%(P)s .cs-tl .cs-tl__num { background: var(--color-action-primary) !important; color: var(--color-text-on-accent) !important; }
/* Related items as columns under a rule (impact on the business), and "What we built, and why" as a three-stop sequence */
%(P)s .ms-nc, %(P)s .ms-br { list-style: none; margin: var(--space-6) 0 0; padding: 0; }
%(P)s .ms-nc { display: grid; gap: var(--space-6) var(--space-5); grid-template-columns: minmax(0, 1fr); }
@media (min-width: 640px) { %(P)s .ms-nc { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
%(P)s .ms-nc > li { border-top: 1px solid var(--color-border-strong); padding-top: var(--space-3); }
%(P)s .ms-nc .ms-nc__t { font: 500 16px/1.35 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary) !important; margin: 0 0 var(--space-1) !important; }
%(P)s .ms-nc .ms-nc__d { font: 400 14px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; margin: 0 !important; }
%(P)s .ms-br { display: grid; gap: var(--space-8); }
%(P)s .ms-br__row { position: relative; display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-4); padding-left: var(--space-6); }
%(P)s .ms-br__row::before { content: ""; position: absolute; left: 3.5px; top: 8px; bottom: 8px; width: 1px; background: var(--color-border-strong); }
%(P)s .ms-br__s { position: relative; }
%(P)s .ms-br__dot { position: absolute; left: calc(-1 * var(--space-6)); top: 4px; width: 8px; height: 8px; box-sizing: border-box; border-radius: 50%%; border: 1px solid var(--color-text-tertiary); background: var(--color-bg-canvas); }
%(P)s .ms-br__s--built .ms-br__dot { border: 0; background: var(--lb-acc, var(--color-text-primary)); }
%(P)s .ms-br .ms-br__k { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase; color: var(--color-text-tertiary) !important; margin: 0 0 var(--space-1) !important; }
%(P)s .ms-br .ms-br__x { font: 400 14px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; margin: 0 !important; }
%(P)s .ms-br .ms-br__t { font: 500 18px/1.35 "Instrument Sans", sans-serif !important; letter-spacing: 0 !important; color: var(--color-text-primary) !important; margin: 0 !important; }
%(P)s .ms-br .ms-br__d { font: 400 14px/1.5 "Instrument Sans", sans-serif !important; color: var(--color-text-secondary) !important; margin: 2px 0 0 !important; }
@media (min-width: 640px) {
  %(P)s .ms-br { gap: var(--space-6); }
  %(P)s .ms-br__row { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.3fr); gap: var(--space-5); padding-left: 0; }
  %(P)s .ms-br__row::before { display: none; }
  %(P)s .ms-br__s:not(.ms-br__s--built)::after { content: ""; position: absolute; top: 3.5px; left: 12px; right: calc(4px - var(--space-5)); height: 1px; background: var(--color-border-strong); }
  %(P)s .ms-br__dot { left: 0; top: 0; }
  %(P)s .ms-br__s { padding-top: var(--space-4); }
  %(P)s .ms-br__row:not(:first-child) .ms-br__k { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
}
/* The built rows draw in like OmniSynkAI's version timeline, left to right: each stop's dot pops, the thread grows to the
   next stop, the text fades up as the line reaches it, and the built dot pulses on arrival. Each row plays as it scrolls in. */
%(P)s .ms-br { --seg: 480ms; max-width: none !important; }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__dot { transform: scale(0); }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__s:not(.ms-br__s--built)::after { transform: scaleX(0); transform-origin: left; }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__s > :not(.ms-br__dot) { opacity: 0; transform: translateY(var(--space-1)); }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__row.is-in .ms-br__dot { transform: none; transition: transform 200ms ease calc(var(--k) * var(--seg)); }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__row.is-in .ms-br__s:not(.ms-br__s--built)::after { transform: none; transition: transform var(--seg) linear calc(var(--k) * var(--seg) + 120ms); }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__row.is-in .ms-br__s > :not(.ms-br__dot) { opacity: 1; transform: none; transition: opacity 400ms ease calc(var(--k) * var(--seg)), transform 400ms ease calc(var(--k) * var(--seg)); }
html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__row.is-in .ms-br__s--built .ms-br__dot::after { content: ""; position: absolute; inset: -3px; border-radius: 50%%; box-shadow: 0 0 0 2px var(--lb-acc); opacity: 0;
  animation: ms-br-land 800ms ease-out calc(2 * var(--seg) + 120ms) 1; }
@keyframes ms-br-land { 0%% { opacity: .9; transform: scale(1); } 100%% { opacity: 0; transform: scale(2.4); } }
@media (max-width: 639px) { html.ms-br-anim:not(#lb-x) body .cs-view.cs-view .ms-br__s:not(.ms-br__s--built)::after { display: none; } }
/* The customer-email pair sits on the same beige plate as every other figure, instead of floating on the page */
html:not(#lb-x):not(#lb-y) body .cs-view .cs-pair--ev .cs-mailwell { background: var(--lb-plate) !important; }
/* The Fig. 06 flow frame takes the 8px corners of the page's other rounded containers */
html:not(#lb-x):not(#lb-y) body .cs-view .ms-wf { border-radius: 8px !important; }  /* all three wireframes share one radius (Serena, 2026-12-14) */
/* What we found: the analyst's session sits inset on the same grey plate as the email pair beside it */
html:not(#lb-x):not(#lb-y) body .cs-view .cs-pair--ev .cs-clip { background: var(--lb-plate) !important; padding: 24px 16px !important; box-sizing: border-box !important; }
html:not(#lb-x):not(#lb-y) body .cs-view .cs-pair--ev .cs-clip__video { inset: 24px 16px !important; width: calc(100%% - 32px) !important; height: calc(100%% - 48px) !important; object-fit: contain !important; }
/* Cut plan (2026-12-10): the journey's step detail panel goes; the swimlane and its labels carry the story */
html:not(#lb-x):not(#lb-y) body .cs-view .cs-tl:not(.cs-tl--stacked) .cs-tl__detail { display: none !important; }
/* Finding map: its own sizes win over the page's p / button / h4 rules; compact type so four findings sit side by side */
%(P)s .ms-fm :is(.ms-fm__key, .ms-fm__k, .ms-fm__tabs button, .ms-fm__more) { font: 400 11px/1.5 "Instrument Sans", sans-serif !important; letter-spacing: .16em !important; text-transform: uppercase; margin: 0; }
%(P)s .ms-fm .ms-fm__more { margin-top: var(--space-5); }
%(P)s .ms-fm .ms-fm__bar { margin-bottom: var(--space-5); }
%(P)s .ms-fm .ms-fm__t { font: 500 15px/1.35 "Instrument Sans", sans-serif !important; margin: 0 0 var(--space-4) !important; }
%(P)s .ms-fm .ms-fm__stat { margin: 0 0 var(--space-4) !important; }
%(P)s .ms-fm .ms-fm__fig { font-size: 30px !important; line-height: 1 !important; }
%(P)s .ms-fm .ms-fm__lab { font: 400 13px/1.45 "Instrument Sans", sans-serif !important; }
%(P)s .ms-fm .ms-fm__q { font: 400 13px/1.5 "Instrument Sans", sans-serif !important; }
%(P)s .ms-fm .ms-fm__n { padding: var(--space-3) var(--space-6) var(--space-3) var(--space-3) !important; }
%(P)s .ms-fm .ms-fm__who { top: var(--space-3); right: var(--space-3); font-size: 11px !important; line-height: 1.5 !important; }
%(P)s .ms-fm .ms-fm__cols { column-gap: var(--space-5) !important; }
</style>
<script>/* Mensio: the side nav shows from the title on and fades out once the story has ended */
(function () { var root = document.documentElement;
  function set() { var m = document.querySelector("#view-detailed .cs-main"), t = document.querySelector(".cs-title"); if (!m || !t) return;
    root.classList.toggle("cs-toc-off", m.getBoundingClientRect().bottom < innerHeight * .5 || t.getBoundingClientRect().bottom > innerHeight * .9); }
  addEventListener("scroll", set, { passive: true }); addEventListener("resize", set); addEventListener("load", set);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", set); else set();
})();
</script>
<script>/* Mensio: the built rows draw in as each scrolls into view (none with reduced motion or without JS) */
(function () { if (matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
  document.documentElement.classList.add("ms-br-anim");
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) {
    if (e.isIntersecting && e.intersectionRatio >= .6) e.target.classList.add("is-in"); else if (!e.isIntersecting) e.target.classList.remove("is-in"); }); }, { threshold: [0, .6] });
  function go() { document.querySelectorAll(".cs-view .ms-br__row").forEach(function (r) { io.observe(r); }); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
</script>
""" % {'P': _P},
}

SOLO_JS = """<script>
/* a single screen on the paper (and the Mensio finding map) uses the free margin: from 1280px wide it runs past the text column into the right-hand space (up to 200px) */
(function () {
  var SEL = ".cs-view .pm-frame > .pm-frame__stage:is(:has(img), :has(video), :has(.ms-fm)):not(:has(.ms-bento-wrap, .ms-sg))";  /* Procense's grouped screens (.pr-pt) bleed too, so the solution figures share one right edge */
  function fit() {
    var W = document.documentElement.clientWidth;
    document.querySelectorAll(SEL).forEach(function (st) { var f = st.parentElement, par = f.parentElement; f.style.marginRight = "";
      if (W < 1280 || !f.offsetParent) return;
      var col = f.closest(".cs-section") || par; if (f.offsetWidth < col.clientWidth * .95) return;  /* figures in a pair or beside text stay put */
      var r = col.getBoundingClientRect(); f.style.marginRight = -Math.min(200, Math.max(0, W - r.right - 56)) + "px"; });
  }
  var fit0 = fit; fit = function () { fit0();
    var W = document.documentElement.clientWidth;  /* Mensio's built sequence also runs into the margin, so its thread fills the space */
    document.querySelectorAll(".cs-view .ms-br").forEach(function (f) { f.style.marginRight = ""; if (W < 1280 || !f.offsetParent) return;
      var col = f.closest(".cs-section") || f.parentElement, r = col.getBoundingClientRect(); f.style.marginRight = -Math.min(200, Math.max(0, W - r.right - 56)) + "px"; }); };
  fit(); addEventListener("resize", fit); addEventListener("load", fit);
  document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"], [data-at], .pm-tabs__tab').forEach(function (t) { t.addEventListener("click", function () { setTimeout(fit, 30); }); });
})();
</script>
"""
PLATE_JS = """<script>
/* plates bleed: from the text column off the right edge beside the side nav (1024px+), edge to edge below */
(function () {
  var ps = document.querySelectorAll(".lb-plate"); if (!ps.length) return;
  function fit() {
    var W = document.documentElement.clientWidth;
    /* negative margins, never a set width: a wide plate must not widen the column (and every figure in it) */
    ps.forEach(function (el) { if (!el.parentElement.offsetParent) return; el.style.marginLeft = el.style.marginRight = "0px";
      var r = el.parentElement.getBoundingClientRect(), wide = W >= 1024;
      el.style.marginLeft = (wide ? 0 : -r.left) + "px"; el.style.marginRight = -(W - r.right) + "px"; });
  }
  fit(); addEventListener("resize", fit); addEventListener("load", fit);
  document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener("click", function () { setTimeout(fit, 0); }); });
})();
</script>
"""


# the second plate bookends the solution: a different shipped screen on the same colour, just before Impact
PLATE2 = {  # section it comes before, image, width, height, alt, caption, device
    # 'mensio' dropped (Serena, 2026-12-14): one blue plate after the hero is enough
    # 'mensio': ('reflection', '../../mensio/assets/screens/new-chart.webp', 1440, 1024, 'The finished chart in Mensio’s Data Explorer, built with Guided Setup.', 'Final design · The finished chart', 'web'),
    'procense': ('reflection', '../../procense/assets/screens/landscape-sop-step.webp', 1536, 1152, 'A manufacturing step in the Digital Forms application on a tablet, one instruction at a time.', 'Final design · A manufacturing step', 'tablet'),
    'omnisynkai': ('impact', '../../omnisynkai/assets/screens/10-listing-complete.jpg', 2000, 1480, 'A finished listing, published to the chosen platforms.', 'Final design · Listing complete', 'web'),
}

# the unlocked Apple page only (its images are sealed with the page; the public page never gets them)
# The unlocked Apple page's two plates name screens of the confidential final design, so their specs live in the
# git-ignored .private/lookbook-plates.json ({"plate": [image, w, h, alt, caption, kind], "plate2": [section, ...]}).
def _private_plates():
    try:
        with open(os.path.join(ROOT, '.private', 'lookbook-plates.json'), encoding='utf-8') as f:
            d = json.load(f)
        return {'apple': tuple(d['plate'])}, {}  # the second plate repeated a screen the page already shows (2026-12-15)
    except (OSError, ValueError, KeyError):
        return {}, {}
PLATE_FULL, PLATE2_FULL = _private_plates()


def plate(p, spec=None):
    img, w, h, alt, cap, kind = spec or PLATE[p]
    return ('<figure class="lb-plate lb-plate--%s" style="--lb-pbg: %s">'
            '<img class="lb-plate__shot" src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s">'
            '<figcaption>%s</figcaption></figure>\n    ' % (kind, INFO[p][6], img, w, h, alt, cap))

def editorial(p, s, more_from=None):
    lb = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    wm = re.search(r'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="wordmark".*?</symbol></svg>', lb, re.S).group(0)
    name, kinds, year = INFO[p][:3]

    # masthead in place of the "All work" bar; the theme switch moves into it
    a = s.index('<div class="cs-bar">'); bar = _div(s, a)
    theme = re.search(r'<span class="pm-tooltip-anchor">.*?</span>\s*</span>', bar, re.S).group(0)
    s = s[:a] + s[a + len(bar):]
    mast = ('<header class="lb-mast">\n'
            '  <nav aria-label="Main" class="lb-caps"><a href="index.html#%s">Work</a><a href="index.html#about">About</a>'
            '<a href="../../resume/Serena-Daswani-Resume.pdf" target="_blank" rel="noopener">Resume<span class="pm-visually-hidden" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap"> (PDF, opens in a new tab)</span></a></nav>\n'
            '  <a class="lb-mast__mark" href="index.html" aria-label="Serena Daswani, the lookbook"><svg class="lb-wm" aria-hidden="true" focusable="false"><use href="#wordmark" width="100%%" height="100%%"/></svg></a>\n'
            '  <div class="lb-mast__r"><span class="lb-open lb-caps"><span class="lb-dot" aria-hidden="true"></span>Open to roles</span>%s</div>\n'
            '</header>\n' % (BACK_ANCHOR[p], theme))
    assert s.count('<div class="cs" id="top">') == 1
    s = s.replace('<div class="cs" id="top">', wm + '\n' + mast + '<div class="cs" id="top">', 1)

    # eyebrow in place of the badges: kinds · year (· Shipped)
    b = re.search(r'\s*<ul class="cs-badges".*?</ul>', s, re.S)
    shipped = ' · Shipped' if 'pm-badge--success' in b.group(0) else ''
    s = s[:b.start()] + s[b.end():]
    h = s.index('<header class="cs-head">') + len('<header class="cs-head">')
    s = s[:h] + re.sub(r'^\s*<p class="pm-card__eyebrow">.*?</p>', '', s[h:], count=1, flags=re.S)  # Mensio's "2026 · Mensio"
    t = s.index('<h1 class="cs-title"', h)
    if 'class="cs-subtitle"' not in s:  # a page with a one-line subtitle under its title drops the caps kicker (Bradley Ziffer)
        s = s[:t] + '<p class="lb-caps cs-kicker">%s · %s%s</p>\n    ' % (kinds, year, shipped) + s[t:]


    # ending: Next (the next spread), contents, colophon, in place of the next-read cards and the old colophon
    n = NEXT[p]; nn, nk, ny, nd, nst, nsl, nbg = INFO[n]
    m = s.index('<section class="cs-more"'); e = s.index('</section>', m) + len('</section>')
    more = s[m:e]
    if more_from:  # the unlocked Apple page has no device cards: reuse the built public page's Next device
        shot = _div(more_from, more_from.index('<div class="cs-next__slot">'))
    else:
        shot = _div(more, more.index('<div class="lp-shot lp-shot--dev lp-shot--%s"' % SHOT[n]))
    dev = shot[shot.index('>') + 1:-len('</div>')]
    items = []
    for q in BOOK:
        qn, qk, qy = INFO[q][:3]
        if q == p:
            items.append('<span aria-current="page"><b>%s</b><small>You’re reading</small></span>' % qn)
        else:
            items.append('<a href="%s.html"><b>%s</b><small>%s · %s</small></a>' % (q, qn, qk, qy))
    end = ('<section class="cs-end" aria-labelledby="cs-end-h">\n'
           '    <div class="cs-end__head"><h2 class="cs-end__k" id="cs-end-h">Up next</h2><span class="lb-caps cs-end__cue" aria-hidden="true">Turn the page %s</span></div>\n'
           '    <a class="cs-next" href="%s.html">\n'
           '      <span class="cs-next__bg" style="background:%s" aria-hidden="true"></span>\n'
           '      <div class="cs-next__dev" aria-hidden="true"><div class="cs-next__slot">%s</div></div>\n'
           '      <div class="cs-next__txt">\n'
           '        <p class="lb-caps cs-next__eyebrow">%s</p>\n'
           '        <h2 class="cs-next__title">%s</h2>\n'
           '        <p class="cs-next__desc">%s</p>\n'
           '        <div class="cs-next__stat"><b>%s</b><span>%s</span></div>\n'
           '      </div>\n'
           '    </a>\n'
           '    <nav class="cs-contents" aria-label="All case studies">%s</nav>\n'
           '    <footer class="cs-foot"><p class="cs-foot__line">Designed in Figma, prototyped in code with Claude Code.</p><p class="cs-colophon">© 2026</p></footer>\n'
           '  </section>' % (ARROW, n, nbg, dev, nk, nn, nd, nst, nsl, ''.join(items)))
    s = s[:m] + end + s[e:]
    s = re.sub(r'\s*<p class="pm-meta-text cs-colophon">.*?</p>', '', s, count=1)

    # the view tabs become a reading choice: two serif options, each with its reading time (230 words a minute)
    def _mins(a, b):
        i = s.find(a); j = s.find(b, i)
        if i < 0 or j < 0: return 0
        t = re.sub(r'<(script|style|svg)\b.*?</\1>', '', s[i:j], flags=re.S)
        return int(round(len(re.sub(r'<[^>]+>', ' ', t).split()) / 230.0))
    for tid, name, mins in (('tab-tldr', 'TL;DR', _mins('id="view-tldr"', 'id="view-detailed"')),
                            ('tab-detailed', 'Detailed', _mins('id="view-detailed"', 'class="cs-end"'))):
        meta = '<span class="cs-rd__m">%d min read</span>' % mins if mins >= 1 else ''
        s, k = re.subn(r'(id="%s"[^>]*>)[^<]*(</button>)' % tid, r'\1<span class="cs-rd__t">%s</span>%s\2' % (name, meta), s, count=1)
        assert k == 1, (p, tid)
    s = s.replace('aria-label="Case study view"', 'aria-label="How to read this case study"', 1)
    s = s.replace('Back to top: TL;DR and Detailed', 'Back to top: TL;DR and Detailed')

    # styles in the head, the script at the end of the body
    acc = '<style>:root { --lb-acc: %s; }</style>' % ACC[p]
    acc += PAGE_CSS.get(EDITORIAL.get(p, p), '')  # targeted, per-page refinements; Procense and OmniSynkAI take Mensio's editorial layout (Serena, 2026-12-15)
    acc += SHARED_CSS  # the Mensio refinements, on every case study
    acc += TABS_CSS
    s = s.replace('<link rel="canonical"', ED_CSS + acc + '<link rel="canonical"', 1)
    P1, P2 = (PLATE_FULL, PLATE2_FULL) if more_from is not None else (PLATE, PLATE2)  # more_from: the unlocked Apple build
    if p in P1:  # phase 4: the solution opens on a colour plate
        a = '<section class="cs-section" id="solution"'
        assert s.count(a) == 1, (p, 'solution')
        s = s.replace(a, plate(p, P1[p]) + a)
        if p in P2:
            sec = P2[p][0]; a = '<section class="cs-section" id="%s"' % sec
            assert s.count(a) == 1, (p, sec)
            s = s.replace(a, plate(p, P2[p][1:]) + a)
        s = s.replace('</style>', '</style>' + PLATE_CSS, 1)
    for a, b in ONCE:  # phase 3: play once, then rest
        s = s.replace(a, b)
    s = s.replace('</style>', '</style><style>' + TABS_CSS + '</style>', 1)
    s = s.rstrip() + '\n' + ED_JS + ONCE_JS + TABS_JS + (PLATE_JS if p in P1 else '')  # SOLO_JS retired 2026-12-14: the wide layout gives figures their width  # the page ends without </body>
    return s



APPLE_OUT = os.path.join(ROOT, 'apple', 'locked')  # replaces apple_lock.py's copy: same password and salt, so saved unlocks still work


def build_apple_full(public):
    """The unlocked Apple case study (under NDA) in the lookbook's voice, for the owner unlock on apple.html.

    Reads the plain page apple/full.html (git-ignored, local only), applies the same transforms as the other pages,
    then encrypts it with apple_lock's scheme, password and salt into apple-locked/ (page.bin + aNN.bin). The styled
    plain page exists only in memory: it is never written to disk. Without apple/full.html or the password file this
    step is skipped and apple.html keeps unlocking the site's own apple/locked/ page.
    """
    import hashlib, json, mimetypes, shutil, sys
    src = os.path.join(ROOT, 'apple', 'full.html')
    sys.path.insert(0, os.path.join(ROOT, 'design-system', 'tools', 'previews', 'src'))
    import apple_lock as AL
    if not (os.path.exists(src) and os.path.exists(AL.PW) and os.path.exists(AL.PW + '.salt')):
        print('skip: unlocked Apple page (needs apple/full.html and the password files)')
        return False
    s = open(src, encoding='utf-8').read()
    s = s.replace('"../index.html#' + BACK_ID['apple'], '"index.html#' + LOOK_ID['apple'])
    s = s.replace('"../index.html', '"index.html')
    for q in PROJECTS:
        s = s.replace('"../%s/index.html' % q, '"%s.html' % q)
    s = s.replace('"../', '"../../').replace('(../', '(../../')   # assets/ paths stay relative: the unlock swaps them for decrypted blobs
    assert s.count('<link rel="canonical"') == 1
    # the Next device's own styles (the public page has them with its next-read cards; the full page has none)
    import casestudy as CS, procense_hero as PH
    n = NEXT['apple']; k = SHOT[n]
    _, dev_css = CS.more_cards([(k,) + CS.MORE_SHOT[k]])
    head = SERIF + (PH.HEAD if k == 'procense' else '') + '<style>' + dev_css + '</style>\n'
    s = s.replace('<link rel="canonical"', head + '<link rel="canonical"', 1)
    s = editorial('apple', s, more_from=public)
    anchor = '<span class="pm-tooltip-anchor">'
    assert anchor in s
    s = to_site(s.replace(anchor, AL.LOCK_BTN + anchor, 1) + AL.LOCK_JS)
    s = finish('apple', s)
    paths = sorted(set(re.findall(r'(?<![/\w.-])assets/[A-Za-z0-9_./-]+\.(?:jpg|jpeg|png|webp|mp4|svg|gif)', s)))
    s = re.sub(r'(?<![/\w.-])(assets/[A-Za-z0-9_./-]+\.(?:jpg|jpeg|png|webp|mp4|svg|gif))\?v=\d+', r'\1', s)
    datas = [open(os.path.join(ROOT, 'apple', q), 'rb').read() for q in paths]
    pw = open(AL.PW, encoding='utf-8').read().strip()   # never printed
    salt = open(AL.PW + '.salt', 'rb').read()             # the site's salt, so a key saved by a browser opens both
    kb = hashlib.pbkdf2_hmac('sha256', pw.encode('utf-8'), salt, AL.ITERATIONS, 64)
    del pw
    if os.path.isdir(APPLE_OUT):
        shutil.rmtree(APPLE_OUT)
    os.makedirs(APPLE_OUT)
    files = []
    for n, (q, data) in enumerate(zip(paths, datas)):
        name = 'a%02d.bin' % n
        blob = AL.seal(data, kb); AL._unseal_check(blob, kb, data)
        open(os.path.join(APPLE_OUT, name), 'wb').write(blob)
        files.append({'p': q, 'f': name, 't': mimetypes.guess_type(q)[0] or 'application/octet-stream'})
    page = json.dumps({'html': s, 'files': files}, ensure_ascii=False).encode('utf-8')
    blob = AL.seal(page, kb); AL._unseal_check(blob, kb, page)
    open(os.path.join(APPLE_OUT, 'page.bin'), 'wb').write(salt + blob)
    print('ok: apple/locked/ (unlocked Apple page, encrypted; %d assets)' % len(files))
    return True



pages = {}
for p in PROJECTS:
    pages[p] = build(p)
build_apple_full(pages['apple'])   # apple/index.html's owner unlock opens the styled copy in apple/locked/
