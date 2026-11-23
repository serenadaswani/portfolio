"""OmniSynkAI AI autofill case study, on the same structure as the Procense and Mensio pages (casestudy.render).
Story (2026-11-19, Serena): she joined for v4 of the listing flow, working with the lead designer while the listing
page itself was being enhanced in parallel. Her focus: where autofill lives on the page, telling AI from manual content, and
the feedback loop. The page summarizes the team's research and earlier versions, then shows how her work built on them.
Sources: Serena's presentation (OSAI_Case Study Presentation.pdf) and Framer case study; teammates' published case studies
for team context and results, cited as team results by role only, no names or links (Serena, 2026-11-19). Media: stills from the approved prototype video (PM's permission, team credited).
Run: python3 design-system/tools/previews/src/casestudy_omnisynkai.py  ->  omnisynkai/index.html
"""
import re
import casestudy as C
from casestudy import I, S, section, lede, panel, stats
from lib import _l
import casestudy_procense as CP
import omnisynkai_hero as OH
from cs_parts import before_after

FLOW_CSS = CP._between(CP.CSS, '/* Batch workflow (Fig. 1)', '/* Lists without numbers')  # Procense Fig. 1 stepper
FLOW_JS = CP._between(CP.JS, '  // Fig. 1 batch workflow', '  // TL;DR stepper')
MK_CSS = (CP._between(CP.CSS, '/* Annotation badges', '/* Expand control')  # badges + annotation cards, as on Procense's final screens
          + CP._between(CP.CSS, '/* Feature cards: Card --outlined', '/* Thumbnail:')
          + '.pr-sfig + .pr-sfig { margin-top: var(--space-6); }\n.pr-sfig .pm-frame__stage { container: pr-sfig / inline-size; }\n')
TL_JS = r"""
  // Versions timeline, after the landing's Experience timeline: each time it comes into view (it resets once fully off
  // screen) the line grows from v1 down to v4, each row appears as the line reaches it, and v4 lands with a small pulse.
  // A timed animation, not tied to scroll. No animation with reduced motion or without JS.
  (function () {
    var tl = document.querySelector('.om-tl'); if (!tl || reduce || !('IntersectionObserver' in window)) return;
    document.documentElement.classList.add('om-anim');
    new IntersectionObserver(function (es) {
      var e = es[0];
      if (e.isIntersecting && e.intersectionRatio >= .35) tl.classList.add('is-in');
      else if (!e.isIntersecting) tl.classList.remove('is-in');
    }, { threshold: [0, .35] }).observe(tl);
  })();
"""
VIDEO_JS = r"""
  // First-concept prototype: plays (muted, looped) only while in view and not with reduced motion; native controls pause it
  document.querySelectorAll('video[data-autoplay]').forEach(function (v) {
    if (reduce || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (es) { if (es[0].isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }, { threshold: .4 }).observe(v);
  });
"""
ANN_JS = CP._between(CP.JS, '  // Final-screen annotations', '  // Lightbox:').replace(
    'window.TabletScreen.reveal(btns[i]);', "btns[i].scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });")  # no TabletScreen here
BA_CSS, BA_JS = CP.BA_CSS, CP.BA_JS  # before/after slider, as in Procense's Tablet-first section
LB_CSS = CP._between(CP.CSS, '/* Expand control (ImageFrame)', '/* Fig. 3 sketches')  # expand button + shared Lightbox
LB_JS = CP._between(CP.JS, '  // Lightbox:', '  // Solution card animations')

def items(rows, grid=False):
    """Title + description list, no numbering (same as Procense)."""
    return (f'<ul class="cs-points cs-points--plain{" cs-points--grid" if grid else ""}{" om-g3" if grid and len(rows) == 3 else ""}">'
            + ''.join(f'<li><div><h4>{t}</h4><p>{d}</p></div></li>' for t, d in rows) + '</ul>')

# ---------- figures ----------
V = '?v=2'  # bump when screen exports are replaced in place, so browsers fetch the new files
_n = [0]
def _num():
    _n[0] += 1
    return f'{_n[0]:02d}'
def _cap(n, cap):
    return f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n}</span><span>{cap}</span></figcaption>'

# Prototype stills: file in assets/screens/, alt text
SHOTS = {
    'empty': ('01-empty-listing.jpg', 'Create a new listing page before autofill: a bar at the top reads “Save time with Autofill” beside empty Title and Product category fields and the AI autofill icon; Publish listing is disabled.'),
    'filling': ('02-autofill-in-progress.jpg', 'A “Filling out your listing” dialog over the page, with a tip about time saved and a Cancel Autofill button.'),
    'filled': ('03-listing-autofilled.jpg', 'The listing after autofill: a Vitamin C Serum description, nine product photos, and the brand and tags highlighted in purple. The top bar reads “Listing Autofilled, feel free to edit details” with More options and Publish listing.'),
    'tone': ('04-change-tone.jpg', 'A Change Tone dialog with tone options: Formal, Persuasive, Humorous, Playful, Informative, Conversational and Informal, and a Confirm button.'),
    'retoned': ('05-tone-changed-new-tags.jpg', 'The listing after a tone change: the earlier tags are now plain and two new tags, #toning and #brightening, are highlighted in purple.'),
    'clear': ('06-clear-listing-confirmation.jpg', 'A confirmation dialog: “Are you sure you’d like to clear this listing? Clearing this form will remove all autofilled content. You won’t be able to undo this action.” with Cancel and Clear listing.'),
    'menu': ('07-more-options-menu.jpg', 'The More options menu open under the top bar, with Regenerate, Clear fields and Change tone.'),
    'platforms': ('08-select-platforms.jpg', 'A Select Platforms dialog with eBay, Depop, Amazon, TikTok, Mercari and Etsy, a “Why can’t I see all platforms?” hint and a Confirm button.'),
    'confirm': ('09-confirm-and-publish.jpg', 'A Confirm and publish dialog showing the listing will be posted on eBay and Amazon, with Preview listing and “Looks good, post” buttons.'),
    'done': ('10-listing-complete.jpg', 'A Listing Complete dialog: “Nice work, you just listed your first product with OmniSynkAI,” with Dashboard and List Another buttons.'),
}
def shot(key, cap, pins=(), rows=None, size=''):
    """A prototype still in its figure stage with the Procense expand button (opens the shared Lightbox).
    With rows (notes) it is a Procense annotation figure: Card --outlined note cards above the screen, coral badge
    buttons on it; hovering or focusing a badge lifts its card, hovering a card lifts its badge, clicking a card's
    title flashes its badge. pins: [(x%, y%)] in note order. Without rows, pins are plain badges [(number, x%, y%)]."""
    f, alt = SHOTS[key]
    n = _num()
    slug = f'ann-{key}'
    if rows:
        mk = ''.join(f'<button type="button" class="pr-mk pr-mk--btn" data-ann="{i}" style="left:{x}%;top:{y}%" '
                     f'aria-label="Annotation {i + 1}: {rows[i][0]}" aria-describedby="{slug}-{i}">{i + 1}</button>' for i, (x, y) in enumerate(pins))
        cards = ''.join(f'<li class="pm-card pm-card--outlined pr-card pr-note-card" data-ann-card="{i}"><span class="pr-mk pr-mk--key" aria-hidden="true">{i + 1}</span>'
                        f'<div><h4 class="pm-card__title"><button type="button" class="pr-note-card__btn" data-ann-jump="{i}" aria-describedby="{slug}-{i}">{t}</button></h4>'
                        f'<p class="pm-card__summary" id="{slug}-{i}">{d}</p></div></li>' for i, (t, d) in enumerate(rows))
        top = f'<ol class="pr-notes" aria-label="Design details in this screen. Select one to show it on the screen.">{cards}</ol>'
        fig_cls, data = 'pm-frame pr-sfig om-fig', ' data-ann-fig'
    else:
        mk = ''.join(f'<span class="pr-mk om-pin" style="left:{x}%;top:{y}%" aria-hidden="true">{k}</span>' for k, x, y in pins)
        top, fig_cls, data = '', 'pm-frame om-fig', ''
    return (f'<figure class="{fig_cls}{size}"{data}><div class="pm-frame__stage om-stage pr-zoom" data-lb-item data-lb-caption="Fig. {n}. {cap}">{top}'
            f'<div class="om-pinwrap"><img class="om-shot" src="assets/screens/{f}{V}" width="2000" height="1480" loading="lazy" alt="{alt}">{mk}'
            + CP.expand(f'Fig. {n}') + '</div></div>' + _cap(n, cap) + '</figure>')
def notes(rows):
    """Numbered notes that match the badges on the screens (title, one line)."""
    return ('<ol class="om-notes">' + ''.join(f'<li data-n="{i + 1}"><span class="pr-mk" aria-hidden="true">{i + 1}</span><div><h4>{t}</h4><p>{d}</p></div></li>'
            for i, (t, d) in enumerate(rows)) + '</ol>')
def pair(a, b):
    return f'<div class="om-pair">{a}{b}</div>'

def need(cap, what, ratio='16x10'):
    """A slot for a graphic Serena still needs to supply: says what goes there."""
    n = _num()
    return (f'<figure class="pm-frame om-need"><div class="pm-frame__stage"><div class="pm-media pm-media--{ratio}" role="img" aria-label="Graphic to come: {what}">'
            f'<div class="pm-media__fallback">{I["image"]}<span>Graphic needed</span><span>{what}</span></div></div></div>' + _cap(n, cap) + '</figure>')

def framed(art, cap):
    return f'<figure class="pm-frame"><div class="pm-frame__stage om-stage">{art}</div>' + _cap(_num(), cap) + '</figure>'

def team_source():
    return ('<p class="pm-meta-text om-source">Team results for the whole listing flow: listing time and accuracy from testing after the September 2024 soft launch; '
            'autofill satisfaction from pre-launch usability testing.</p>')

# How the listing flow evolved before and while I joined (the lead designer's case study), with what each version taught the team
VERSIONS = [
    ('v1', 'Cross-listing', 'Grouped actions in a bento layout, with a separate price optimizer.', 'Cluttered, and couldn’t scale to data-heavy fields.', False),
    ('v2', 'Autosynk', 'Sellers chose AI or manual listing; AI drafted from a few core details.', 'Sellers wanted more control over what AI wrote.', False),
    ('v3', 'Autofill tiles', 'Autofill buttons, form steppers and feedback on each suggestion.', 'Many sellers didn’t realize autofill existed.', False),
    ('v4', 'Autofill for launch', 'Autofill became a core launch feature, with a clear place on the page, cues for AI content and simple controls.', 'Make it findable, clearly marked and easy to steer.', True),
]
def versions():
    """An open vertical timeline (after the landing's Experience timeline): version and name, the rail, then what it was and its feedback."""
    return ('<ol class="om-tl" aria-label="How the listing flow evolved">' + ''.join(
        f'<li class="om-tl__v{" is-mine" if mine else ""}" style="--i:{k}"><div class="om-tl__k"><p><span class="pm-meta-text">{v}</span><span class="om-tl__n">{name}</span></p>'
        + ('<span class="pm-badge om-tl__me">Where I joined</span>' if mine else '') + '</div>'
        f'<span class="om-tl__dot" aria-hidden="true"></span><div class="om-tl__body">'
        f'<p class="om-tl__d">{d}</p><p class="om-tl__l pm-panel{" pm-panel--accent" if mine else ""}"><span>{"Goal" if mine else "Feedback"}</span>{l}</p></div></li>'
        for k, (v, name, d, l, mine) in enumerate(VERSIONS)) + '</ol>')

# The three gaps, marked on the v3 page: label, question, what went wrong, badge position (% of the image)
FOCUS = [
    ('Placement', 'Where does autofill live?', 'A small Autofill link sat above the title, and many sellers never noticed it.', 59.0, 32.7),
    ('Clarity', 'What did AI write, and what did I?', 'AI text looked like manual text, so sellers couldn’t tell what to check.', 40.0, 76.0),
    ('Control', 'How do sellers steer the result?', 'AI actions were scattered across the page, from the toolbar to the image panel.', 66.5, 81.2),
]
def focus():
    pins = ''.join(f'<span class="pr-mk om-pin" style="left:{x}%;top:{y}%" aria-hidden="true">{i + 1}</span>' for i, (k, q, d, x, y) in enumerate(FOCUS))
    notes = ''.join(f'<li><span class="pr-mk" aria-hidden="true">{i + 1}</span><div><p class="om-gap__k">{k}</p><h4>{q}</h4><p>{d}</p></div></li>' for i, (k, q, d, x, y) in enumerate(FOCUS))
    img = ('<div class="om-gap__img"><img class="om-shot" src="assets/screens/00-v3-listing-page.jpg" width="1600" height="1139" loading="lazy" '
           'alt="The v3 listing page, marked in three places: the small Autofill link above the title, the AI-written description that looks like typed text, and the AI Generator button under the images.">'
           + pins + '</div>')
    return (f'<figure class="pm-frame"><div class="pm-frame__stage om-stage om-gap"><div class="om-gap__grid">{img}<ol class="om-gap__notes">{notes}</ol></div></div>'
            + _cap(_num(), 'The three gaps, marked on the v3 listing page.') + '</figure>')

# My research (slides 6–9) and the design priority each finding set
FINDINGS = [
    ('Ease of use comes first', 'Desk research', 'Sellers expect AI tools to feel intuitive from the first click.',
     'Easy to find', 'Make autofill discoverable and simple to start, for new and returning sellers alike.'),
    ('Sellers need to see what changed', 'Desk research', 'Visual cues help people tell AI content from their own.',
     'Clearly marked', 'Highlight everything AI wrote, so sellers know what to check.'),
    ('Time is of the essence', 'Desk research', 'Sellers list in volume, so every extra step costs them.',
     'Right place, right time', 'Bring AI into the key moments of the listing flow, without adding friction.'),
    ('Feedback makes the model better', 'Competitors', 'Feedback loops improve the AI and keep sellers engaged.',
     'Learns from feedback', 'Let sellers react to what AI writes, and use that to improve it.'),
    ('Sellers still want control', 'Competitors', 'Even with AI, sellers can always list by hand.',
     'Seller in control', 'Every field stays editable, and sellers can regenerate, clear or retone at any time.'),
]
def findings():
    """Finding | arrow | design priority, one row each, divided by hairlines (no boxes)."""
    arrow = f'<span class="om-fp__arrow" aria-hidden="true">{_l("arrow-right")}</span>'
    rows = ''.join(
        f'<li class="om-fp__row"><div class="om-fp__c"><p class="om-fp__k">Finding</p><div class="om-fd__h"><h4>{ft}</h4><span class="pm-badge">{src}</span></div><p>{fd}</p></div>{arrow}'
        f'<div class="om-fp__c om-fp__goal pm-panel"><p class="om-fp__k">Design priority</p><h4>{gt}</h4><p>{gd}</p></div></li>'
        for ft, src, fd, gt, gd in FINDINGS)
    return (f'<div class="om-fp"><div class="om-fp__head" aria-hidden="true"><span>Finding</span><span></span><span>Design priority</span></div>'
            f'<ol class="om-fp__list">{rows}</ol></div>')

# The final autofill flow, as Procense's Fig. 1 stepper: title, who, what happens, the design decision at that step
FLOW = [
    ('Add a title and category', 'Seller', 'Sellers enter the two pieces of information AI needs to draft a listing.', 'Autofill sits in the title bar, right beside these two fields.'),
    ('Autofill', 'Seller and AI', 'A single click on the AI autofill icon drafts the description, media, brand and tags.', 'A short progress dialog shows AI at work, with a way to cancel.'),
    ('Review', 'Seller', 'Sellers check what AI wrote before anything goes live.', 'Purple highlights mark every field AI wrote.'),
    ('Adjust', 'Seller', 'Sellers regenerate the draft, change its tone, or clear it and start over.', 'All three actions live under one More options menu.'),
    ('Choose where to list', 'Seller', 'Sellers pick the marketplaces for this listing.', 'Choosing platforms at publish time leaves room for more marketplaces.'),
    ('Confirm listing details', 'Seller', 'A final review with a preview on each platform, then one click to post.', 'Sellers see exactly what will go live before it does.'),
]
DECISION = 'Design decision'
def flow():
    box = lambda text, attrs='': (f'<div class="pr-flow__risk om-dec pm-panel pm-panel--tonal"{attrs}><span class="pr-flow__rl">{_l("sparkles")}<span data-fn-rl>{DECISION}</span></span>'
                                  f'<span class="pr-flow__rt" data-fn-rt>{text}</span></div>')
    steps = ''.join(
        f'<li class="pr-flow__s"><button type="button" class="pr-flow__b" data-step="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<span class="pr-flow__n" aria-hidden="true"><em>{i + 1}</em><strong>{_l("check")}</strong></span><span class="pr-flow__t">{t}</span></button>'
        f'<div class="pr-flow__d"><p class="pm-meta-text">{who}</p><p>{d}</p>{box(r)}</div></li>'
        for i, (t, who, d, r) in enumerate(FLOW))
    notes = ''.join(f'<template data-step-note="{i}">{t}|{who}|{d}|{r}|{DECISION}</template>' for i, (t, who, d, r) in enumerate(FLOW))
    t0, who0, d0, r0 = FLOW[0]
    return ('<div class="pr-flow" data-flow>'
            f'<ol class="pr-flow__list" aria-label="The autofill flow, step by step"><span class="pr-flow__prog" aria-hidden="true"></span>{steps}</ol>{notes}'
            '<div class="pr-flow__note" aria-live="off" data-fn-live>'
            f'<div class="pr-flow__txt"><p class="pm-meta-text" data-fn-w>Step 1 of {len(FLOW)} · {who0}</p><p class="pr-note__t" data-fn-t>{t0}</p><p class="pr-note__d" data-fn-d>{d0}</p></div>'
            f'{box(r0, " data-fn-r")}</div>'
            f'<div class="pr-flow__bar"><button type="button" class="pm-btn pm-btn--ghost pm-btn--xs" aria-pressed="false" data-flow-toggle>{I["pause"]}<span>Pause</span></button></div>'
            '</div>')


def before_v4():
    """The v3 page against the launch version, in the design-system before/after slider (as in Procense's Tablet-first)."""
    n = _num()
    ba = before_after(f'assets/screens/00-v3-listing-page-match.jpg{V}',
                      'The v3 listing page: a small Autofill link above the title, an AI icon in the description toolbar and an AI Generator button under the images; AI text looks like typed text.',
                      f'assets/screens/{SHOTS["filled"][0]}{V}', SHOTS['filled'][1],
                      'v3: AI in three places, and nothing marks what it wrote.',
                      'Launch: one entry point, marked AI content, one menu to steer it.', w=2000, h=1480)
    return (f'<figure class="pm-frame"><div class="pm-frame__stage om-stage">{ba}</div>'
            + _cap(n, 'The v3 listing page and the launch version. Drag the divider, or use Before and After, to compare.') + '</figure>')

STATS_TEAM = [('60%', 'Less time to create a listing, on average'), ('20%', 'More accurate listings'),
              ('78%', 'Of testers satisfied with autofill')]

def impact_box():
    """Team results in their own container, so they read first."""
    row = stats(STATS_TEAM, " pm-stats--sm cs-stats").replace('class="pm-stats__item"', 'class="pm-stats__item pm-panel pm-panel--accent"')
    return f'<section class="om-impact" aria-label="Results">{row}{team_source()}</section>'

def callout(label, text):
    """A key insight, set large on a surface panel (the opportunity keeps the accent tint)."""
    return f'<div class="om-callout pm-panel pm-panel--callout"><p class="om-callout__k">{label}</p><p class="om-callout__t">{text}</p></div>'

def sub(sid, label, title, line, screens):
    """A solution subsection: label, heading and one line, then the main screen full width with its notes, and any
    supporting screens two across below it. Every screen opens in the Lightbox."""
    return (f'<section class="om-sub" id="{sid}" aria-labelledby="h-{sid}"><p class="cs-eyebrow">{label}</p>'
            f'<h3 class="cs-h3" id="h-{sid}">{title}</h3><p class="om-sub__line">{line}</p>{screens}</section>')

# SWOT of Shopify's and Trustana's AI listing features (one board, both competitors), drawn as a Miro-style board.
# DRAFT (Serena, 2026-11-20: "draft from my research"): written from her deck and findings, not her original Miro notes;
# confirm or replace each note. Quadrant, description, state colour, notes [(tag, text)].
SWOT = [
    ('Strengths', 'What their AI does well', 'success', [
        ('Shopify', 'Feedback loops steer each draft.'),
        ('Shopify', 'AI built into the editor.'),
        ('Trustana', 'Enriches data at scale for search.')]),
    ('Weaknesses', 'Where their AI falls short', 'error', [
        ('Both', 'AI split across separate tools.'),
        ('Both', 'AI content looks like seller input.'),
        ('Shopify', 'Stops at its own store.')]),
    ('Opportunities', 'Openings for OmniSynkAI', 'info', [
        ('Market', 'One flow, from draft to publish.'),
        ('Market', 'Clear cues for AI content.'),
        ('Market', 'Feedback that improves the model.')]),
    ('Threats', 'Risks to plan around', 'warning', [
        ('Market', 'Sellers may distrust AI edits.'),
        ('Market', 'Quality capped by the model.'),
        ('Market', 'Rivals could add multi-platform.')]),
]
def swot():
    """Four quadrants on the page background (no stage), each with sticky notes in its state colour."""
    quads = ''.join(
        f'<section class="om-swot__q om-swot__q--{tone}" aria-labelledby="swot-{name.lower()}"><div class="om-swot__head">'
        f'<h4 id="swot-{name.lower()}"><span class="om-swot__sw" aria-hidden="true"></span>{name}</h4><p>{desc}</p></div>'
        '<ul class="om-swot__notes">' + ''.join(f'<li class="om-swot__note"><div class="om-swot__paper"><span class="om-swot__tag">{tag}</span><span class="om-swot__txt">{t}</span></div></li>' for tag, t in notes) + '</ul></section>'
        for name, desc, tone, notes in SWOT)
    return (f'<figure class="om-swot"><div class="om-swot__grid pm-panel pm-panel--tonal">{quads}</div>'
            + _cap(_num(), 'SWOT of Shopify’s and Trustana’s AI listing features, and what it meant for OmniSynkAI.') + '</figure>')

def first_concept():
    """The unfinalized v4 prototype (from Serena's Framer case study): sidebar autofill card, publishing toggles,
    compare-and-regenerate panel. Plays muted and looped with native controls (pause, WCAG 2.2.2); reduced motion
    leaves it paused on the poster."""
    return ('<figure class="pm-frame"><div class="pm-frame__stage om-stage">'
            '<video class="om-video" src="assets/first-concept-prototype.mp4" poster="assets/first-concept-poster.jpg" width="1080" height="716" '
            'muted loop playsinline controls preload="metadata" data-autoplay '
            'aria-label="Prototype of my first concept: a seller types a title, starts autofill from a sidebar card, compares regenerated versions and toggles publishing platforms."></video>'
            '</div>' + _cap(_num(), 'Prototype of my first concept: autofill in a sidebar card, version compare and per-platform toggles.') + '</figure>')

# ---------- TL;DR view: the story in five quick blocks, as on Procense (text left, visual right; each links to its Detailed section) ----------
def _tl_block(key, label, title, text, visual, href, link, after=''):
    """Procense's TL;DR block; with no link, the 'See…' line is left out."""
    html = CP._tl_block(key, label, title, text, visual, href or '#', link or '-', after=after)
    return html if link else re.sub(r'<a class="pm-link pr-tl__more"[^>]*>.*?</a>', '', html, count=1)

def tldr_story():
    survey = stats([('25%', 'Called cross-platform listing a nightmare'), ('27.9%', 'Hired virtual assistants to keep up'),
                    ('25.2%', 'Outsourced listing to third parties')], ' pm-stats--sm om-tls__stats')
    pins = ''.join(f'<span class="pr-mk om-pin" style="left:{x}%;top:{y}%" aria-hidden="true">{i + 1}</span>' for i, (k, q, d, x, y) in enumerate(FOCUS))
    gaps = ('<div class="om-gap"><div class="om-gap__grid"><div class="om-gap__img">'
            '<img class="om-shot" src="assets/screens/00-v3-listing-page.jpg" width="1600" height="1139" loading="lazy" '
            'alt="The v3 listing page, marked in three places: the small Autofill link, AI text that looks typed, and the AI Generator button.">'
            + pins + '</div><ol class="om-gap__notes">'
            + ''.join(f'<li><span class="pr-mk" aria-hidden="true">{i + 1}</span><div><p class="om-gap__k">{k}</p><h4>{q}</h4></div></li>' for i, (k, q, d, x, y) in enumerate(FOCUS))
            + '</ol></div></div>')
    prio = ('<ol class="om-tlp">' + ''.join(f'<li><h4>{gt}</h4><p>{gd}</p></li>' for ft, src, fd, gt, gd in FINDINGS) + '</ol>')
    # one coral marker per screen, on the part its note describes (positions as in the Detailed view's figures)
    shots = [('empty', 'Placement', 'Autofill sits beside the two fields it needs, and lights up once they’re filled in.', 81.8, 14.6),  # just above the icon (on the bar's edge), not on it
             ('filled', 'Clarity', 'Purple highlights mark everything AI wrote, so sellers know what to check.', 58.6, 94.2),  # beside the highlighted tags
             ('menu', 'Control', 'Regenerate, change tone or clear fields, all from one menu.', 85.6, 25.5)]
    rows = ''.join(
        f'<li><div class="pr-tlsc__img om-pinwrap"><img class="om-shot" src="assets/screens/{SHOTS[k][0]}{V}" width="2000" height="1480" loading="lazy" alt="{SHOTS[k][1]}">'
        f'<button type="button" class="pr-mk pr-mk--btn" data-ann="{i}" style="left:{x}%;top:{y}%" aria-label="Annotation {i + 1}: {t}" aria-describedby="tl-ann-{i}">{i + 1}</button></div>'
        f'<div class="pm-card pm-card--outlined pr-card pr-note-card" data-ann-card="{i}"><span class="pr-mk pr-mk--key" aria-hidden="true">{i + 1}</span>'
        f'<div><h4 class="pm-card__title"><button type="button" class="pr-note-card__btn" data-ann-jump="{i}" aria-describedby="tl-ann-{i}">{t}</button></h4>'
        f'<p class="pm-card__summary" id="tl-ann-{i}">{d}</p></div></div></li>'
        for i, (k, t, d, x, y) in enumerate(shots))
    screens = f'<div class="pr-sfig om-tlsfig" data-ann-fig><ol class="pr-tlsc om-tlsc">{rows}</ol></div>'
    compare = before_after(f'assets/screens/00-v3-listing-page-match.jpg{V}',
                           'The v3 listing page: a small Autofill link, AI tools scattered across the page, and AI text that looks typed.',
                           f'assets/screens/{SHOTS["filled"][0]}{V}', SHOTS['filled'][1],
                           'v3: AI in three places, nothing marked.', 'Launch: one entry point, marked AI content, one menu.', w=2000, h=1480)
    return ('<div class="pr-tls om-tls">'
            + _tl_block('problem', 'The problem', 'Sellers listed every product by hand.',
                        'Selling on more marketplaces means re-listing the same product for each one. In a survey of 456 sellers, many paid for help just to keep up.',
                        survey, None, None)
            + _tl_block('gaps', 'My role', 'Three gaps survived three versions.',
                        'The team had built three versions of the listing flow. Each time, sellers missed autofill, couldn’t tell what it wrote and wanted more say. I took on all three.',
                        gaps, '#role', 'See the earlier versions')
            + _tl_block('research', 'Research', 'Five findings set five priorities.',
                        'Desk research and a SWOT of Shopify’s and Trustana’s AI tools showed what sellers expect from AI.',
                        prio, '#discover', 'See the research')
            + _tl_block('solution', 'The solution', 'Easy to find, clear to read, simple to steer.',
                        'One answer for each gap, built around the title and category, the only two fields AI needs.',
                        screens, '#solution', 'See every screen')
            + _tl_block('impact', 'Impact', 'Listing time fell 60%.',
                        'Autofill shipped in the September 2024 soft launch. 78% of testers were satisfied with it, and listings got 20% more accurate.',
                        compare, '#impact', 'Read the reflection')
            + '<p class="pr-tls__cta"><a class="pm-btn pm-btn--secondary" href="#overview">Read the full case study</a></p>'
            '</div>')

TLS_CSS = """
/* TL;DR story (Procense's blocks, PT_CSS) with OmniSynkAI's visuals */
.om-tls__stats { margin: 0; padding-top: 0; border-top: 0; align-items: start; }
.om-tls__stats .pm-stats__item { justify-content: flex-end; }  /* column-reverse: label under value, both from the top */
.om-tls .om-gap { padding: 0; }
.om-tlp { list-style: none; margin: 0; padding: 0; display: grid; }
.om-tlp li { display: grid; gap: var(--space-1); padding: var(--space-3) 0; border-top: 1px solid var(--color-border-subtle); }
.om-tlp li:first-child { border-top: 0; padding-top: 0; } .om-tlp li:last-child { padding-bottom: 0; }
.om-tlp h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.om-tlp p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.om-tlsfig { margin: 0; }
"""

# ---------- content ----------
SECTIONS = [('overview', 'Overview'), ('problem', 'The problem'), ('role', 'My role'), ('discover', 'Research'), ('concept', 'Concept'),
            ('solution', 'The solution'), ('impact', 'Impact &amp; reflection')]

BODY = ''.join([
    section('overview', 'Overview', 'I designed how AI fits into the moment sellers create a listing.',
        lede('OmniSynkAI helped small and mid-sized sellers list products across marketplaces like Amazon, eBay and Etsy. Its listing page made them fill in every field by hand.',
             'I joined the design team as AI autofill became a launch feature, and focused on three things: where autofill lives on the page, how sellers tell AI content from their own, and how they steer what it writes.')
        + shot('filled', 'The listing after autofill: the title bar, purple highlights for AI content, and More options for steering it.')
        + impact_box()),

    section('problem', 'The problem', 'Sellers were spending their time, or their money, just to list products.',
        lede('Small businesses grow by selling on as many platforms as possible. That means listing the same product again and again to meet each platform’s requirements. Our UX research team’s survey of 456 sellers showed what that costs.')
        + stats([('25%', 'Called syncing listings across platforms a nightmare'), ('27.9%', 'Of multi-platform sellers hired virtual assistants to keep up'),
                 ('25.2%', 'Outsourced listing management to third parties')], ' pm-stats--sm cs-stats')
        + '<p class="pm-meta-text om-source">From the team’s seller survey (456 responses), led by UX research.</p>'
        + callout('What the data showed', 'The manual listing process was slow, error-prone and inconsistent, leaving listings hard to discover.')
        + f'<section class="om-ns pm-panel pm-panel--accent" aria-labelledby="om-ns-h"><p class="om-ns__label" id="om-ns-h">{_l("sparkles")}The opportunity</p>'
          '<p class="om-ns__text">Design an autofill feature that brings AI into the listing flow, helping sellers quickly create compelling, search-friendly listings and raising listing quality across the platform.</p></section>'),

    section('role', 'My role', 'I made autofill findable, clear and easy to steer.',
        lede('The team had already explored three versions of the listing flow. The same three gaps came up in all of them, and closing them became my focus.')
        + versions()
        + callout('Three gaps', 'Sellers missed autofill, couldn’t tell what it wrote, and wanted more say in the result.')
        + focus()
        + lede('I tackled them in three phases, the sections that follow: discover where AI could help, conceptualize what it should do, then design how it fits the page.')),

    section('discover', 'Discover', 'I started by asking where AI could actually help.',
        lede('Before designing anything, I needed to uncover where AI could help sellers most, and how we could guide them to a listing they’re happy with.',
             'I partnered with UX research to pull the survey and interview findings and spot the gaps, and collaborated with engineers and product managers to map the AI’s constraints and feasibility. Knowing its limits early kept the design honest.',
             'To fill the gaps, I ran desk research on how people use AI tools, and mapped a SWOT analysis of Shopify’s and Trustana’s AI listing features.')
        + swot()
        + '<h3 class="cs-h3">I turned five findings into five design priorities.</h3>'
        + lede('I prioritized decisions rooted in our research findings and competitor data.')
        + findings()),

    section('concept', 'Conceptualize', 'I mapped the flow before designing a screen.',
        lede('With priorities set, I defined how autofill should work: the flows for new and returning sellers, the triggers that start it, and a feedback loop for refining what it writes. Three qualities guided every choice.')
        + items([('Simplicity', 'Sellers understand how to start at a glance.'),
                 ('Flexibility', 'The experience feels effortless, even within the AI’s limits.'),
                 ('Better with feedback', 'Results improve as sellers react to them.')], grid=True)
        + lede('The key trigger came from the data: AI needs only a title and a category to draft a listing. Using this information, I built the flow around those two fields, from the first click to a published listing.')
        + framed(flow(), 'The flow I designed, from two required fields to a published listing. Hover over or select a step to see it.')
        + '<h3 class="cs-h3">My first concept</h3>'
        + lede('I built my first layout within OmniSynkAI’s design system:')
        + items([('A sidebar card', 'Invited sellers to “Try listing with Autofill,” with per-platform publishing toggles below it.'),
                 ('Feedback on every field', 'Each AI-written field had controls to browse versions, rate them and regenerate.'),
                 ('A compare message', 'After autofill, a message invited sellers to compare versions.')])
        + first_concept()
        + lede('Reviewing it against my priorities, the AI’s limits and the team’s plans, I took three lessons into the final design, one for each gap.')),

    section('solution', 'Design', 'Autofill that’s easy to find, clear to read and simple to steer.',
        lede('The launch version answers each of the three gaps, then hands off to our publishing flow.')
        + before_v4()
        + sub('placement', 'Placement', 'I moved autofill to where every listing starts.',
              'Sellers start with a title and a category, exactly what autofill needs, so I put autofill right beside them.',
              shot('empty', 'Autofill sits in the title bar, beside the two fields it needs.', [(81.8, 14.6), (23.0, 18.6), (98.2, 14.6)],
                   [('Unlocks when ready', 'Lights up once both fields are filled in.'),
                    ('Explains itself', 'One line says what autofill does.'),
                    ('Always in reach', 'The bar stays fixed as sellers scroll.')])
              + pair(shot('filling', 'A short dialog shows AI at work, with a way to cancel.', size=' om-fig--sm'), ''))
        + sub('clarity', 'Clarity', 'I created a visual language for AI content.',
              'Sellers need to know what to double-check, so everything AI writes looks different from what they typed.',
              shot('retoned', 'After a tone change: the new tags are highlighted, and the status invites edits.', [(69.6, 94.0), (22.6, 19.6), (43.0, 94.0)],
                   [('Purple highlights', 'Mark what AI just wrote.'),
                    ('A clear status', 'Invites edits, not blind trust.'),
                    ('Only what’s new', 'Earlier content returns to plain text.')])
              + pair(shot('filled', 'Right after autofill, everything AI wrote is highlighted.', size=' om-fig--sm'), ''))
        + sub('control', 'Control', 'I fit the feedback loop to what the AI could do.',
              'Feedback on every field was more than the AI could support, so I narrowed it to three actions in one menu.',
              shot('menu', 'More options in the title bar: regenerate, change tone or clear fields.', [(85.6, 25.5), (86.0, 32.7), (71.4, 29.1)],
                   [('Regenerate', 'A fresh draft when the first misses.'),
                    ('Change tone', 'Seven tones to match the brand.'),
                    ('Clear fields', 'Start over, after a confirmation.')])
              + pair(shot('tone', 'Seven tones, from formal to playful.', size=' om-fig--sm'),
                     shot('clear', 'Clearing asks for confirmation first.', size=' om-fig--sm')))
        + sub('publish', 'Publishing', 'One listing, published everywhere.',
              'Sellers choose their marketplaces at publish time, then preview the listing before it goes live.',
              pair(shot('platforms', 'Choose the marketplaces to list on.', size=' om-fig--sm'),
                   shot('confirm', 'A last check, with a preview, before posting.', size=' om-fig--sm')))
        + CP.lightbox()),

    section('impact', 'Impact &amp; reflection', 'Sellers found autofill, and liked using it.',
        lede('Autofill shipped in the September 2024 soft launch with the title bar entry point, purple AI cues and the More options menu in place. In pre-launch testing, 78% of testers were satisfied with autofill, and after launch, average listing time fell by 60% across the listing flow.')
        + impact_box()
        + lede('OmniSynkAI has since sunset, but the project taught me how to design AI that empowers sellers while keeping them in control of their listings.')
        + '<h3 class="cs-h3">What I learned</h3>'
        + '<div class="cs-pair om-trio">'
        + panel('Use earlier iterations as a guide', '<p>Studying three earlier versions first meant I could focus on the problems no one had solved yet.</p>', ' pm-panel--tonal', 'p-l1')
        + panel('Design around the model’s limits', '<p>Knowing what the AI could reliably do turned a busy feedback system into three clear actions.</p>', ' pm-panel--tonal', 'p-l2')
        + panel('Make AI visible, not magic', '<p>Sellers trust AI more when they can see what it wrote and change it easily.</p>', ' pm-panel--tonal', 'p-l3')
        + '</div>'
        + '<p class="pm-meta-text om-credit">Designed with the OmniSynkAI team: the lead designer, a fellow product designer, UX research, product and engineering. Screens from the approved prototype, shared with permission.</p>'),
])

HEADER = '''  <header class="cs-head">
    <ul class="cs-badges" aria-label="Disciplines"><li class="pm-badge">Product design</li><li class="pm-badge">AI</li><li class="pm-badge">Web</li></ul>
    <h1 class="cs-title">Introducing AI autofill to cut e-commerce listing time by 60%</h1>
  </header>

  <section class="cs-facts" aria-label="Project details"><dl class="cs-facts__list">
    <div><dt>Role</dt><dd>Product design intern</dd></div>
    <div><dt>Team</dt><dd>3 product designers</dd><dd>1 UX researcher</dd><dd>1 PM</dd><dd>3 engineers</dd></div>
    <div><dt>Timeline</dt><dd>July – September 2024</dd></div>
    <div><dt>Skills</dt><dd>AI interaction design</dd><dd>Competitive analysis</dd><dd>Prototyping</dd></div>
  </dl></section>'''

TLDR = f'''      <dl class="cs-tldr__rows">
        <div class="cs-tldr__row"><dt>Background</dt><dd>OmniSynkAI helped sellers list products across marketplaces. Its listing page made them fill in every field by hand.</dd></div>
        <div class="cs-tldr__row"><dt>Problem</dt><dd>In a survey of 456 sellers, a quarter called cross-platform listing a nightmare, and many paid assistants to keep up.</dd></div>
        <div class="cs-tldr__row"><dt>My role</dt><dd>I joined the team on the launch version of AI autofill, focusing on where it lives on the page, how AI content is marked, and how sellers steer it.</dd></div>
        <div class="cs-tldr__row"><dt>Outcome</dt><dd>Autofill shipped beside the fields it needs, with purple cues for AI content and a More options menu to steer it. Listing time fell 60%.</dd></div>
      </dl>
      {stats(STATS_TEAM, ' pm-stats--sm cs-tldr__stats')}
      {team_source()}'''

CSS = r"""
/* Prototype stills: the screen on the grey figure stage, lifted slightly */
.om-stage { padding: var(--space-4); }
.om-shot { display: block; width: 100%; height: auto; border-radius: var(--radius-sm); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-sm); }
.om-pair { display: grid; gap: var(--space-6); grid-template-columns: minmax(0, 1fr); }
@container (min-width: 768px) { .om-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-5); } }
.cs-section > .om-pair, .cs-section > .om-fp { margin-block: var(--space-2); }
.cs-points--plain li { grid-template-columns: minmax(0, 1fr); }
.cs-stats .pm-stats__item { justify-content: flex-end; }
.om-source { margin: var(--space-3) 0 0; max-width: 60ch; }
.cs-section > .pm-stats + .om-source { margin-top: calc(var(--space-3) - var(--space-6)); }
.om-credit { margin: 0; }
.om-need .pm-media__fallback span:last-child { max-width: 36ch; text-align: center; }
@container (min-width: 768px) { .om-trio { grid-template-columns: repeat(3, minmax(0, 1fr)); } }



/* The opportunity: the page's one accent-tinted statement, like Procense's North Star */
.om-ns { margin: var(--space-2) 0; padding: var(--space-6); display: grid; gap: var(--space-3); }
.om-ns__label { margin: 0; display: flex; align-items: center; gap: var(--space-2); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.om-ns__label .pm-icon { width: 16px; height: 16px; }
.om-ns__text { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }


/* Results: a container so the numbers stand out */
.om-impact { container-type: inline-size; margin: var(--space-2) 0; }
.om-impact .pm-stats__item { flex-direction: column-reverse; }  /* value first; flex-end = top in column-reverse */
/* Each result in its own accent-tinted container (the page's accent surface, as on the opportunity statement), value in the
   accent text colour, label in secondary text. Three across from 560px, stacked below. */
.om-impact .pm-stats { margin: 0; padding-top: 0; border-top: 0; display: grid; gap: var(--space-3); grid-template-columns: minmax(0, 1fr); }
@container (min-width: 560px) { .om-impact .pm-stats { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.om-impact .pm-stats__item { justify-content: flex-end; gap: var(--space-2); padding: var(--space-5); }
.om-impact .pm-stats__value { color: var(--color-text-link); }
.om-impact .pm-stats__label { font-family: var(--font-sans); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.om-impact .om-source { margin-top: var(--space-3); }
/* Key insight: large text on a surface panel with a cobalt rule */
.om-callout { margin: var(--space-2) 0; padding: var(--space-5) var(--space-6); display: grid; gap: var(--space-2); }
.om-callout__k { margin: 0; display: flex; align-items: center; gap: var(--space-2); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-secondary); }
.om-callout__k .pm-icon { width: 16px; height: 16px; }
.om-callout__t { margin: 0; font-size: var(--type-h4, var(--type-body-lg)); line-height: var(--line-h4, var(--line-body-lg)); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
/* Findings: the source as a badge, top right of each finding */
.om-fd__h { display: flex; align-items: flex-start; justify-content: space-between; gap: var(--space-3); }
.om-fd__h .pm-badge { flex: none; margin-top: 1px; }
/* Three-item lists go three across, so none is left on its own row */
@container (min-width: 768px) { .cs-points--grid.om-g3 { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-6); } }
/* Solution subsections: heading and one line, then the main screen full width (notes above it, three across from 640px),
   supporting screens two across below. Every screen has the Procense expand button and opens in the Lightbox. */
.om-sub { container-type: inline-size; margin-top: var(--space-10, 40px); display: grid; gap: var(--space-3); }
.om-sub + .om-sub { padding-top: var(--space-10, 40px); border-top: 1px solid var(--color-border-subtle); }
.om-sub .cs-eyebrow, .om-sub .cs-h3 { margin: 0; }
.om-sub__line { margin: 0 0 var(--space-3); max-width: 60ch; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); }
.om-sub .pm-frame { margin: 0; }
.om-sub .om-pair { margin-top: var(--space-3); }
@container (min-width: 520px) { .om-sub .om-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-4); } }
.om-sub .pr-notes { margin-bottom: var(--space-4); }
.om-pinwrap .pr-mk--btn { z-index: 1; }
.om-pinwrap, .cs-ba__frame { isolation: isolate; }
.om-pinwrap > .pr-expand { top: var(--space-2); right: var(--space-2); }
/* Flow: Procense's stepper on this page's stage; the design decision box is neutral (Procense's risk box is a warning) */
.om-stage:has(.pr-flow) { container-type: inline-size; padding: var(--space-6) var(--space-5) var(--space-5); }
.pr-flow__risk.om-dec { background: var(--color-bg-surface); box-shadow: none; border-radius: var(--radius-md); }  /* Panel tonal; outranks Procense's warning box */
.om-dec .pr-flow__rl { color: var(--color-text-secondary); }
.om-dec .pr-flow__rl .pm-icon { width: 16px; height: 16px; flex: none; }
.pr-note__t { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.pr-note__d { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
/* The three gaps: badges on the v3 screen, plain numbered notes beside it (stacked below a 640px stage) */
.om-gap { container-type: inline-size; padding: var(--space-5); }
.om-gap__grid { display: grid; gap: var(--space-5); grid-template-columns: minmax(0, 1fr); align-items: center; }
@container (min-width: 640px) { .om-gap__grid { grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: var(--space-6); } }
.om-gap__img { position: relative; }
.om-pin { position: absolute; transform: translate(-50%, -50%); box-shadow: 0 0 0 2px var(--paper), 0 1px 3px rgb(11 18 32 / 28%); }
.om-gap__notes { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-5); }
.om-gap__notes li { display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: var(--space-3); align-items: start; }
.om-gap__notes h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); letter-spacing: 0; color: var(--color-text-primary); }
.om-gap__notes p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.om-gap__notes .om-gap__k { font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); margin-bottom: 2px; }
/* Versions: an open vertical timeline, after the landing's Experience timeline: label (right-aligned) · rail and dot · body */
.om-tl { container-type: inline-size; list-style: none; margin: var(--space-4) 0; padding: 0; }
.om-tl__v { position: relative; display: grid; grid-template-columns: 11rem 12px minmax(0, 1fr); column-gap: var(--space-5); padding-bottom: var(--space-6); }
.om-tl__v:last-child { padding-bottom: 0; }
.om-tl__v::before { content: ""; position: absolute; left: calc(11rem + var(--space-5) + 5px); top: 18px; bottom: -4px; width: 2px; border-radius: 1px; background: var(--color-border-subtle); }
.om-tl__v:last-child::before { display: none; }
.om-tl__k { display: grid; justify-items: end; text-align: right; gap: var(--space-2); }
.om-tl__k p { margin: 0; display: flex; align-items: baseline; justify-content: flex-end; gap: var(--space-2); }
.om-tl__n { font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
.om-tl__dot { position: relative; z-index: 1; width: 12px; height: 12px; margin-top: 6px; border-radius: 50%; background: var(--color-bg-canvas); box-shadow: inset 0 0 0 2px var(--color-border-default); }
.om-tl__v.is-mine .om-tl__dot { background: var(--color-selected-indicator); box-shadow: 0 0 0 3px var(--color-action-selected-bg); }
.om-tl__body { display: grid; gap: var(--space-2); justify-items: start; min-width: 0; }
.om-tl__d { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-primary); }
.om-tl__l { margin: 0; padding: var(--space-2) var(--space-3); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.om-tl__l span { font-weight: var(--weight-medium); color: var(--color-text-primary); }
.om-tl__l span::after { content: ": "; }
@container (max-width: 479px) {
  .om-tl__v { grid-template-columns: 12px minmax(0, 1fr); column-gap: var(--space-4); }
  .om-tl__v::before { left: 5px; }
  .om-tl__k { grid-column: 2; justify-items: start; text-align: left; }
  .om-tl__k p { justify-content: flex-start; }
  .om-tl__dot { grid-column: 1; grid-row: 1; }
  .om-tl__body { grid-column: 2; margin-top: var(--space-2); }
}
/* Findings -> priorities: two columns split by an arrow column, rows divided by hairlines, no boxes */
.om-fp { container-type: inline-size; margin: var(--space-2) 0; }
.om-fp__head { display: none; }
.om-fp__list { list-style: none; margin: 0; padding: 0; }
.om-fp__row { display: grid; gap: var(--space-2); padding: var(--space-4) 0; border-top: 1px solid var(--color-border-subtle); }
.om-fp__row:last-child { border-bottom: 1px solid var(--color-border-subtle); }
.om-fp__c { display: grid; gap: var(--space-1); align-content: start; min-width: 0; }
.om-fp__c h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); letter-spacing: 0; color: var(--color-text-primary); }
.om-fp__c p:not(.om-fp__k) { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.om-fp__k { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.om-fp__goal { padding: var(--space-4) var(--space-5); }
.om-fp__arrow { color: var(--color-text-tertiary); transform: rotate(90deg); justify-self: start; }
.om-fp__arrow .pm-icon { width: 20px; height: 20px; }
@container (min-width: 640px) {
  .om-fp__head { display: grid; grid-template-columns: minmax(0, 1fr) 48px minmax(0, 1fr); padding-bottom: var(--space-2); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
  .om-fp__row { grid-template-columns: minmax(0, 1fr) 48px minmax(0, 1fr); gap: 0; align-items: center; }
  .om-fp__k { display: none; }
  .om-fp__arrow { transform: none; justify-self: center; align-self: center; }
}
/* Solution callouts: coral badges on the screens, matching numbered notes in the copy column; hovering a note lifts its badge */
.om-pinwrap { position: relative; }
.om-pin.is-hover { transform: translate(-50%, -50%) scale(1.25); }
@media (prefers-reduced-motion: no-preference) { .om-pin { transition: transform .2s cubic-bezier(.22,1,.36,1); } }
.om-notes { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
.om-notes li { display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: var(--space-3); align-items: start; }
.om-notes h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); letter-spacing: 0; color: var(--color-text-primary); }
.om-notes p { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
/* SWOT: a Miro-style board. One container (radius-md, surface, subtle ring) split into quadrants by hairlines.
   Sticky notes use the system's state tints (themed), a hairline in the state colour, a lifted shadow and a slight tilt;
   text is Instrument Sans (body-sm, 500) with the tag in the meta style. Two by two from 600px. */
.om-swot { container-type: inline-size; margin: var(--space-2) 0; }
.om-swot__grid { display: grid; grid-template-columns: minmax(0, 1fr); overflow: hidden; }
.om-swot__q + .om-swot__q { border-top: 1px solid var(--color-border-default); }
@container (min-width: 600px) {
  .om-swot__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .om-swot__q + .om-swot__q { border-top: 0; }
  .om-swot__q:nth-child(odd) { border-right: 1px solid var(--color-border-default); }
  .om-swot__q:nth-child(-n + 2) { border-bottom: 1px solid var(--color-border-default); }
}
.om-swot__q { --tone: var(--color-state-info); --tone-bg: var(--color-state-info-bg); padding: var(--space-4) var(--space-4) var(--space-5); display: grid; gap: var(--space-4); align-content: start; }
.om-swot__q--success { --tone: var(--color-state-success); --tone-bg: var(--color-state-success-bg); }
.om-swot__q--error { --tone: var(--color-state-error); --tone-bg: var(--color-state-error-bg); }
.om-swot__q--warning { --tone: var(--color-state-warning); --tone-bg: var(--color-state-warning-bg); }
.om-swot__head { display: grid; gap: var(--space-1); }
.om-swot__head h4 { margin: 0; display: flex; align-items: center; gap: var(--space-2); font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); letter-spacing: 0; color: var(--color-text-primary); }
.om-swot__sw { width: 12px; height: 12px; border-radius: 3px; background: var(--tone); flex: none; }
.om-swot__head p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.om-swot__notes { list-style: none; margin: 0; padding: 0 var(--space-1) var(--space-2); display: grid; gap: var(--space-4) var(--space-3); grid-template-columns: repeat(auto-fill, minmax(6.25rem, 1fr)); }
/* Each note: the li carries the tilt; the paper is a flat square of the
   quadrant's state tint, deepened with a touch of the state colour, with a slightly darker adhesive band at the top and a lifted shadow. */
.om-swot__note { position: relative; transform: rotate(-1.6deg); }
.om-swot__note:nth-child(2) { transform: rotate(1.4deg) translateY(3px); }
.om-swot__note:nth-child(3) { transform: rotate(.8deg) translateY(-2px); }
.om-swot__note:nth-child(4) { transform: rotate(-1deg) translateY(3px); }
.om-swot__paper { position: relative; aspect-ratio: 1; padding: var(--space-2) var(--space-2) var(--space-2) var(--space-3); display: flex; flex-direction: column; gap: var(--space-1);
  background-color: color-mix(in srgb, var(--tone) 16%, var(--tone-bg));
  background-image: linear-gradient(to bottom, color-mix(in srgb, var(--tone) 6%, transparent) 0, color-mix(in srgb, var(--tone) 6%, transparent) 16%, transparent 16%);
  box-shadow: 0 1px 1px rgb(11 18 32 / 10%), 0 12px 12px -10px rgb(11 18 32 / 32%); color: var(--color-text-primary); }
.om-swot__tag { font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-secondary); }
.om-swot__txt { font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); text-wrap: pretty; }
/* First-concept prototype video on the figure stage */
.om-video { display: block; width: 100%; height: auto; border-radius: var(--radius-sm); background: var(--white); }
/* Timeline motion (landing Experience timeline, top to bottom): segments grow in order, dots pop and rows fade in as the
   line reaches them, v4 pulses on arrival. --seg is one segment's duration. */
.om-tl { --seg: calc(var(--motion-duration-base, 200ms) * 2.4); }
.om-anim .om-tl__v::before { transform: scaleY(0); transform-origin: top; }
.om-anim .om-tl__dot { transform: scale(0); }
.om-anim .om-tl__k, .om-anim .om-tl__body { opacity: 0; transform: translateY(var(--space-1)); }
.om-anim .om-tl.is-in .om-tl__v::before { transform: none; transition: transform var(--seg) linear calc(var(--i) * var(--seg) + 120ms); }
.om-anim .om-tl.is-in .om-tl__dot { transform: none; transition: transform var(--motion-duration-base, 200ms) var(--motion-ease, ease) calc(var(--i) * var(--seg)); }
.om-anim .om-tl.is-in .om-tl__k, .om-anim .om-tl.is-in .om-tl__body { opacity: 1; transform: none;
  transition: opacity calc(var(--motion-duration-base, 200ms) * 2) var(--motion-ease, ease) calc(var(--i) * var(--seg)), transform calc(var(--motion-duration-base, 200ms) * 2) var(--motion-ease, ease) calc(var(--i) * var(--seg)); }
.om-anim .om-tl.is-in .is-mine .om-tl__dot::after { content: ""; position: absolute; inset: -3px; border-radius: 50%; box-shadow: 0 0 0 2px var(--color-selected-indicator); opacity: 0;
  animation: om-land calc(var(--motion-duration-base, 200ms) * 4) ease-out calc(var(--i) * var(--seg) + 120ms) 1; }
@keyframes om-land { 0% { opacity: .9; transform: scale(1); } 100% { opacity: 0; transform: scale(2.2); } }
"""

OMNI = dict(page_title='OmniSynkAI Case Study', out='omnisynkai/index.html', sections=SECTIONS, body=BODY, header=HEADER, tldr=TLDR,
            css=FLOW_CSS + MK_CSS + LB_CSS + BA_CSS + CSS + CP.PT_CSS + TLS_CSS + OH.CSS, js=FLOW_JS + ANN_JS + LB_JS + BA_JS + VIDEO_JS + TL_JS + OH.JS,
            hero=OH.html(I=I), tldr_after=tldr_story())

if __name__ == '__main__':
    print(len(C.render(OMNI)))
