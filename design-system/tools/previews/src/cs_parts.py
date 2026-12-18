"""Case-study components, rebuilt from the Mensio handoff (docs/mensio/HANDOFF.md) in Paper × Midnight.

Everything here uses semantic tokens and existing components (Panel, Badge, Button, StatRow, ImageFrame).
Brand colour appears only in project media (the hero's Mensio-blue stage and the Figma screens), as on the landing.
Each builder returns markup; CSS and JS for all of them are in PARTS_CSS and PARTS_JS.
Once a part is used on a second case study, promote it to a design-system component.
"""
from lib import I, _l

A = 'assets/'  # Mensio media, relative to mensio/index.html

# ---------- Clip: a short muted loop in a 16:10 ImageContainer, letterboxed on the sunken surface, with a pause control ----------
def clip(src, poster, label, w, h, caption, caps=()):
    """caps: (start second, text) pairs, shown one at a time over the clip's bottom edge, here and in the Lightbox.
    They repeat what the aria-label already says, so screen readers skip them."""
    import json, html as H
    data = f' data-caps="{H.escape(json.dumps(caps))}"' if caps else ''
    return (f'<div class="pm-media pm-media--16x10 cs-clip" data-lb-item data-lb-caption="{caption}">'
            f'<video class="cs-clip__video" muted loop playsinline preload="metadata" width="{w}" height="{h}" poster="{poster}" aria-label="{label}" data-autoplay{data}>'
            f'<source src="{src}" type="video/mp4"></video>'
            + ('<p class="cs-clip__cap" aria-hidden="true"></p>' if caps else '') +
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm cs-clip__toggle" aria-label="Pause video" data-video-toggle>{I["pause"]}</button>'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand cs-expand" data-lb-open aria-label="View larger: {caption}">{I["expand"]}</button></div>')

# ---------- Before/after slider ----------
def before_after(before, before_alt, after, after_alt, before_note, after_note, w=1440, h=1024):
    return ('<div class="cs-ba" data-ba>'
            '<div class="cs-ba__head">'
            f'<div class="cs-ba__side"><button type="button" class="pm-btn pm-btn--secondary pm-btn--sm" data-go="100" aria-pressed="false">{_l("arrow-left")}Before</button><p>{before_note}</p></div>'
            f'<div class="cs-ba__side cs-ba__side--r"><button type="button" class="pm-btn pm-btn--secondary pm-btn--sm" data-go="0" aria-pressed="false">After{_l("arrow-right")}</button><p>{after_note}</p></div>'
            '</div>'
            f'<div class="cs-ba__frame" style="--pos:50%;--ar:{w} / {h}">'
            f'<img class="cs-ba__img" src="{after}" alt="{after_alt}" loading="lazy" width="{w}" height="{h}">'
            f'<div class="cs-ba__before"><img class="cs-ba__img" src="{before}" alt="{before_alt}" loading="lazy" width="{w}" height="{h}"></div>'
            f'<div class="cs-ba__line" aria-hidden="true"><span class="cs-ba__knob">{_l("chevrons-left-right")}</span></div>'
            '<input class="cs-ba__range" type="range" min="0" max="100" value="50" step="0.5" aria-label="Compare before and after: drag left to show more of the redesign">'
            '</div></div>')

# ---------- Custom request timeline ----------
LANES = ['Customer', 'Analyst', 'Manager']
STEPS8 = [
 (0, ['Emails a', 'request'], 'above', 'The customer emails one line, usually just a metric and a brand or program.'),
 (1, ['Asks', 'follow-ups'], 'below', 'The analyst asks for the date range, live or replay, verbal or social, competitors and an asset breakdown.'),
 (0, ['Gets on', 'a call'], 'above', 'If email isn’t enough, the analyst and customer get on a call to pin the request down.'),
 (1, ['Builds', 'the pull'], 'below-left', 'About 10 minutes in Mensio. Analysts pulled extra data so nothing would be missed.'),
 (2, ['Reviews', 'the pull'], 'below', 'A manager checks the pull before it can be saved and exported.'),
 (1, ['Exports,', 'cleans in Excel'], 'above-left', 'The analyst exports to Excel and filters out what the customer didn’t ask for. This took about 35% of an analyst’s day.'),
 (0, ['Receives', 'a file'], 'above', 'The customer gets an Excel file, not a chart they can change themselves.'),
 (1, ['Revises', 'the pull'], 'above-right', 'About 1 in 3 requests come back, often a month later, for roughly an hour of rework.'),
]

CHECK = _l('check', 'pm-icon cs-tl__ck')
AFTER6 = ['Preset or Guided Setup', 'Metrics', 'Date range', 'Groupings', 'Filters', 'Review &amp; Fetch']  # the customer-run flow (Serena: her collaborator's after steps)
def _after(hidden=True):
    """The same request after the redesign: one person, one tool, six steps in a single Customer lane."""
    steps = ''.join(f'<li><span class="cs-tl__num cs-tla__n">{i + 1}</span><span class="cs-tla__t">{t}</span></li>' for i, t in enumerate(AFTER6))
    return (f'<div class="cs-tla" data-tl-after{" hidden" if hidden else ""}><div class="cs-tla__band"><p class="cs-tla__lane">Customer</p>'
            f'<div class="cs-tla__wrap"><span class="cs-tla__track" aria-hidden="true"><i></i></span><ol class="cs-tla__steps" aria-label="The request now, six steps">{steps}</ol></div></div>'
            '<p class="cs-tl__sum"><strong>One person, one tool:</strong> the customer builds the chart in Mensio, with no analyst in the loop.</p></div>')
def timeline(stacked=False, uid=''):
    """Fig. 2. Default: a Before | After toggle. stacked=True (TL;DR): Before above After, each with its own label and
    facts, no toggle; After plays through each time it scrolls into view. uid keeps SVG ids unique per copy."""
    VW, LT, LH = 680, 0, (100 if stacked else 120)
    xs = [134 + i * 68 for i in range(8)]
    yc = [LT + LH * k + LH / 2 for k in range(3)]
    pts = [(xs[i], yc[s[0]]) for i, s in enumerate(STEPS8)]
    VH = LH * 3
    svg = f'<svg class="cs-tl__svg" viewBox="0 0 {VW} {VH}" aria-hidden="true" focusable="false">'
    svg += (f'<defs><marker id="cs-tl-arrow{uid}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path class="cs-tl__arrowhead" d="M1,1 L9,5 L1,9" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')
    for k, name in enumerate(LANES):
        y = LT + LH * k
        if k % 2 == 0: svg += f'<rect class="cs-tl__band" x="0" y="{y}" width="{VW}" height="{LH}" rx="8"/>'
        svg += f'<text class="cs-tl__lane" x="16" y="{y + LH / 2 + 4}">{name}</text>'
    (x7, y7), (x3, y3) = pts[7], pts[3]
    dip = yc[1] + LH * 0.6
    svg += f'<path class="cs-tl__loop" d="M{x7},{y7 + 16} C{x7 + 8},{dip + 10} {x3 + 40},{dip + 10} {x3 + 10},{y3 + 16}" marker-end="url(#cs-tl-arrow{uid})"/>'
    svg += f'<text class="cs-tl__loop-t" x="{(xs[5] + xs[7]) / 2 + 10}" y="{dip + 24}" text-anchor="middle">1 in 3 come back</text>'
    for i in range(7):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        kk = (bx - ax) * 0.8
        d = f'M{ax},{ay} C{ax + kk},{ay} {bx - kk},{by} {bx},{by}'
        svg += f'<path class="cs-tl__seg" d="{d}"/><path class="cs-tl__fill" data-seg="{i + 1}" pathLength="1" d="{d}"/>'
    for i, ((x, y), (lane, lab, pos, desc)) in enumerate(zip(pts, STEPS8)):
        below = pos.startswith('below')
        anchor = 'end' if pos.endswith('left') else ('start' if pos.endswith('right') else 'middle')
        tx = x - 12 if anchor == 'end' else (x + 12 if anchor == 'start' else x)
        y1 = y + 36 if below else y - 38
        svg += (f'<text class="cs-tl__lbl" data-lbl="{i}" x="{tx}" y="{y1}" text-anchor="{anchor}">'
                f'<tspan x="{tx}">{lab[0]}</tspan><tspan x="{tx}" dy="16">{lab[1]}</tspan></text>')
    svg += '</svg>'
    # Real buttons sit over the dots, positioned in % of the drawing, so the steps are focusable and keyboard-driven
    btns = ''.join(
        f'<button type="button" class="cs-tl__dot" data-i="{i}" style="left:{x / VW * 100:.3f}%;top:{y / VH * 100:.3f}%"'
        f'aria-label="Step {i + 1} of 8, {LANES[s[0]]}: {" ".join(s[1])}" aria-pressed="false"><span class="cs-tl__dn">{i + 1}</span>{CHECK}</button>'
        for i, ((x, y), s) in enumerate(zip(pts, STEPS8)))
    data = ''.join(f'<template data-step="{i}">{LANES[s[0]]}|{" ".join(s[1])}|{s[3]}</template>' for i, s in enumerate(STEPS8))
    vert = '<ol class="cs-tl__list">' + ''.join(
        f'<li><span class="cs-tl__num" aria-hidden="true">{i + 1}</span><div><p class="cs-tl__who">{LANES[s[0]]}</p>'
        f'<p class="cs-tl__t">{" ".join(s[1])}</p><p class="cs-tl__d">{s[3]}</p></div></li>' for i, s in enumerate(STEPS8)) + '</ol>'
    facts = lambda rows, attr: (f'<dl class="cs-tl__facts" {attr}>' + ''.join(f'<div><dd>{v}</dd><dt>{k}</dt></div>' for v, k in rows) + '</dl>')
    toggle = ('<div class="pm-tabs pm-tabs--segmented cs-tl__seg"><div class="pm-tabs__list" role="group" aria-label="Show the request">'
              '<button type="button" class="pm-tabs__tab" aria-pressed="true" data-tl-view="before">Before: analyst-run</button>'
              '<button type="button" class="pm-tabs__tab" aria-pressed="false" data-tl-view="after">After: customer-run</button></div></div>')
    bfacts = facts([('8', 'steps'), ('3', 'roles'), ('3', 'tools'), ('~1 day', 'end to end')], 'data-tl-before-facts')
    afacts = facts([('6', 'steps'), ('1', 'person'), ('1', 'tool'), ('~10 min', 'projected')], 'data-tl-after-facts' + ('' if stacked else ' hidden'))
    before = (f'<div data-tl-before><div class="cs-tl__wide"><div class="cs-tl__stage">{svg}{btns}</div>'
            '<div class="cs-tl__detail" data-tl-live><span class="cs-tl__num cs-tl__num--lg" data-n>8</span><div data-tl-body>'
            '<p class="cs-tl__who" data-who>The whole request</p><p class="cs-tl__t" data-t>8 steps and 7 handoffs for one chart</p>'
            '<p class="cs-tl__d" data-d>About a day end to end. Hover, tap or use the arrow keys on a step to see what happened there.</p></div></div>'
            f'<div class="cs-tl__bar"><button type="button" class="pm-btn pm-btn--ghost pm-btn--sm" aria-pressed="false" data-tl-toggle hidden>{I["pause"]}<span>Pause</span></button></div></div>'
            f'<div class="cs-tl__narrow">{vert}<p class="cs-tl__sum">8 steps and 7 handoffs for one chart, about a day end to end. About 1 in 3 come back for rework.</p></div></div>')
    if stacked:
        part = lambda k, f, body: f'<div class="cs-tl__part"><div class="cs-tl__head"><p class="cs-tl__k">{k}</p>{f}</div>{body}</div>'
        return ('<div class="cs-tl cs-tl--stacked" data-tl data-tl-stacked>' + data
                + part('Before: analyst-run', bfacts, before) + part('After: customer-run', afacts, _after(False)) + '</div>')
    head = '<div class="cs-tl__head">' + toggle + bfacts + afacts + '</div>'
    return '<div class="cs-tl" data-tl>' + head + data + before + _after() + '</div>'

# ---------- Customer emails (content after Serena's reference, 2026-11-30), built from the system: each is a default
# Panel; the questions are marked in annotation coral (marking up a recreated artifact); the pull is a row of Badges,
# each with a small square in Mensio's colour code mapped to system hues. ----------
CHIP_KIND = {'m': 'Metric', 'd': 'Date range', 'g': 'Grouping', 'f': 'Filter'}
def _hl(t): return f'<mark>{t}</mark>'
def _pull(chips):
    return ('<ul class="cs-mail__chips" aria-label="Their pull">'
            + ''.join(f'<li class="pm-badge cs-mail__chip cs-mail__chip--{k}"><span class="cs-mail__key" aria-hidden="true"></span><span class="pm-sr">{CHIP_KIND[k]}: </span><span class="cs-mail__ct">{t}</span></li>'
                      for k, t in chips) + '</ul>')
def _mail(paras, sig, subject='', to=''):
    head = ''
    if subject:
        head = (f'<dl class="cs-mail__meta"><div><dt>Subject</dt><dd>{subject}</dd></div>'
                f'<div><dt>To</dt><dd>{to}</dd></div></dl>')
    return f'<li><article class="pm-panel cs-mail" aria-label="Email from a {sig.lower()}">{head}<div class="cs-mail__msg">{paras}<p class="cs-mail__sig">{sig}</p></div></article></li>'
def emails(only=None):  # only='brand': just the brand partner's email (Mensio, 2026-12-10)
    e1 = _mail('<p class="cs-mail__body">We’ve cut the data down to only home games as we think this is the cleanest way to isolate / keep from double counting. ' + _hl('Is this correct?') + '</p>'
               '<p class="cs-mail__body">If the way we’ve cut the data for total EMV by team isn’t the cleanest way to do it, ' + _hl('could you please help us get there?') + '</p>',
               'Consultant, strategy firm', 'RE: Retailer EMV by team', 'Mensio analytics team')
    e2 = _mail('<p class="cs-mail__body">I was playing around with the dashboard and used these filters to pull the data for each brand individually into Excel.</p>'
               + _pull([('m', 'Equivalent Media Value [Visual]'), ('d', '2025-08-01 – 2026-09-08'), ('g', 'Teams (Bars)'), ('g', 'Leagues (Bar Segments)'),
                        ('f', 'Brands › Brand A'), ('f', 'Networks (165) › A&amp;E, ABC, ACC…'), ('f', 'Event Types › Home Games'),
                        ('f', 'Asset Types (47) › Ball, Basketball…'), ('f', 'Program Sub-Genres (14) › NBA…')])
               + '<p class="cs-mail__body">' + _hl('I just wanted to double-check that I’m doing this correctly') + ' and that the numbers look right.</p>',
               'Brand partner')
    return f'<ul class="cs-mails">{e2 if only == "brand" else e1 + e2}</ul>'

def email_well(caption, only=None, fit=720, wide=False):  # wide: one email laid out horizontally (Mensio, Serena 2026-12-14)
    """The emails, scaled down to fit a 16:10 ImageContainer (same size as the video slot beside them), with
    ImageFrame's expand button; the shared Lightbox shows them full size."""
    return (f'<div class="pm-media pm-media--16x10 cs-mailwell" data-lb-item data-lb-caption="{caption}" role="group" aria-label="{caption}">'
            f'<div class="cs-mailwell__fit{" cs-mailwell__fit--one" if only else ""}{" cs-mailwell__fit--wide" if wide else ""}" data-fit="{fit}">{emails(only)}</div>'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand cs-expand" data-lb-open aria-label="View larger: {caption}">{I["expand"]}</button></div>')

# ---------- Icon cards (business impact) ----------
def icon_cards(items):
    return '<ul class="cs-icards">' + ''.join(
        f'<li class="pm-panel cs-icard"><span class="cs-icard__ic" aria-hidden="true">{_l(ic)}</span><h4>{t}</h4><p>{d}</p></li>'
        for ic, t, d in items) + '</ul>'

# ---------- Callout (Design goal, Insight) ----------
def callout(label, text):
    return f'<aside class="pm-panel pm-panel--tonal cs-callout"><p class="cs-callout__label">{label}</p><p class="cs-callout__text">{text}</p></aside>'

# ---------- Wishlist → evidence → built ----------
COLS3 = ['Stakeholder wish', 'Interview evidence', 'What we built']
def roadmap(rows):
    arrow = f'<span class="cs-rm__arrow" aria-hidden="true">{_l("arrow-right")}</span>'
    head = ('<div class="cs-rm__row cs-rm__head" aria-hidden="true">'
            f'<span class="pm-badge">{COLS3[0]}</span><span></span><span class="pm-badge">{COLS3[1]}</span><span></span>'
            f'<span class="pm-badge pm-badge--accent">{COLS3[2]}</span></div>')
    body = ''
    for r in rows:
        cells = [f'<div class="pm-panel pm-panel--sm cs-rm__cell"><p class="cs-rm__col pm-meta-text">{COLS3[j]}</p>'
                 f'<p class="cs-rm__t">{r[j * 2]}</p><p class="cs-rm__d">{r[j * 2 + 1]}</p></div>' for j in range(3)]
        body += f'<li class="cs-rm__row">{cells[0]}{arrow}{cells[1]}{arrow}{cells[2]}</li>'
    return f'<div class="cs-rm">{head}<ol class="cs-rm__list" aria-label="Wishlist to roadmap">{body}</ol></div>'

# ---------- Design QA board ----------
PRI = {'P0': 'pm-badge--error', 'P1': 'pm-badge--warning', 'P2': 'pm-badge--info', 'P3': 'pm-badge--meta', 'P4': 'pm-badge--meta'}
LEG = [('P0', 'Blocks launch'), ('P1', 'Must fix'), ('P2', 'Should fix'), ('P3', 'Polish'), ('P4', 'Nice to have')]
def qa_board(cols, compact=False):
    """compact: a small summary (count + the top ticket per column), so QA supports the story without leading it."""
    if compact: cols = [(n, items[:1], len(items)) for n, items in cols]
    else: cols = [(n, items, len(items)) for n, items in cols]
    out = (f'<div class="cs-qa{" cs-qa--compact" if compact else ""}"><div class="cs-qa__head"><h4>Design QA</h4><span class="pm-badge pm-badge--meta">Illustrative</span></div>'
           '<div class="cs-qa__cols">')
    for name, items, total in cols:
        done = name == 'Done'
        out += (f'<section class="cs-qa__col" aria-label="{name}, {total} items"><h5>{name}<span class="pm-meta-text">{total}</span></h5><ul>'
                + ''.join(f'<li class="pm-panel pm-panel--sm cs-qa__tk{" is-done" if done else ""}"><span class="pm-badge pm-badge--sm {PRI[p]}">{p}</span>'
                          f'<p>{"<s>" if done else ""}{t}{"</s>" if done else ""}</p><small class="pm-meta-text">{area}</small></li>' for p, t, area in items)
                + '</ul>' + (f'<p class="pm-meta-text cs-qa__more">+{total - len(items)} more</p>' if total > len(items) else '') + '</section>')
    out += '</div><ul class="cs-qa__key" aria-label="Priority key">' + ''.join(
        f'<li><span class="pm-badge pm-badge--sm {PRI[k]}">{k}</span>{v}</li>' for k, v in LEG) + '</ul></div>'
    return out

# ---------- Placeholder for a component still to rebuild ----------
def todo(title, what):
    return (f'<figure class="pm-frame"><div class="pm-frame__stage"><div class="pm-media pm-media--16x9" role="img" aria-label="Component to come: {title}">'
            f'<div class="pm-media__fallback">{I["image"]}<span>Component to come: {title}</span><span>{what}</span></div></div></div></figure>')


PARTS_CSS = r"""
/* ===== Case-study parts (Mensio handoff, rebuilt on tokens) ===== */
.cs-note { margin: 0; }

/* Clip: the recording keeps its own aspect ratio inside the 16:10 well, so nothing at its edges is cropped */
.cs-clip { background: var(--color-bg-sunken); container-type: inline-size; }
.pm-media.cs-clip > .cs-clip__video { object-fit: contain; }
/* Captions: one line at a time on the clip's bottom edge, clear of the Pause button; inverse, like the system's Tooltip */
.cs-clip__cap { position: absolute; z-index: 1; left: 50%; bottom: var(--space-3); transform: translateX(-50%); width: max-content;
  max-width: calc(100% - 2 * var(--space-10)); margin: 0; padding: var(--space-1) var(--space-3); border-radius: var(--radius-sm);
  background: color-mix(in srgb, var(--color-bg-inverse) 90%, transparent); color: var(--color-text-inverse);
  font-size: var(--type-label); line-height: var(--line-label); text-align: center; text-wrap: balance; pointer-events: none; }
.cs-clip__cap:empty { display: none; }
@container (min-width: 480px) { .cs-clip__cap { font-size: var(--type-body-sm); line-height: var(--line-body-sm); } }
.pr-lb__slot .cs-cliplb { position: relative; display: block; width: fit-content; max-width: 100%; margin: 0 auto; }
.pr-lb__slot .cs-cliplb .cs-clip__cap { bottom: var(--space-16); padding: var(--space-2) var(--space-4); font-size: var(--type-body-md); line-height: var(--line-body-md); }
.cs-clip__toggle { position: absolute; left: var(--space-2); bottom: var(--space-2); }
.pr-lb__slot video { display: block; max-width: 100%; max-height: min(calc(100svh - 190px), 1100px); border-radius: var(--radius-sm); background: var(--color-bg-sunken); }

/* Before/after slider */
.cs-ba { display: grid; gap: var(--space-4); }
.cs-ba__head { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: var(--space-4); }
.cs-ba__side { display: grid; gap: var(--space-2); justify-items: start; align-content: start; }
.cs-ba__side--r { justify-items: end; text-align: right; }
.cs-ba__side p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.cs-ba__side .pm-btn[aria-pressed="true"] { background: var(--color-action-selected-bg); color: var(--color-action-selected-text); }
.cs-ba__frame { --pos: 50%; position: relative; overflow: hidden; aspect-ratio: var(--ar, 1440 / 1024); border-radius: var(--radius-lg); box-shadow: 0 0 0 1px var(--color-border-subtle), var(--shadow-sm); background: var(--color-bg-sunken); touch-action: pan-y; }
.cs-ba__img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: left top; user-select: none; -webkit-user-drag: none; }
.cs-ba__before { position: absolute; inset: 0; clip-path: inset(0 calc(100% - var(--pos)) 0 0); }
.cs-ba__line { position: absolute; top: 0; bottom: 0; left: var(--pos); width: 2px; margin-left: -1px; background: var(--color-bg-elevated); box-shadow: 0 0 0 1px var(--color-border-default); pointer-events: none; }
.cs-ba__knob { position: absolute; top: 50%; left: 50%; display: grid; place-items: center; width: 40px; height: 40px; transform: translate(-50%, -50%);
  border-radius: var(--radius-sm); background: var(--color-bg-elevated); color: var(--color-text-primary); box-shadow: 0 0 0 1px var(--color-border-default), var(--shadow-sm); }
.cs-ba__knob .pm-icon { width: 16px; height: 16px; }
.cs-ba__range { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: ew-resize; }
.cs-ba__frame:has(.cs-ba__range:focus-visible) .cs-ba__knob { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }

/* Request timeline: horizontal from a 560px container, a vertical list below */
.cs-tl { container: cs-tl / inline-size; display: grid; gap: var(--space-5); }
/* Stacked (TL;DR): Before, then After, each under its own label with its facts; a hairline between them */
.cs-tl--stacked { gap: var(--space-8); }
.cs-tl__part { display: grid; gap: var(--space-4); }
.cs-tl__part + .cs-tl__part { padding-top: var(--space-8); border-top: 1px solid var(--color-border-subtle); }
.cs-tl__k { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
/* Stacked is the TL;DR summary: just the drawing (labels on it), no step panel; the phone list drops its descriptions */
.cs-tl--stacked .cs-tla .cs-tl__sum, .cs-tl--stacked .cs-tl__detail, .cs-tl--stacked .cs-tl__list .cs-tl__d, .cs-tl--stacked .cs-tl__narrow .cs-tl__sum { display: none; }
.cs-tl--stacked .cs-tl__bar { margin-top: var(--space-1); }
.cs-tl--stacked .cs-tl__part + .cs-tl__part { padding-top: var(--space-6); }
.cs-tl--stacked { gap: var(--space-6); }
.cs-tl template { display: none; }
.cs-tl__head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-3) var(--space-4); }
/* Toggle and facts share a row only when both fit; each fact stays on one line */
.cs-tl__facts dd, .cs-tl__facts dt { white-space: nowrap; }
@container cs-tl (min-width: 760px) { .cs-tl__head { flex-wrap: nowrap; } }
@container cs-tl (min-width: 560px) { .cs-tl__head .cs-tl__facts { flex-wrap: nowrap; } .cs-tl__head .cs-tl__facts > div { padding: 0 var(--space-3); } .cs-tl__head .cs-tl__facts dd { font-size: var(--type-body-lg); line-height: var(--line-body-lg); } }
.cs-tl__seg .pm-tabs__tab[aria-pressed="true"] { background: var(--color-bg-elevated); box-shadow: var(--shadow-xs); color: var(--color-text-primary); }
.cs-tl__facts[hidden], [data-tl-before][hidden], .cs-tla[hidden] { display: none !important; }
/* After: the same band as Before, with Customer on the left; six steps play through once each time it's shown
   (a cobalt line grows step to step; reduced motion shows them all) */
.cs-tla { display: grid; gap: var(--space-4); }
.cs-tla__band { display: grid; grid-template-columns: 80px minmax(0, 1fr); align-items: center; padding: var(--space-6) var(--space-4) var(--space-6) var(--space-4); border-radius: 8px; background: var(--color-bg-surface); }
.cs-tla__lane { margin: 0; font-size: 13px; line-height: 1.3; color: var(--color-text-tertiary); }
.cs-tla__wrap { position: relative; }
.cs-tla__steps { position: relative; list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4) var(--space-2); grid-template-columns: repeat(3, minmax(0, 1fr)); }
.cs-tla__track { display: none; }
@container cs-tl (min-width: 560px) { .cs-tla__steps { grid-template-columns: repeat(6, minmax(0, 1fr)); }
  .cs-tla__track { display: block; position: absolute; left: calc(100% / 12); right: calc(100% / 12); top: 13px; height: 2px; background: var(--color-border-default); }
  .cs-tla__track i { display: block; height: 100%; width: calc(var(--p, 1) * 100%); background: var(--color-action-primary); } }
.cs-tla__steps li { position: relative; display: grid; justify-items: center; gap: var(--space-2); text-align: center; }
.cs-tla__n { background: var(--color-bg-elevated); color: var(--color-text-secondary); box-shadow: inset 0 0 0 1px var(--color-border-default), 0 0 0 4px var(--color-bg-surface); }
.cs-tla__steps li.is-on .cs-tla__n, .cs-tla.is-static .cs-tla__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 4px var(--color-bg-surface); }
@media (prefers-reduced-motion: no-preference) { .cs-tla__n { transition: background-color .3s ease, color .3s ease, transform .3s cubic-bezier(.22,1,.36,1); } .cs-tla__steps li.is-on .cs-tla__n { transform: scale(1.08); } .cs-tla__steps li.is-on.is-past .cs-tla__n { transform: none; } .cs-tla__track i { transition: width .3s linear; } }
.cs-tla__t { font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
/* Narrow: the Customer label on top, then the six steps as a numbered list (labels never break word by word) */
@container cs-tl (max-width: 559px) {
  .cs-tla__band { grid-template-columns: minmax(0, 1fr); gap: var(--space-4); padding: var(--space-4); }
  .cs-tla__steps { grid-template-columns: minmax(0, 1fr); gap: var(--space-3); }
  .cs-tla__steps li { grid-template-columns: 28px minmax(0, 1fr); justify-items: start; align-items: center; gap: var(--space-3); text-align: left; } }
.cs-tl__facts { margin: 0; display: flex; flex-wrap: wrap; justify-content: flex-end; gap: var(--space-2) 0; }
.cs-tl__facts > div { display: flex; align-items: baseline; gap: var(--space-1); padding: 0 var(--space-4); border-left: 1px solid var(--color-border-subtle); }
.cs-tl__facts > div:first-child { border-left: 0; }
.cs-tl__facts > div:last-child { padding-right: 0; }
.cs-tl__facts dd { margin: 0; font-size: var(--type-h4); line-height: var(--line-h4); font-weight: var(--weight-medium); color: var(--color-text-primary); font-variant-numeric: tabular-nums; }
.cs-tl__facts dt { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-tertiary); }
.cs-tl__wide { display: none; }
.cs-tl__stage { position: relative; }
.cs-tl__svg { display: block; width: 100%; height: auto; overflow: visible; }
.cs-tl__band { fill: var(--color-bg-surface); }
.cs-tl__lane { fill: var(--color-text-tertiary); font-family: var(--font-sans); font-size: 13px; }
.cs-tl__lbl { fill: var(--color-text-secondary); font-family: var(--font-sans); font-size: 13px; }
.cs-tl__lbl.is-on { fill: var(--color-text-primary); font-weight: var(--weight-medium); }
.cs-tl__seg { fill: none; stroke: var(--color-border-default); stroke-width: 2; }
.cs-tl__fill { fill: none; stroke: var(--color-action-primary); stroke-width: 2; stroke-dasharray: 1; stroke-dashoffset: 1; }
.cs-tl__loop { fill: none; stroke: var(--color-text-tertiary); stroke-width: 1.5; stroke-dasharray: 5 5; }
.cs-tl__arrowhead { stroke: var(--color-text-tertiary); }
.cs-tl__loop-t { fill: var(--color-text-secondary); font-family: var(--font-sans); font-size: 13px; }
.cs-tl__dot { position: absolute; width: 28px; height: 28px; transform: translate(-50%, -50%); display: grid; place-items: center; padding: 0; border: 0; border-radius: 50%;
  background: var(--color-bg-inverse); color: var(--color-text-inverse); font: var(--weight-medium) var(--type-label) / 1 var(--font-sans); font-variant-numeric: tabular-nums; cursor: pointer; box-shadow: 0 0 0 3px var(--color-bg-canvas); }
.cs-tl__dot.is-done, .cs-tl__dot[aria-pressed="true"] { background: var(--color-action-primary); color: var(--color-text-on-accent); }
.cs-tl__dn, .cs-tl__ck { grid-area: 1 / 1; } .cs-tl__ck { width: 14px; height: 14px; opacity: 0; }
.cs-tl__dot.is-done .cs-tl__dn { opacity: 0; } .cs-tl__dot.is-done .cs-tl__ck { opacity: 1; }
@media (prefers-reduced-motion: no-preference) { .cs-tl__dot, .cs-tl__dn, .cs-tl__ck { transition: background-color .35s ease, color .35s ease, opacity .25s ease; } }
.cs-tl__dot:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }
/* Hover and the current step: the dot grows (13 → 15 of the drawing, as on the older Mensio page) and the current one glows cobalt */
.cs-tl__dot[aria-pressed="true"] { transform: translate(-50%, -50%) scale(1.15); box-shadow: 0 0 0 3px var(--color-bg-canvas), 0 3px 8px color-mix(in srgb, var(--color-action-primary) 40%, transparent); }
@media (hover: hover) { .cs-tl__dot:hover { transform: translate(-50%, -50%) scale(1.15); } }
@media (prefers-reduced-motion: no-preference) { .cs-tl__dot { transition: transform .2s cubic-bezier(.22,1,.36,1), box-shadow .25s ease, background-color .35s ease, color .35s ease; } }
@media (pointer: coarse) { .cs-tl__dot::after { content: ""; position: absolute; inset: -8px; } }
.cs-tl__detail, .cs-tl__list li { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.cs-tl__detail { margin-top: var(--space-5); padding: var(--space-5); border-radius: var(--radius-md); background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); min-height: 7.5rem; }  /* white, like a default Panel */
.cs-tl__bar { display: flex; justify-content: flex-end; margin-top: var(--space-3); }
.cs-tl__bar .pm-btn[hidden] { display: none; }
.cs-tl__num { display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: var(--color-bg-inverse); color: var(--color-text-inverse); font: var(--weight-medium) var(--type-label) / 1 var(--font-sans); font-variant-numeric: tabular-nums; }
.cs-tl__num--lg { width: 40px; height: 40px; font-size: var(--type-body-md); }
.cs-tl__who { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-tl__t { margin: var(--space-1) 0 0; font-size: var(--type-body-lg); line-height: var(--line-body-lg); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.cs-tl__d { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.cs-tl__list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
.cs-tl__list .cs-tl__t { font-size: var(--type-body-md); line-height: var(--line-body-md); }
.cs-tl__sum strong { font-weight: var(--weight-medium); color: var(--color-text-primary); }
.cs-tl__sum { margin: 0; padding: var(--space-4); border-radius: var(--radius-md); background: var(--color-bg-surface); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.cs-tl__narrow { display: grid; gap: var(--space-5); }
@container cs-tl (min-width: 560px) { .cs-tl__wide { display: block; } .cs-tl__narrow { display: none; } }
@container cs-tl (max-width: 559px) { .cs-tl__facts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-2) var(--space-4); } .cs-tl__facts > div { padding: 0; border-left: 0; } }

/* Customer emails: stacked default Panels (subtle ring + shadow-xs, radius-md). Subject / To as a small label column,
   body text in primary, the signature tertiary. Questions are marked in annotation coral. The pull is Badges, each with
   an 8px square: metric = selected indicator (cobalt), date = error, grouping = warning, filter = success. */
.cs-mails { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); align-content: start; }
.cs-mail { display: grid; }
.cs-mail__meta { margin: 0; display: grid; gap: var(--space-1); padding: var(--space-4) var(--space-5); border-bottom: 1px solid var(--color-border-subtle); }
.cs-mail__meta > div { display: grid; grid-template-columns: 4.25rem minmax(0, 1fr); align-items: baseline; }
.cs-mail__meta dt { font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-mail__meta dd { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.cs-mail__meta > div:first-child dd { font-weight: var(--weight-medium); }
.cs-mail__msg { display: grid; gap: var(--space-3); padding: var(--space-4) var(--space-5) var(--space-5); }
.cs-mail__body { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); text-wrap: pretty; }
.cs-mail__body mark { padding: 0 2px; border-radius: 2px; background: color-mix(in srgb, var(--color-annotation) 14%, transparent); box-shadow: inset 0 -2px 0 var(--color-annotation);
  color: var(--color-text-primary); font-weight: var(--weight-medium); -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.cs-mail__sig { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-mail__chips { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: var(--space-2); }
.cs-mail__chip { --c: var(--color-state-success); max-width: 100%; gap: var(--space-2); }
.cs-mail__ct { min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.cs-mail__key { flex: none; width: 8px; height: 8px; border-radius: 2px; background: var(--c); }
.cs-mail__chip--m { --c: var(--color-selected-indicator); } .cs-mail__chip--d { --c: var(--color-state-error); } .cs-mail__chip--g { --c: var(--color-state-warning); }

/* Email well: the emails sit side by side at a 720px design width and are scaled (JS, [data-fit]) to fit the well */
.cs-mailwell { overflow: hidden; }
.cs-mailwell__fit { position: absolute; top: 0; left: 0; width: 720px; transform-origin: 0 0; }
.cs-mailwell__fit--one { width: 380px; }
.pr-lb__slot .cs-mailwell__fit--one { width: min(100%, 440px); }
.cs-mailwell .cs-mails, .pr-lb__slot .cs-mails { grid-template-columns: repeat(2, minmax(0, 1fr)); align-items: start; }
.cs-mailwell__fit--one .cs-mails, .pr-lb__slot .cs-mailwell__fit--one .cs-mails { grid-template-columns: minmax(0, 1fr); }
/* Wide: one email laid out horizontally, the message on the left and the pull (chips) on the right */
.cs-mailwell__fit--one.cs-mailwell__fit--wide { width: 640px; }
.pr-lb__slot .cs-mailwell__fit--one.cs-mailwell__fit--wide { width: min(100%, 720px); }
.cs-mailwell__fit--wide .cs-mail__msg { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr); column-gap: var(--space-6); align-content: start; }
.cs-mailwell__fit--wide .cs-mail__msg > * { grid-column: 1; }
.cs-mailwell__fit--wide .cs-mail__msg > .cs-mail__chips { grid-column: 2; grid-row: 1 / span 3; align-self: center; margin: 0; }
@media (max-width: 639px) { .cs-mailwell__fit--one.cs-mailwell__fit--wide { width: 380px; } .cs-mailwell__fit--wide .cs-mail__msg { grid-template-columns: minmax(0, 1fr); } .cs-mailwell__fit--wide .cs-mail__msg > .cs-mail__chips { grid-column: 1; grid-row: auto; margin: var(--space-3) 0; } }
@media (max-width: 520px) { .pr-lb__slot .cs-mailwell__fit--wide .cs-mail__msg { grid-template-columns: minmax(0, 1fr); } .pr-lb__slot .cs-mailwell__fit--wide .cs-mail__msg > .cs-mail__chips { grid-column: 1; grid-row: auto; } }
.cs-expand { position: absolute; z-index: 2; top: var(--space-2); right: var(--space-2); bottom: auto; }
/* In the Lightbox: full size, scrolls if taller than the screen; with one item there are no arrows or counter */
.pm-lightbox [hidden] { display: none !important; }
.pr-lb__slot .cs-mailwell__fit { position: static; width: min(100%, 880px); max-height: 100%; overflow: auto; transform: none !important; padding: var(--space-1); }

/* Icon cards */
.cs-icards { container-type: inline-size; list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
@container (min-width: 600px) { .cs-icards { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.cs-icard { padding: var(--space-5); display: grid; gap: var(--space-2); align-content: start; }
.cs-icard__ic { display: grid; place-items: center; width: 32px; height: 32px; margin-bottom: var(--space-2); border-radius: var(--radius-sm); background: var(--color-bg-surface); color: var(--color-text-primary); }
.cs-icard__ic .pm-icon { width: 16px; height: 16px; }
.cs-icard h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); }
.cs-icard p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }

/* Callout */
.cs-callout { padding: var(--space-5) var(--space-6); display: grid; gap: var(--space-1); }
.cs-callout__label { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-secondary); }
.cs-callout__text { margin: 0; font-size: var(--type-h4); line-height: var(--line-h4); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h4); color: var(--color-text-primary); text-wrap: balance; }

/* Wishlist → evidence → built: three columns with arrows from 640px; stacked cells with column labels below */
.cs-rm { container: cs-rm / inline-size; display: grid; gap: var(--space-3); }
.cs-rm__list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); }
.cs-rm__row { display: grid; gap: var(--space-2); grid-template-columns: minmax(0, 1fr); }
.cs-rm__head { display: none; }
.cs-rm__arrow { display: none; color: var(--color-text-tertiary); }
.cs-rm__arrow .pm-icon { width: 16px; height: 16px; }
.cs-rm__cell { padding: var(--space-4); display: grid; gap: var(--space-1); align-content: start; }
.cs-rm__col { margin: 0 0 var(--space-1); }
.cs-rm__t { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); }
.cs-rm__d { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.cs-rm__row > .cs-rm__cell:last-child { background: var(--color-action-selected-bg); box-shadow: none; }
.cs-rm__row > .cs-rm__cell:last-child .cs-rm__t { color: var(--color-action-selected-text); }
.cs-rm__list > .cs-rm__row { padding-bottom: var(--space-3); border-bottom: 1px solid var(--color-border-subtle); }
.cs-rm__list > .cs-rm__row:last-child { padding-bottom: 0; border-bottom: 0; }
@container cs-rm (min-width: 640px) {
  .cs-rm__row { grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr) auto minmax(0, 1fr); align-items: stretch; gap: var(--space-2); }
  .cs-rm__head { display: grid; justify-items: start; }
  .cs-rm__arrow { display: grid; place-items: center; }
  .cs-rm__col { display: none; }
  .cs-rm__list > .cs-rm__row { padding-bottom: 0; border-bottom: 0; }
}

/* Design QA board; --compact is a quiet summary: smaller type and padding, one ticket per column */
.cs-qa--compact { gap: var(--space-3); }
.cs-qa--compact .cs-qa__head h4 { font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
.cs-qa--compact .cs-qa__col { padding: var(--space-2); gap: var(--space-2); }
.cs-qa--compact .cs-qa__col h5 { font-size: var(--type-label); line-height: var(--line-label); }
.cs-qa--compact .cs-qa__tk { padding: var(--space-2); gap: var(--space-1); }
.cs-qa--compact .cs-qa__tk p { font-size: var(--type-label); line-height: var(--line-label); }
.cs-qa--compact .cs-qa__key { font-size: var(--type-label); line-height: var(--line-label); gap: var(--space-1) var(--space-3); }
.cs-qa__more { margin: 0; padding: 0 var(--space-1); }
.cs-qa { container: cs-qa / inline-size; display: grid; gap: var(--space-4); }
.cs-qa__head { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); }
.cs-qa__head h4 { margin: 0; font-size: var(--type-body-lg); line-height: var(--line-body-lg); font-weight: var(--weight-medium); }
.cs-qa__cols { display: grid; gap: var(--space-3); grid-template-columns: minmax(0, 1fr); }
@container cs-qa (min-width: 600px) { .cs-qa__cols { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.cs-qa__col { padding: var(--space-3); border-radius: var(--radius-md); background: var(--color-bg-surface); display: grid; gap: var(--space-3); align-content: start; }
.cs-qa__col h5 { margin: 0; display: flex; align-items: baseline; gap: var(--space-2); padding: var(--space-1) var(--space-1) 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); }
.cs-qa__col ul { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-2); }
.cs-qa__tk { padding: var(--space-3); display: grid; gap: var(--space-2); justify-items: start; }
.cs-qa__tk p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.cs-qa__tk.is-done p { color: var(--color-text-tertiary); }
.cs-qa__key { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: var(--space-2) var(--space-5); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.cs-qa__key li { display: inline-flex; align-items: center; gap: var(--space-2); }
"""

PARTS_JS = r"""
  // Looping clips: play only while in view and without reduced motion; the button pauses and resumes (WCAG 2.2.2)
  document.querySelectorAll('[data-autoplay]').forEach(function (v) {
    var btn = v.parentNode.querySelector('[data-video-toggle]'), ICON_PLAY = __PLAY__, ICON_PAUSE = __PAUSE__, held = reduce;
    function sync() { var p = v.paused; btn.innerHTML = p ? ICON_PLAY : ICON_PAUSE; btn.setAttribute('aria-label', p ? 'Play video' : 'Pause video'); }
    function play() { var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }
    btn.addEventListener('click', function () { held = !v.paused; if (v.paused) play(); else v.pause(); });
    v.addEventListener('play', sync); v.addEventListener('pause', sync); sync();
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { es.forEach(function (e) {
      if (e.isIntersecting) { if (!held) play(); } else if (!v.paused) v.pause(); }); }, { threshold: 0.4 }).observe(v);
    else if (!held) play();
  });

  // Clip captions: the line for the current time, from the video's data-caps (also used by the Lightbox copy)
  window.csCaps = function (v, el) {
    var caps = JSON.parse(v.dataset.caps || '[]'), cur = -1;
    function upd() { var t = v.currentTime, i = -1; caps.forEach(function (c, k) { if (t >= c[0]) i = k; });
      if (i !== cur) { cur = i; el.textContent = i < 0 ? '' : caps[i][1]; } }
    v.addEventListener('timeupdate', upd); v.addEventListener('seeked', upd); v.addEventListener('loadeddata', upd);
    if ('requestVideoFrameCallback' in v) { var tick = function () { upd(); v.requestVideoFrameCallback(tick); }; v.requestVideoFrameCallback(tick); }
    upd();
  };
  document.querySelectorAll('video[data-caps]').forEach(function (v) { var el = v.parentNode.querySelector('.cs-clip__cap'); if (el) window.csCaps(v, el); });

  // Scale-to-fit wells ([data-fit] = design width): content is laid out at that width, then scaled and centred to fit its box
  document.querySelectorAll('[data-fit]').forEach(function (f) {
    var box = f.parentNode, PAD = 16;
    function fit() { var w = box.clientWidth, h = box.clientHeight; if (!w) return; var W = f.offsetWidth || +f.dataset.fit, ch = f.offsetHeight, s = Math.min((w - 2 * PAD) / W, (h - 2 * PAD) / ch);
      f.style.transform = 'translate(' + (w - W * s) / 2 + 'px,' + (h - ch * s) / 2 + 'px) scale(' + s + ')'; }
    if ('ResizeObserver' in window) new ResizeObserver(fit).observe(box); else addEventListener('resize', fit);
    if (document.fonts) document.fonts.ready.then(fit); fit();
  });

  // Before/after slider
  document.querySelectorAll('[data-ba]').forEach(function (ba) {
    var frame = ba.querySelector('.cs-ba__frame'), range = ba.querySelector('.cs-ba__range'), btns = ba.querySelectorAll('[data-go]'), raf = null;
    function press(v) { btns.forEach(function (b) { b.setAttribute('aria-pressed', String(+b.dataset.go === +v)); }); }
    function set(v) { frame.style.setProperty('--pos', v + '%'); range.value = v; }
    function animate(to, dur) {
      cancelAnimationFrame(raf); var from = +range.value; press(to);  /* the chosen button responds at once, not when the slide ends */
      if (reduce) { set(to); return; }
      var t0 = performance.now(); dur = dur || 320;
      (function step(now) { var t = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - t, 3); set(from + (to - from) * e); if (t < 1) raf = requestAnimationFrame(step); })(t0);
    }
    range.addEventListener('input', function () { cancelAnimationFrame(raf); set(+range.value); press(+range.value); });
    // Before shows the old screen in full, After the new one; pressing the same button again returns to the split
    btns.forEach(function (b) { b.addEventListener('click', function () { animate(b.getAttribute('aria-pressed') === 'true' ? 50 : +b.dataset.go); }); });
    // A small nudge the first time it scrolls into view, so the divider reads as draggable
    if (!reduce && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); animate(58, 450); setTimeout(function () { animate(50, 450); }, 500); } }, { threshold: 0.6 });
      io.observe(frame);
    }
  });

  // Request timeline: plays through the steps on its own, like Procense's Fig. 1 (every 3.5s; not with reduced motion,
  // and only in the wide layout). The path fills toward the next step while one is shown; passed steps turn cobalt with a check.
  // Hover or focus a step to hold the tour there; a click stops it on that step. Pause/Play (WCAG 2.2.2); it rests off screen.
  // The detail panel is announced only after someone interacts, so the tour doesn't talk over the page.
  document.querySelectorAll('[data-tl]').forEach(function (tl) {
    var dots = [].slice.call(tl.querySelectorAll('.cs-tl__dot')), fills = [].slice.call(tl.querySelectorAll('.cs-tl__fill')), lbls = tl.querySelectorAll('.cs-tl__lbl');
    var steps = [].map.call(tl.querySelectorAll('template[data-step]'), function (t) { return t.innerHTML.split('|'); });
    var n = tl.querySelector('[data-n]'), who = tl.querySelector('[data-who]'), tt = tl.querySelector('[data-t]'), dd = tl.querySelector('[data-d]');
    var live = tl.querySelector('[data-tl-live]'), body = tl.querySelector('[data-tl-body]'), tog = tl.querySelector('[data-tl-toggle]'), wideEl = tl.querySelector('.cs-tl__wide');
    var N = steps.length, STEP = 3500, cur = -1, stopped = false, hold = false, offscreen = false, timer = null, creep = null;
    var PAUSE = __PAUSE__, PLAY = __PLAY__;
    function fill(k, to, ms) { var f = fills[k - 1]; if (!f) return; f.style.transition = reduce || !ms ? 'none' : 'stroke-dashoffset ' + ms + 'ms linear'; f.style.strokeDashoffset = to; }
    function show(i) {
      var changed = i !== cur; cur = i; clearTimeout(creep);
      dots.forEach(function (d, j) { d.setAttribute('aria-pressed', String(j === i)); d.classList.toggle('is-done', j < i); });
      fills.forEach(function (f, k) { fill(k + 1, k + 1 <= i ? 0 : 1, k + 1 === i && changed ? 450 : 0); });
      lbls.forEach(function (l) { l.classList.toggle('is-on', +l.dataset.lbl === i); });
      var s = steps[i]; n.textContent = i + 1; who.textContent = 'Step ' + (i + 1) + ' of ' + N + ' · ' + s[0]; tt.textContent = s[1]; dd.textContent = s[2];
      if (changed && !reduce && body.animate) [n, body].forEach(function (el, k) { el.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: k * 60, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }); });
    }
    var before = tl.querySelector('[data-tl-before]'), after = tl.querySelector('[data-tl-after]'), vbtns = [].slice.call(tl.querySelectorAll('[data-tl-view]'));
    var bf = tl.querySelector('[data-tl-before-facts]'), af = tl.querySelector('[data-tl-after-facts]');
    vbtns.forEach(function (b) { b.addEventListener('click', function () {
      var a = b.dataset.tlView === 'after'; vbtns.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      before.hidden = a; bf.hidden = a; after.hidden = !a; af.hidden = !a;
      if (a) playAfter();
      if (!reduce && (a ? after : before).animate) (a ? after : before).animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 380, easing: 'cubic-bezier(.22,1,.36,1)' });
      tick();
    }); });
    var aSteps = [].slice.call(after.querySelectorAll('.cs-tla__steps li')), aFill = after.querySelector('.cs-tla__track'), aT = [];
    function playAfter() {
      aT.forEach(clearTimeout); aT = [];
      if (reduce) { after.classList.add('is-static'); aFill.style.setProperty('--p', 1); return; }
      aSteps.forEach(function (li) { li.classList.remove('is-on', 'is-past'); }); aFill.style.setProperty('--p', 0);
      aSteps.forEach(function (li, k) { aT.push(setTimeout(function () {
        if (k) aSteps[k - 1].classList.add('is-past'); li.classList.add('is-on'); aFill.style.setProperty('--p', k / (aSteps.length - 1));
        if (k === aSteps.length - 1) aT.push(setTimeout(function () { li.classList.add('is-past'); }, 400));
      }, 250 + k * 380)); });
    }
    function wide() { return wideEl.offsetParent !== null; }
    function canRun() { return !reduce && !stopped && !hold && !offscreen && wide(); }
    function tick() {
      clearTimeout(timer); clearTimeout(creep);
      if (cur >= 0 && cur < N - 1) fill(cur + 1, 1, 0);  // pull back any part-filled segment
      if (!canRun()) return;
      if (cur < 0) show(0);
      if (cur < N - 1) creep = setTimeout(function () { if (canRun()) fill(cur + 1, 0, STEP - 500); }, 460);  // arrives as the next step opens
      timer = setTimeout(function () { if (canRun()) show((cur + 1) % N); tick(); }, STEP);
    }
    function syncBtn() { tog.setAttribute('aria-pressed', String(stopped)); tog.innerHTML = (stopped ? PLAY : PAUSE) + '<span>' + (stopped ? 'Play' : 'Pause') + '</span>'; }
    function interact() { live.setAttribute('aria-live', 'polite'); }
    dots.forEach(function (d, i) {
      d.addEventListener('mouseenter', function () { hold = true; show(i); tick(); });
      d.addEventListener('focus', function () { hold = true; interact(); show(i); tick(); });
      d.addEventListener('click', function () { stopped = true; interact(); show(i); syncBtn(); tick(); });
      d.addEventListener('keydown', function (e) {
        var k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!k) return;
        e.preventDefault(); dots[(i + k + N) % N].focus();
      });
    });
    tl.querySelector('.cs-tl__stage').addEventListener('mouseleave', function () { hold = false; tick(); });
    tl.addEventListener('focusout', function (e) { if (!tl.contains(e.relatedTarget)) { hold = false; tick(); } });
    tog.addEventListener('click', function () { stopped = !stopped; interact(); syncBtn(); tick(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { offscreen = !es[0].isIntersecting; tick(); }).observe(tl);
    window.addEventListener('resize', tick);
    document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener('click', function () { setTimeout(tick, 0); }); });
    if (tl.hasAttribute('data-tl-stacked') && 'IntersectionObserver' in window) new IntersectionObserver(function (es) { if (es[0].isIntersecting) playAfter(); }, { threshold: 0.6 }).observe(after);
    else if (tl.hasAttribute('data-tl-stacked')) playAfter();
    if (!reduce) tog.hidden = false;
    syncBtn(); tick();
  });
"""
PARTS_JS = PARTS_JS.replace('__PLAY__', repr(I['play'])).replace('__PAUSE__', repr(I['pause']))

# Annotated screens (Procense, OmniSynkAI): an outline on the screen and its note light up together and the rest fade.
# Root: data-pair. Notes and outlines carry the same data-i; each note's title is a button, so the keyboard can reach it.
PAIR_JS = r"""
  document.querySelectorAll('[data-pair]').forEach(function (root) {
    var els = [].slice.call(root.querySelectorAll('[data-i]')), hover = null, focus = null, pin = null;
    function draw() {
      var i = hover !== null ? hover : focus !== null ? focus : pin;
      root.classList.toggle('is-pointing', i !== null);
      els.forEach(function (el) { el.classList.toggle('is-on', el.getAttribute('data-i') === i); });
      root.dispatchEvent(new CustomEvent('pairchange'));
    }
    els.forEach(function (el) {
      var i = el.getAttribute('data-i');
      el.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') { hover = i; draw(); } });
      el.addEventListener('pointerleave', function () { hover = null; draw(); });
      el.addEventListener('focusin', function (e) { if (e.target.matches(':focus-visible')) { focus = i; draw(); } });
      el.addEventListener('focusout', function () { focus = null; draw(); });
      el.addEventListener('pointerup', function (e) { if (e.pointerType === 'touch') { pin = pin === i ? null : i; draw(); } });  // touch: tap to keep a pair lit, tap again or elsewhere to clear
      el.addEventListener('pointercancel', function () { hover = null; draw(); });
    });
    document.addEventListener('pointerdown', function (e) { if (pin !== null && !e.target.closest('[data-i]')) { pin = null; draw(); } });
  });
"""

# Spotlight on annotated screens (Procense's tablets, OmniSynkAI's crops), on a [data-pair][data-spot] root; needs PAIR_JS.
# One dim layer per screen with a hole over each lit shape. It sits above both the fixed chrome and the scroll area (a shadow
# on the area itself would be clipped by the scroll box), and follows the content as it scrolls. On tablets the numbers move into their
# own layer on top, so the scroll box can't clip them either; one hides when its area scrolls out of view.
SPOT_JS = r"""
  document.querySelectorAll('[data-spot] :is(.ts__screen, .om-ask__crop)').forEach(function (scr, n) {
    var fig = scr.closest('[data-spot]'), tab = scr.classList.contains('ts__screen'), box = tab ? scr : scr.parentNode;
    var NS = 'http://www.w3.org/2000/svg', id = 'pr-spot-' + n;
    function el(name, at, to) { var e = document.createElementNS(NS, name); Object.keys(at).forEach(function (k) { e.setAttribute(k, at[k]); }); to.appendChild(e); return e; }
    var svg = el('svg', { 'class': 'pr-spot', 'aria-hidden': 'true' }, scr), mask = el('mask', { id: id }, svg);
    el('rect', { width: '100%', height: '100%', fill: '#fff' }, mask);
    var holes = el('g', { fill: '#000' }, mask);
    el('rect', { width: '100%', height: '100%', fill: '#0B1220', 'fill-opacity': '.5', mask: 'url(#' + id + ')' }, svg);
    var dots = [].map.call(tab ? scr.querySelectorAll('.pr-box > .pr-mk--n') : [], function (d) { var b = d.parentNode; scr.appendChild(d); return [d, b]; });
    function frame(b) {  // where a box is inside the screen, and the part of the screen it can show in; z undoes the scroll-in animation's scale
      var o = scr.getBoundingClientRect(), z = scr.offsetWidth / o.width;
      return [b, b.closest('.ts__scroll') || scr].map(function (x) { var r = x.getBoundingClientRect();
        return { l: (r.left - o.left) * z, t: (r.top - o.top) * z, r: (r.right - o.left) * z, b: (r.bottom - o.top) * z }; });
    }
    function place() {
      dots.forEach(function (p) {
        var f = frame(p[1]), a = f[0], v = f[1], s = p[0].offsetWidth, at = p[0].getAttribute('data-at').charAt(0), up = / up/.test(p[0].getAttribute('data-at')) ? scr.offsetWidth * .024 : 0, g = s / 4;
        var x = at === 'l' ? a.l - s - g : at === 'e' ? a.r + g : (a.l + a.r - s) / 2, y = at === 't' ? a.t - s - g : (a.t + a.b - s) / 2 - up;
        p[0].style.left = Math.max(2, Math.min(x, scr.offsetWidth - s - 2)) + 'px'; p[0].style.top = y + 'px';
        p[0].style.visibility = y + s / 2 < v.t || y + s / 2 > v.b ? 'hidden' : '';
      });
    }
    function draw() {
      place();
      if (!fig.classList.contains('is-pointing')) return;  // keep the last holes while the layer fades out
      holes.textContent = '';
      box.querySelectorAll('.is-on > .pr-lit').forEach(function (b) {
        var f = frame(b), a = f[0], v = f[1], t = Math.max(a.t, v.t), B = Math.min(a.b, v.b);
        if (B > t) el('rect', { x: a.l, y: t, width: a.r - a.l, height: B - t, rx: b.getAttribute('data-r') / (b.getAttribute('data-w') || 1536) * scr.offsetWidth }, holes);
      });
    }
    fig.addEventListener('pairchange', draw);
    scr.addEventListener('scroll', draw, true);
    if (window.ResizeObserver) new ResizeObserver(draw).observe(scr); else window.addEventListener('resize', draw);
    place();
  });
"""
SPOT_CSS = """
/* Spotlight: numbers only at rest; pointing at a note or its area dims the rest of the screen (SPOT_JS) */
.pr-lit { position: absolute; pointer-events: none; }
.pr-spot { position: absolute; inset: 0; z-index: 5; width: 100%; height: 100%; pointer-events: none; opacity: 0; transition: opacity .25s ease; }
[data-spot].is-pointing .pr-spot { opacity: 1; }
@media (prefers-reduced-motion: reduce) { .pr-spot { transition: none; } }
"""

# The earlier numbered-badge pattern (a badge lifts its card). Only the hidden TL;DR figures on Mensio and OmniSynkAI and Mensio's
# annotated figures still use it.
BADGE_CSS = """
/* Annotation badges: the system's annotation coral with a white number, so they stand apart from the screens' blue and black
   without reading as an error. Same in both themes. On the screens a soft shadow lifts them off the UI.
   Hover/focus: larger, with a paper ring, and its card gets a coral stroke and lifts. Hovering a card strokes it and gives its badge the same hover state. */
.pr-mk { display: grid; place-items: center; width: 24px; height: 24px; padding: 0; border: 0; border-radius: 50%;
  background: var(--color-annotation); color: var(--color-text-on-annotation);
  font: var(--weight-medium) 12px / 1 var(--font-sans); font-variant-numeric: tabular-nums; }
.pr-mk--btn { position: absolute; transform: translate(-50%, -50%); cursor: default; box-shadow: 0 1px 3px rgb(11 18 32 / 28%); }
@media (pointer: coarse) { .pr-mk--btn::after { content: ""; position: absolute; inset: -10px; border-radius: 50%; } }
.pr-mk--btn:focus-visible, .pr-mk--btn.is-hover, .pr-mk--btn.is-flash { transform: translate(-50%, -50%) scale(1.25); box-shadow: 0 0 0 2px var(--paper), 0 2px 6px rgb(11 18 32 / 30%); }
@media (hover: hover) { .pr-mk--btn:hover { transform: translate(-50%, -50%) scale(1.25); box-shadow: 0 0 0 2px var(--paper), 0 2px 6px rgb(11 18 32 / 30%); } }
.pr-mk--btn:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 3px; }
.pr-notes { list-style: none; margin: 0 0 var(--space-5); padding: 0; display: grid; gap: var(--space-3); grid-template-columns: minmax(0, 1fr); }
@container pr-sfig (min-width: 600px) { .pr-notes { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.pr-note-card.pm-card--outlined, .pr-note-card.pm-card--outlined:hover { flex-direction: row; align-items: flex-start; gap: var(--space-3); padding: var(--space-4); cursor: default;
  box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }
/* .pr-sfig raises these above the later .pr-card rule, which pins a resting shadow on :hover for the feature cards */
.pr-sfig .pr-note-card.pm-card--outlined.is-hover { box-shadow: inset 0 0 0 2px var(--color-annotation), var(--shadow-sm); }
@media (hover: hover) { .pr-sfig .pr-note-card.pm-card--outlined:hover { box-shadow: inset 0 0 0 2px var(--color-annotation), var(--shadow-sm); } }
.pr-sfig .pr-note-card.pm-card--outlined.is-on, .pr-sfig .pr-note-card.pm-card--outlined.is-on:hover, .pr-sfig .pr-note-card.pm-card--outlined.is-on.is-hover { box-shadow: inset 0 0 0 2px var(--color-annotation), var(--shadow-md); }
.pr-note-card .pr-mk--key { flex: none; margin-top: 0; }
/* The card's title is a button that shows its badge on the screen; its hit area covers the whole card */
.pr-sfig .pr-note-card.pm-card--outlined { position: relative; cursor: pointer; }
.pr-note-card__btn { all: unset; cursor: pointer; }
.pr-note-card__btn::after { content: ""; position: absolute; inset: 0; border-radius: inherit; }
.pr-note-card__btn:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 2px; border-radius: var(--radius-sm); }
@supports selector(:has(*)) {
  .pr-note-card__btn:focus-visible { outline: none; }
  .pr-note-card:has(.pr-note-card__btn:focus-visible) { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 2px; }
}
@media (prefers-reduced-motion: no-preference) { .pr-mk--btn.is-flash { animation: pr-flash .8s ease-out 2; } }
@keyframes pr-flash { 0% { box-shadow: 0 0 0 2px var(--paper), 0 0 0 2px var(--color-annotation); } 100% { box-shadow: 0 0 0 2px var(--paper), 0 0 0 12px transparent; } }
.pr-note-card .pm-card__title, .pr-note-card .pm-card__summary { padding-inline: 0; }
.pr-note-card .pm-card__title { font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
@media (prefers-reduced-motion: no-preference) {
  .pr-mk { transition: transform .2s cubic-bezier(.22,1,.36,1), box-shadow .2s ease; }
  .pr-note-card { transition: transform .25s cubic-bezier(.22,1,.36,1), box-shadow .25s ease; }
  .pr-note-card.is-on { transform: translateY(-8px) scale(1.03); }
}

"""
BADGE_JS = r"""
  // Final-screen annotations: hovering or focusing a badge lifts its card and gives it a coral stroke ; hovering a card strokes it and lifts its badge
  document.querySelectorAll('[data-ann-fig]').forEach(function (fig) {
    var btns = [].slice.call(fig.querySelectorAll('[data-ann]')), cards = [].slice.call(fig.querySelectorAll('[data-ann-card]'));
    btns.forEach(function (b, i) {
      function on() { cards[i].classList.add('is-on'); } function off() { cards[i].classList.remove('is-on'); }
      b.addEventListener('mouseenter', on); b.addEventListener('mouseleave', off);
      b.addEventListener('focus', on); b.addEventListener('blur', off);
    });
    cards.forEach(function (c, i) {
      c.addEventListener('mouseenter', function () { c.classList.add('is-hover'); btns[i].classList.add('is-hover'); });
      c.addEventListener('mouseleave', function () { c.classList.remove('is-hover'); btns[i].classList.remove('is-hover'); });
      var jb = c.querySelector('[data-ann-jump]'), t;
      jb.addEventListener('focus', function () { btns[i].classList.add('is-hover'); });
      jb.addEventListener('blur', function () { btns[i].classList.remove('is-hover'); });
      // Click: bring the badge into view in its screen (it may be scrolled away), then flash it
      jb.addEventListener('click', function () {
        window.TabletScreen.reveal(btns[i]);
        btns[i].classList.remove('is-flash'); void btns[i].offsetWidth; btns[i].classList.add('is-flash');
        clearTimeout(t); t = setTimeout(function () { btns[i].classList.remove('is-flash'); }, 1600);
      });
    });
  });

"""
