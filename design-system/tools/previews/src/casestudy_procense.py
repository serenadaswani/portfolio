"""Procense Digital Forms application case study, on the same structure as the revised Mensio case study (casestudy.render).
Content: Serena's Framer case study (project-detail-procense-digital-forms-application, read 2026-11-16), rewritten in
this site's voice. Media: Serena's Figma screens as scrollable TabletScreens (tablet_screen.py, procense/screens.json),
her sketches, and diagrams drawn in HTML with design-system tokens (Fig. 1, the paper form in Fig. 2, the solution
thumbnails). Mockup annotations use the annotation coral.
Run: python3 design-system/tools/previews/src/casestudy_procense.py  ->  procense/index.html
"""
import casestudy as C
from casestudy import I, S, section, lede, panel, points, stats
from lib import _l
import cs_parts
from cs_parts import before_after
import tablet_screen as TS
import procense_hero as PH

def _between(text, start, end):
    a = text.index(start); return text[a:text.index(end, a + len(start))]
# The slider's CSS and JS come straight from the shared parts, so it stays the design-system version
BA_CSS = _between(cs_parts.PARTS_CSS, '/* Before/after slider */', '/* Request timeline')
BA_JS = _between(cs_parts.PARTS_JS, '  // Before/after slider', '  // Request timeline')

# ---------- media: paper form (before) ----------
PAIN = [  # from Serena's Framer case study
    ('Critical checks didn’t stand out', 'Only red, bold text marked a must-pass test, which is easy to miss when you’re working fast.', 3.4, 35.0),
    ('The same fields, over and over', 'Every row asked for the date and time again: slow to fill in, and an easy place to slip up.', 3.4, 56.0)]
def paper_form():
    head = ['Date', 'Time', 'Test', 'Spec', 'Result', 'Initials']
    rows = [('pH', '6.5 – 7.5'), ('Viscosity (cP)', '1,200 – 1,500'), ('Specific gravity', '1.02 – 1.06'), ('Appearance', 'Clear, no particulates'),
            ('Moisture (%)', '≤ 0.5'), ('Odor', 'Characteristic')]
    tr = ''.join(f'<tr><td>__/__/__</td><td>__:__</td><td{" class=crit" if i in (0, 2) else ""}>{t}</td><td>{sp}</td><td></td><td></td></tr>' for i, (t, sp) in enumerate(rows))
    pins = ''.join(f'<button type="button" class="pr-pin" style="left:{x}%;top:{y}%" data-pain="{n}" aria-pressed="false" aria-label="Pain point {n + 1}: {t}">{n + 1}</button>'
                   for n, (t, d, x, y) in enumerate(PAIN))
    notes = ''.join(f'<template data-pain-note="{n}">{t}|{d}</template>' for n, (t, d, x, y) in enumerate(PAIN))
    return ('<div class="pr-pain" data-pains>'
            '<div class="pr-paper" data-active="">'
            '<div aria-hidden="true"><p class="pr-paper__t">QC BATCH PERFORMANCE</p>'
            '<p class="pr-paper__m">Batch No. ________ &nbsp; MO No. ________ &nbsp; Product ______________</p>'
            '<table><colgroup><col style="width:15%"><col style="width:11%"><col style="width:23%"><col style="width:23%"><col style="width:14%"><col style="width:14%"></colgroup><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + f'</tr></thead><tbody>{tr}</tbody></table>'
            '<p class="pr-paper__m">Reviewed by ____________ &nbsp; Date __/__/__ &nbsp; Signature ____________</p>'
            f'</div>{pins}</div>{notes}'
            '<div class="pr-note pm-panel" aria-live="polite"><p class="pr-note__t" data-note-t>Two pain points</p><p class="pr-note__d" data-note-d>Hover over or tap a number on the form to see what slowed operators down.</p></div>'
            '</div>')

# Small thumbnails for the solution cards: close-ups of the reconstructed tablet UI (project art)
THUMBS = {
    # A complete three-step wizard: each step goes active, then done, and the line fills between them
    'flow': ('<div class="pr-th pr-th--flow">'
             + '<i class="pr-l pr-l1"><u></u></i><i class="pr-l pr-l2"><u></u></i>'
             + ''.join(f'<span class="pr-c pr-c{n}"><em>{n}</em><strong>{_l("check")}</strong></span>' for n in (1, 2, 3))
             + '<b class="pr-t1">Batch info</b><b class="pr-t2">Steps</b><b class="pr-t3">Quality tests</b></div>'),
    # Values appear on their own: date and time from line tracking, the operator from their login (names and values match the final screens)
    'auto': ('<div class="pr-th pr-th--auto">'
             '<div class="pr-af"><span class="pr-lbl">Date</span><div class="pr-th__f"><span class="pr-v pr-v1">04/02/2024</span></div></div>'
             '<div class="pr-af"><span class="pr-lbl">Time</span><div class="pr-th__f"><span class="pr-v pr-v2">14:36</span></div></div>'
             '<div class="pr-af pr-af--w"><span class="pr-lbl">Operator</span><div class="pr-th__f"><span class="pr-v pr-v3">J. Fischer</span><em class="pr-v pr-v3">Auto</em></div></div>'
             '</div>'),
    # The SOP's requirements get ticked off one by one
    'sop': ('<div class="pr-th pr-th--sop"><p>SOP 3.2 · Charge the reactor</p>'
            '<span class="pr-ck pr-k1"><i></i>Vessel clean and dry</span>'
            '<span class="pr-ck pr-k2"><i></i>Water added, mixing</span>'
            '<span class="pr-ck pr-k3"><i></i><b>Kept below 40 °C</b></span></div>'),
}

def feature_cards(rows, cols=3):
    """Solution features as design-system cards (Card --outlined), lifted so they stand out. rows: (icon or '', title, text)."""
    anim = any(ic for ic, t, d in rows)
    return (f'<div class="pr-cards-wrap"{" data-anim" if anim else ""}><ul class="pr-cards pr-cards--{cols}">' + ''.join(
        f'<li><article class="pm-card pm-card--outlined pr-card">'
        + (f'<div class="pr-card__thumb" aria-hidden="true">{THUMBS[ic]}</div>' if ic else '')
        + f'<h4 class="pm-card__title">{t}</h4><p class="pm-card__summary">{d}</p></article></li>' for ic, t, d in rows) + '</ul>'
        + (f'<button type="button" class="pm-btn pm-btn--ghost pm-btn--xs pr-anim-btn" aria-pressed="false" data-anim-toggle>{I["pause"]}<span>Pause</span></button>' if anim else '')
        + '</div>')

def items(rows, grid=False):
    """Title + description list, no numbering (Serena, 2026-11-16)."""
    return (f'<ul class="cs-points cs-points--plain{" cs-points--grid" if grid else ""}">'
            + ''.join(f'<li><div><h4>{t}</h4><p>{d}</p></div></li>' for t, d in rows) + '</ul>')

# Interview insights. DRAFT: written to fill out the section (Serena asked for illustrative insights, 2026-11-16);
# replace with real interview notes before publishing. Each one links to the design goal it shaped.
# Interview insights (DRAFT, written at Serena's request; replace with real notes) and the goal each one set.
INSIGHT_GOALS = [  # insight title, insight, goal title, goal
    ('Forms get filled in mid-task', 'Operators record values while weighing, mixing and sampling, often in gloves.',
     'Fewer taps', 'Every tap removed is one less chance to make a mistake.'),
    ('Values get written again and again', 'Date, time and initials on every row; most errors were copying slips.',
     'Built-in guardrails', 'Fields fill themselves in where they can, and the same parts autopopulate across forms.'),
    ('The platform already knows the batch', 'Batch numbers, products and operators live in Procense, yet were copied by hand.',
     'Leverage existing integrations', 'Forms pull batch numbers, products and operators straight from Procense.'),
    ('Every record has to survive an audit', 'Auditors check critical limits and sign-offs first. Every value needs a who and a when.',
     'Speed without skipping checks', 'The forms make each batch faster while keeping every check auditors rely on.'),
]
def insight_goals():
    """One graphic: each interview insight on the left, the design goal it set on the right."""
    arrow = f'<span class="pr-ig__arrow" aria-hidden="true">{_l("arrow-right")}</span>'
    rows = ''.join(
        f'<li class="pr-ig__row"><div class="pr-ig__in pm-panel pm-panel--tonal"><p class="pr-ig__k">What I learned</p><h4>{it}</h4><p>{idesc}</p></div>{arrow}'
        f'<div class="pm-card pm-card--outlined pr-ig__goal"><p class="pr-ig__k">Design goal</p><h4 class="pm-card__title">{gt}</h4><p class="pm-card__summary">{gd}</p></div></li>'
        for it, idesc, gt, gd in INSIGHT_GOALS)
    return (f'<figure class="pr-ig"><div class="pr-ig__head" aria-hidden="true"><span>What I learned</span><span></span><span>Design goal</span></div>'
            f'<ol class="pr-ig__list">{rows}</ol>'
            '</figure>')

# The paper batch workflow, with the points where errors creep in (Serena, 2026-11-16).
FLOW = [  # title, who, what happens, error risk
    ('Weigh ingredients', 'Operator', 'Weighs each ingredient and writes the actual amount next to the target.', 'Misread scales and transposed digits'),
    ('Follow the steps', 'Operator', 'Works through the instructions in a separate binder, initialing each step.', 'Skipped or out-of-order steps'),
    ('Record conditions', 'Operator', 'Writes down temperatures, times and mixing speeds as the batch runs.', 'Out-of-range values go unnoticed'),
    ('Run quality tests', 'Operator', 'Tests samples and copies each result onto the quality form.', 'Results copied wrong or left blank'),
    ('Hand off the forms', 'Operator to reviewers', 'Carries the signed paper forms to the reviewers.', 'Lost pages and missing signatures'),
    ('Review and approve', 'Reviewers', 'Checks every entry by hand and sends mistakes back to the floor.', 'Corrections restart the loop and delay release'),
]
def flow():
    """Fig. 1: plays through the six steps on its own; any step can be picked. The note shows the step on the left
    and its risk, in a filled and outlined box, on the right. Phones get a list with every step's details."""
    kind = lambda i: 'Delay risk' if i == len(FLOW) - 1 else 'Error risk'
    risk = lambda label, text, attrs='': (f'<div class="pr-flow__risk"{attrs}><span class="pr-flow__rl">{S["warning"]}<span data-fn-rl>{label}</span></span>'
                                          f'<span class="pr-flow__rt" data-fn-rt>{text}</span></div>')
    steps = ''.join(
        f'<li class="pr-flow__s"><button type="button" class="pr-flow__b" data-step="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<span class="pr-flow__n" aria-hidden="true"><em>{i + 1}</em><strong>{_l("check")}</strong></span><span class="pr-flow__t">{t}</span></button>'
        f'<div class="pr-flow__d"><p class="pm-meta-text">{who}</p><p>{d}</p>{risk(kind(i), r)}</div></li>'
        for i, (t, who, d, r) in enumerate(FLOW))
    notes = ''.join(f'<template data-step-note="{i}">{t}|{who}|{d}|{r}|{kind(i)}</template>' for i, (t, who, d, r) in enumerate(FLOW))
    t0, who0, d0, r0 = FLOW[0]
    return ('<div class="pr-flow" data-flow>'
            f'<ol class="pr-flow__list" aria-label="A paper batch, step by step"><span class="pr-flow__prog" aria-hidden="true"></span>{steps}</ol>{notes}'
            '<div class="pr-flow__note" aria-live="off" data-fn-live>'
            f'<div class="pr-flow__txt"><p class="pm-meta-text" data-fn-w>Step 1 of {len(FLOW)} · {who0}</p><p class="pr-note__t" data-fn-t>{t0}</p><p class="pr-note__d" data-fn-d>{d0}</p></div>'
            f'{risk(kind(0), r0, " data-fn-r")}</div>'
            f'<div class="pr-flow__bar"><button type="button" class="pm-btn pm-btn--ghost pm-btn--xs" aria-pressed="false" data-flow-toggle>{I["pause"]}<span>Pause</span></button></div>'
            '</div>')

def expand(label):
    """ImageFrame's expand control, moved to the well's top-right corner; opens the shared Lightbox."""
    return f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand pr-expand" data-lb-open aria-label="View larger: {label}">{I["expand"]}</button>'

def lightbox():
    """One Lightbox (design-system component, dark-scoped) for every expandable figure, in page order."""
    return ('<dialog class="pm-lightbox" data-theme="dark" data-lb aria-labelledby="lb-cap">'
            f'<div class="pm-lightbox__bar"><span class="pm-lightbox__count" aria-live="polite"><span data-lb-n>1</span> of <span data-lb-total>1</span></span>'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon" data-lb-close aria-label="Close">{I["close"]}</button></div>'
            f'<div class="pm-lightbox__stage"><button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-lightbox__prev" data-lb-prev aria-label="Previous image">{I["prev"]}</button>'
            '<figure class="pm-lightbox__figure pr-lb__figure"><div class="pr-lb__slot" data-lb-slot></div></figure>'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-lightbox__next" data-lb-next aria-label="Next image">{I["next"]}</button></div>'
            '<div class="pm-lightbox__footer"><p class="pm-lightbox__caption" id="lb-cap" data-lb-cap></p>'
            f'<div class="pm-lightbox__mobile-nav"><button type="button" class="pm-btn pm-btn--on-image pm-btn--sm" data-lb-prev>{I["prev"]}Previous</button>'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--sm" data-lb-next>Next{I["next"]}</button></div></div></dialog>')

# The final screens: Serena's revised tablet designs from Figma (landscape, 1024x768 at 1.5x), in a tablet frame.
# Numbered badges point at the design patterns described in the cards under each screen.
SCREENS = [  # screen id in procense/screens.json, caption, [(x%, y% of the base image, pattern, description[, 'content'])]
# Add 'content' as a 5th item to give x, y as % of the scroll-content image instead (for things below the first view).
    ('landscape-forms-dashboard',
     'The forms dashboard, where every batch starts.',
     [(30.8, 26.7, 'Status at a glance', 'Counts show what’s ready, running and done.'),
      (43.5, 49.4, 'Find any form fast', 'Search, filter, sort or group by product.'),
      (65.4, 60.2, 'Grouped by stage', 'Forms sit under their stage, from ready to completed.')]),
    ('landscape-batch-information',
     'Batch information, the first of four steps.',
     [(83.0, 46.3, 'Four clear steps', 'The stepper shows where the batch is at a glance.'),
      (76.4, 14.0, 'Start to unlock', 'Fields open once the batch timer is running.'),
      (81.6, 70.2, 'Required, marked', 'An asterisk flags what’s needed before Next.')]),
    ('landscape-special-precautions',
     'Special precautions, reviewed before any step starts.',
     [(40.2, 70.0, 'Grouped by risk', 'Safety, special and critical items each get a section.'),
      (61.4, 92.9, 'One check for all', 'Replaces an initial for every safety measure.', 'content'),
      (73.2, 94.8, 'Save at any point', 'Operators can go back or save a draft any time.')]),
    ('landscape-sop-step',
     'A manufacturing step, one instruction at a time.',
     [(37.4, 56.4, 'One step at a time', 'Each step shows its status; the full list is a tap away.'),
      (73.2, 73.1, 'Instruction first', 'The instruction sits in bold above its inputs.'),
      (82.6, 23.7, 'Details on demand', 'Show details opens batch info only when needed.')]),
    ('landscape-all-steps-drawer',
     'All steps, the full procedure in a drawer over the current step.',
     [(75.6, 14.9, 'Progress at a glance', 'Steps done and the percent complete sit up top.'),
      (69.0, 31.1, 'The whole procedure', 'Steps grouped by phase, with who signed each one.'),
      (80.1, 91.7, 'Jump to any step', 'Open any step, or return to the current one.')]),
    ('landscape-qc-tests',
     'Quality tests, the last step before review.',
     [(78.3, 58.3, 'Samples as needed', 'Extra samples are one tap away.'),
      (81.2, 70.2, 'Date and time, filled in', 'Set by integrations and live time tracking.'),
      (98.4, 91.2, 'Straight to review', 'The last step sends the batch for review.')]),
]
PORTRAIT = ['portrait-batch-information', 'portrait-sop-step', 'portrait-all-steps-drawer', 'portrait-qc-tests']  # ids in procense/screens.json

def portrait(n):
    """The four key screens on a portrait tablet, two by two (stacked on phones). Each opens in the lightbox."""
    tabs = ''.join(f'<button type="button" class="pm-tabs__tab" aria-pressed="{"true" if i == 0 else "false"}" data-ptab="{i}">{TS.screen(sid)["label"]}</button>'
                   for i, sid in enumerate(PORTRAIT))
    cells = ''.join(f'<div class="pr-pt" data-ptab-p="{i}" data-lb-item data-lb-caption="Fig. {n:02d}. {TS.screen(sid)["label"]} on a portrait tablet."{"" if i == 0 else " hidden"}>'
                    + TS.render(sid, frame=True)
                    + expand(f'{TS.screen(sid)["label"]}, portrait') + '</div>' for i, sid in enumerate(PORTRAIT))
    return ('<figure class="pm-frame"><div class="pm-frame__stage pr-stage pr-pts" data-ptabs>'
            '<div class="pm-tabs pm-tabs--segmented pr-ptabs"><div class="pm-tabs__list" role="group" aria-label="Portrait screen">' + tabs + '</div></div>'
            f'{cells}</div>'
            f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n:02d}</span>'
            '<span>The same flow on a portrait tablet. Navigation moves behind a menu, the stepper names only the current step, the All steps drawer widens to fill the screen, and fields reflow into fewer columns.</span></figcaption></figure>')

def web_vs_tablet(n):
    """Before/after slider from the design-system parts (cs_parts.before_after): the web form vs the tablet form."""
    ba = before_after('assets/web-batch-info.webp',
                      'Batch information on the web: a wide layout with a full sidebar, six batch details in a row and small controls.',
                      'assets/screens/landscape-batch-information.webp',
                      'Batch information on a tablet: a slim navigation rail, larger type and touch-sized buttons, with batch details behind Show details.',
                      'Web: dense rows, a full sidebar and small controls.',
                      'Tablet: a slim rail, larger type and touch-sized controls.',
                      w=1536, h=1152)
    return (f'<figure class="pm-frame"><div class="pm-frame__stage pr-stage">{ba}</div>'
            f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n:02d}</span>'
            '<span>Batch information on the web and on a tablet. Drag the divider, or use Before and After, to compare.</span></figcaption></figure>')

FULL = ['landscape-forms-dashboard', 'landscape-sop-step', 'landscape-qc-tests']  # annotated, full width
GROUPED = ['landscape-batch-information', 'landscape-special-precautions', 'landscape-all-steps-drawer']  # side by side

def grouped(n):
    """The supporting screens side by side in one figure (stacked in a narrow column); each opens in the lightbox."""
    caps = {sid: cap for sid, cap, _ in SCREENS}
    cells = ''.join(f'<div class="pr-pt pr-gp__c" data-lb-item data-lb-caption="Fig. {n:02d}. {caps[sid]}">'
                    f'<p class="pr-slabel">{TS.screen(sid)["label"]}</p>' + TS.render(sid, frame=True)
                    + expand(TS.screen(sid)['label']) + f'<p class="pr-gp__cap">{caps[sid]}</p></div>' for sid in GROUPED)
    return (f'<figure class="pm-frame"><div class="pm-frame__stage pr-stage pr-gp">{cells}</div>'
            f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n:02d}</span>'
            '<span>Around the core flow: the first two steps, and the All steps drawer, which opens over any step.</span></figcaption></figure>')

def screen_rows(start, ids=None):
    """Each final screen full width in its figure stage: label, tablet frame with numbered annotation buttons, then the
    three pattern cards inside the same stage (across on wide screens, stacked on narrow ones). The screen is a
    TabletScreen (tablet_screen.py): its middle scrolls, and badges inside the scroll area move with the content.
    Hovering or focusing a badge lifts its card; hovering or focusing a card shows its badge's hover state; clicking a
    card's title scrolls its badge into view and flashes it. No selected state."""
    out = ''
    for k, (sid, cap, notes) in enumerate([x for x in SCREENS if ids is None or x[0] in ids]):
        n = start + k
        label = TS.screen(sid)['label']
        slug = sid
        pins = [dict(x=n[0], y=n[1], content=len(n) > 4, html=f'<button type="button" class="pr-mk pr-mk--btn" data-ann="{i}" '
                                  f'aria-label="Annotation {i + 1}: {t}" aria-describedby="{slug}-ann-{i}">{i + 1}</button>')
                for i, n in enumerate(notes) for t in [n[2]]]
        cards = ''.join(f'<li class="pm-card pm-card--outlined pr-card pr-note-card" data-ann-card="{i}"><span class="pr-mk pr-mk--key" aria-hidden="true">{i + 1}</span>'
                        f'<div><h4 class="pm-card__title"><button type="button" class="pr-note-card__btn" data-ann-jump="{i}" aria-describedby="{slug}-ann-{i}">{t}</button></h4>'
                        f'<p class="pm-card__summary" id="{slug}-ann-{i}">{d}</p></div></li>' for i, (x, y, t, d) in ((i, n[:4]) for i, n in enumerate(notes)))
        out += (f'<figure class="pm-frame pr-sfig" data-ann-fig><div class="pm-frame__stage pr-zoom" data-lb-item data-lb-caption="Fig. {n:02d}. {cap}">'
                f'<p class="pr-slabel">{label}</p>'
                f'<ol class="pr-notes" aria-label="Design patterns in the {label} screen. Select one to show it on the screen.">{cards}</ol>'
                + TS.render(sid, frame=True, pins=pins)
                + expand(f'Fig. {n:02d}, {label}') + '</div>'
                f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n:02d}</span><span>{cap}</span></figcaption></figure>')
    return out

def shot(art, cap, n, zoom=False):
    lb = f' data-lb-item data-lb-caption="Fig. {n:02d}. {cap}"' if zoom else ''
    return (f'<figure class="pm-frame"><div class="pm-frame__stage pr-stage{" pr-zoom" if zoom else ""}"{lb}>{art}'
            + (expand(f'Fig. {n:02d}') if zoom else '') + '</div>'

            + f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n:02d}</span><span>{cap}</span></figcaption></figure>')

# ---------- content ----------
SECTIONS = [('overview', 'Overview'), ('problem', 'The problem'), ('discovery', 'Approach'), ('goals', 'Design goals'), ('ideation', 'Ideation'),
            ('tablet', 'Tablet-first'), ('solution', 'The solution'), ('reflection', 'Impact &amp; reflection')]

# Results Procense reported at Dr. Squatch (procense.ai/case-study/dr-squatch, read 2026-11-17): 30 minutes saved per batch
# (10% faster batch execution), 100% automated traceability, 100% data accuracy. They cover the whole platform, so the page
# attributes them to the customer and links the source wherever the stats appear.
SOURCE_URL = 'https://www.procense.ai/case-study/dr-squatch'
def source(extra=''):
    return (f'<p class="pm-meta-text pr-source{extra}">Results Procense reported at Dr. Squatch, a personal care manufacturer using the platform and the Digital Forms application. '
            f'<a class="pm-link" href="{SOURCE_URL}" target="_blank" rel="noopener" aria-label="Read the Dr. Squatch case study on procense.ai (opens in a new tab)">Read the case study{I["ext"]}</a></p>')
STATS_FULL = [('10%', 'Faster batch execution, about 30 minutes saved per batch'), ('100%', 'Automated traceability, so audits take less digging'), ('100%', 'Data accuracy, with nothing copied over from paper')]

BODY = ''.join([
    section('overview', 'Overview', 'We replaced paper batch records with one guided tablet flow.',
        lede('Procense’s integrated platform helps process manufacturers, from chemicals to personal care and food, run and monitor production, but every batch was still recorded on paper. I designed the Digital Forms application to change that, moving quality checks and manufacturing steps onto the tablets operators already carry.',
             'At Dr. Squatch, a personal care brand that makes its products in-house, batches now run 10% faster, about 30 minutes saved per batch. Every record is traceable and accurate, and operators spend their time on the batch instead of the paperwork.')
        + stats(STATS_FULL, ' pm-stats--sm cs-stats') + source()),

    section('problem', 'The problem', 'Every batch was recorded by hand, then checked on paper.',
        lede('In many process plants, each batch is recorded on two paper forms: one for the manufacturing steps and one for the quality checks. Once complete, the forms go to reviewers in quality and engineering, who decide whether the batch meets the standard. The process is slow, invites human error and holds up decisions on the floor.')
        + shot(flow(), 'A paper batch, step by step. Five of the six steps are written by hand, and each is a chance for error.', 1)
        + lede('One North Star kept product, design and business aligned.')
        + f'<section class="pr-ns pm-panel pm-panel--accent" aria-labelledby="p-ns"><p class="pr-ns__label" id="p-ns">{_l("compass")}Our North Star</p>'
          '<p class="pr-ns__text">Streamline batch manufacturing by digitizing its forms, while keeping them intuitive for operators used to filling them in by hand.</p></section>'
        + '<h3 class="cs-h3">The solution, in short</h3>'
        + lede('A guided tablet flow, built into the Procense platform. It gives operators a faster, more reliable way to record each batch, and still feels as familiar as paper.')
        + feature_cards([('flow', 'Two forms, one flow', 'Both paper forms become one guided, step-by-step flow.'),
                         ('auto', 'Fields that fill themselves', 'Dates, times and the operator fill in, so there’s less to get wrong.'),
                         ('sop', 'Instructions in the form', 'Instructions and limits sit right where data is entered.')])),

    section('discovery', 'Approach', 'I started by taking the paper forms apart.',
        lede('The forms captured a great deal of data, but made it hard to spot what mattered and slow to fill in.')
        + shot(paper_form(), 'The paper quality form, reconstructed. Hover over or tap a number to see each pain point.', 2)
        + '<h3 class="cs-h3">Then I learned how the forms are used, from someone who’d filled them in.</h3>'
        + lede('I interviewed Procense’s co-founder, a former process engineer who has both written and filled in these forms. Four insights stood out, and each one set a design goal.')),

    section('goals', 'Design goals', 'Four things I learned became four goals.',
        lede('Each insight set one goal for the Digital Forms application, so every design decision traced back to what the forms and the people who fill them in revealed.')
        + insight_goals()),

    section('ideation', 'Ideation', 'I explored how crowded tables could become simple steps.',
        lede('I studied how other products turn paper forms into software and organize large tables, then sketched layouts and noted what each form needed.')
        + '<figure class="pm-frame pr-sketches"><div class="pm-frame__stage"><div class="pr-sketches__row">'
          '<div class="pr-sk" data-lb-item data-lb-caption="Fig. 03. Early sketch of the quality report’s test section.">' + expand('quality report sketch') + '<img src="assets/sketch-qc-report.webp" width="1400" height="1535" loading="lazy" alt="Hand-drawn sketch of the QC batch report’s test section: the table reorganized into color-coded sections, a pass value entered as a range, and pass checkboxes that could be automated, with notes to use monochrome colors."></div>'
          '<div class="pr-sk" data-lb-item data-lb-caption="Fig. 03. Early sketch of the manufacturing form.">' + expand('manufacturing form sketch') + '<img src="assets/sketch-sop-form.webp" width="1400" height="2255" loading="lazy" alt="Hand-drawn sketch of the manufacturing SOP quality form: a heading with date, batch and order numbers and operators picked from the user database, inspection dates, then a procedure table with in-line SOP numbers, amounts to add and added, and a sub-table."></div>'
          '</div></div><figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. 03</span><span>Early sketches of the quality report (left) and the manufacturing form (right).</span></figcaption></figure>'),

    section('tablet', 'Tablet-first', 'We designed for desktop. The floor ran on tablets.',
        '<div class="cs-pair">'
        + panel('What we assumed', '<p>Operators would use desktops or laptops, like the rest of Procense’s web-first platform.</p>', ' pm-panel--tonal', 'p-assumed')
        + panel('What we found', '<p>Operators carry tablets as they work through each step and run quality tests on the floor.</p>', '', 'p-found')
        + '</div>'
        + lede('That discovery reshaped the project. I moved the design to tablet-first, with new layouts and a new flow. The smaller screen meant breaking long forms into steps, which adds a tap or two, but in return operators got larger text, cleaner sections and a flow that matches how they actually work.')
        + web_vs_tablet(4)),

    section('solution', 'The solution', 'Two paper forms became one guided flow.',
        lede('The final design starts from a forms dashboard, then merges both paper forms into one guided flow of four steps: batch information, special precautions, the manufacturing steps, then the quality tests. Each screen shows only what that step needs, so operators can keep their attention on the batch.')
        + screen_rows(5, FULL[:1]) + grouped(6) + screen_rows(7, FULL[1:])
        + '<h3 class="cs-h3">It works however the tablet is held.</h3>'
        + lede('Operators flip tablets between landscape and portrait as they move around the line, so every screen reflows. Navigation tucks behind a menu, the stepper names only the current step, and fields wrap into fewer columns without losing any controls.')
        + portrait(9)
        + '<h3 class="cs-h3">A quality manager’s review cut even more typing.</h3>'
        + lede('We reviewed the first design of the quality test form with a quality manager, section by section, and their feedback led to two changes.')
        + '<div class="cs-pair">'
        + panel('What we heard', '<p>Operators still typed too much, and choosing batch and order numbers from a list added unnecessary steps.</p>', ' pm-panel--tonal', 'p-heard')
        + panel('What we changed', '<p>More fields now fill in automatically from the sample type, and batch and order numbers come straight from Procense instead of a list.</p>', '', 'p-changed')
        + '</div>'),

    section('reflection', 'Impact &amp; reflection', 'Operators now record each batch as they work.',
        lede('Moving from paper to the Digital Forms application streamlined the whole batch process. Operators record data as they go instead of copying it later, reviewers see it as soon as it’s entered, and every value carries who entered it and when. With the paperwork out of the way, teams can focus on running safe, consistent batches.')
        + '<figure class="cs-quote pr-quote"><blockquote><p>“We’re saving time and gaining confidence.”</p></blockquote>'
          f'<figcaption>Leticia Rodriguez, Lead Operator at Dr. Squatch, in <a class="pm-link" href="{SOURCE_URL}" target="_blank" rel="noopener" aria-label="Procense’s Dr. Squatch case study (opens in a new tab)">Procense’s case study{I["ext"]}</a></figcaption></figure>'
        + '<h3 class="cs-h3">What I learned</h3>'
        + '<div class="cs-pair pr-trio">'
        + panel('Design for the device in their hands', '<p>Learning that operators carry tablets changed every layout decision, and made the forms easier to use, not harder.</p>', ' pm-panel--tonal', 'p-l1')
        + panel('Modernize what people already know', '<p>Keeping the forms familiar, rather than reinventing them, let the plants move faster without losing the checks that keep every batch safe.</p>', ' pm-panel--tonal', 'p-l2')
        + panel('Trade a tap for clarity', '<p>Breaking long forms into steps added a tap or two, but each screen became simple enough to fill in mid-task. It’s a trade I’d make again.</p>', ' pm-panel--tonal', 'p-l3')
        + '</div>' + lightbox()),
])

HEADER = f'''  <header class="cs-head">
    <ul class="cs-badges" aria-label="Status and disciplines"><li class="pm-badge pm-badge--success">{S["success"]}Shipped</li><li class="pm-badge">Product design</li><li class="pm-badge">End-to-end</li><li class="pm-badge">Tablet</li></ul>
    <h1 class="cs-title">Digitizing manufacturing QA forms to increase batch execution speed by 10%</h1>
  </header>

  <section class="cs-facts" aria-label="Project details"><dl class="cs-facts__list">
    <div><dt>Role</dt><dd>Product Designer</dd></div>
    <div><dt>Team</dt><dd>1 PM</dd><dd>1 designer</dd><dd>3 engineers</dd></div>
    <div><dt>Timeline</dt><dd>2023</dd></div>
    <div class="cs-facts__skills"><dt>Skills</dt><dd><ul class="cs-skill-list"><li class="cs-skill">User research</li><li class="cs-skill">Product design</li><li class="cs-skill">Prototyping</li></ul></dd></div>
  </dl></section>'''


# ---------- TL;DR view: the story in five quick blocks, each linking to its Detailed section ----------
def _tl_block(key, label, title, text, visual, href, link, wide=False, after=''):
    return (f'<section class="pr-tl{" pr-tl--wide" if wide else ""}" aria-labelledby="tl-{key}"><div class="pr-tl__txt">'
            f'<p class="pr-tl__k">{label}</p><h3 class="pr-tl__h" id="tl-{key}">{title}</h3><p class="pr-tl__p">{text}</p>'
            f'<a class="pm-link pr-tl__more" href="{href}">{link}{I["arrow"]}</a></div>'
            f'<div class="pr-tl__col"><div class="pr-tl__vis">{visual}</div>{after}</div></section>')

_TWO = {'Weigh ingredients': ('Weigh', 'ingredients'), 'Follow the steps': ('Follow', 'the steps'), 'Record conditions': ('Record', 'conditions'),
        'Run quality tests': ('Run quality', 'tests'), 'Hand off the forms': ('Hand off', 'the forms'), 'Review and approve': ('Review and', 'approve')}
def _two(t):
    """A step title set on exactly two lines, so every step lines up."""
    a, b = _TWO[t]
    return f'<span>{a}</span> <span>{b}</span>'

def tldr_story():
    risk = lambda i: 'Delay risk' if i == len(FLOW) - 1 else 'Error risk'
    flow_c = ('<div class="pr-tlfw" data-tlf><span class="pr-tlf__track" aria-hidden="true" hidden><i class="pr-tlf__fill"></i></span>'
              '<ol class="pr-tlf" aria-label="The paper process, step by step">' + ''.join(
        f'<li><span class="pr-tlf__n" aria-hidden="true"><em>{i + 1}</em><strong>{_l("check")}</strong></span><p class="pr-tlf__who">{"Operator" if who.startswith("Operator") else who}</p><p class="pr-tlf__t">{_two(t)}</p>'
        f'<p class="pr-tlf__r">{S["warning"]}{risk(i)}</p></li>' for i, (t, who, d, r) in enumerate(FLOW)) + '</ol>'
              '<div class="pr-tlf__bar"><button type="button" class="pm-btn pm-btn--ghost pm-btn--xs" aria-pressed="false" data-tlf-toggle hidden>'
              f'<span class="pr-tlf__bp">{I["pause"]}<span>Pause</span></span><span class="pr-tlf__bp" hidden>{I["play"]}<span>Play</span></span></button></div></div>')
    goals = ('<ul class="pr-tlg">' + ''.join(
        f'<li class="pm-card pm-card--outlined pr-card"><h4 class="pm-card__title">{g}</h4><p class="pm-card__summary">{it}</p></li>'
        for it, i_text, g, g_text in INSIGHT_GOALS) + '</ul>')
    sketches = ('<div class="pr-tls__sk">'
                '<img src="assets/sketch-qc-report.webp" width="1400" height="1535" loading="lazy" alt="Hand-drawn sketch of the quality report’s test section, reorganized into sections with pass values as ranges.">'
                '<img src="assets/sketch-sop-form.webp" width="1400" height="2255" loading="lazy" alt="Hand-drawn sketch of the manufacturing form, with operators picked from a list and a procedure table.">'
                '</div>')
    pivot = ('<div class="cs-pair pr-tls__pair">'
             + panel('What we assumed', '<p>Operators would use desktops or laptops, like the rest of the platform.</p>', ' pm-panel--tonal', 'tl-assumed')
             + panel('What we found', '<p>Operators carry tablets as they work through each step on the floor.</p>', '', 'tl-found')
             + '</div>')
    shots = [('landscape-forms-dashboard', 'Forms dashboard', 'Every batch starts here, grouped by stage with live counts.'),
             ('landscape-sop-step', 'SOP step', 'One instruction at a time, with the full procedure a tap away.'),
             ('landscape-qc-tests', 'QC tests', 'Quality tests last, with the date and time filled in for you.')]
    screens = ('<ol class="pr-tlsc">' + ''.join(
        f'<li><div class="pr-tlsc__img">{TS.render(sid, frame=True, scroll=False)}</div>'
        f'<div class="pm-card pm-card--outlined pr-card pr-note-card pr-tlsc__note"><div><h4 class="pm-card__title">{t}</h4><p class="pm-card__summary">{d}</p></div></div></li>'
        for sid, t, d in shots) + '</ol>')
    impact = (f'<figure class="cs-quote pr-quote pr-tl__q"><blockquote><p>“We’re saving time and gaining confidence.”</p></blockquote>'
              f'<figcaption>Leticia Rodriguez, Lead Operator at Dr. Squatch, in <a class="pm-link" href="{SOURCE_URL}" target="_blank" rel="noopener" aria-label="Procense’s Dr. Squatch case study (opens in a new tab)">Procense’s case study{I["ext"]}</a></figcaption></figure>')
    return ('<div class="pr-tls">'
            + _tl_block('problem', 'The problem', 'Every batch ran on paper.',
                        'Operators recorded each batch by hand across two forms, then reviewers checked every entry. Five of the six steps were a chance for error.',
                        flow_c, '#problem', 'See the paper process')
            + _tl_block('goals', 'Design goals', 'Four insights became four goals.',
                        'Taking the forms apart and talking to someone who had filled them in showed where paper slowed people down.',
                        goals, '#goals', 'See the insights')
            + _tl_block('ideas', 'Ideation', 'Sketches first, then a pivot to tablets.',
                        'I sketched how crowded tables could become simple steps. When we learned operators carry tablets, I designed tablet-first.',
                        sketches, '#ideation', 'See the sketches', after=pivot)
            + _tl_block('solution', 'The solution', 'One guided tablet flow.',
                        'A forms dashboard leads into four steps: batch information, special precautions, the manufacturing steps and quality tests, with dates, times and batch details filled in.',
                        screens, '#solution', 'See every screen')
            + _tl_block('impact', 'Impact', 'A customer runs batches 10% faster.',
                        'Procense reports that Dr. Squatch, a personal care manufacturer using the Digital Forms application, saves about 30 minutes per batch, with every value traceable.',
                        impact, '#reflection', 'Read the reflection')
            + '<p class="pr-tls__cta"><a class="pm-btn pm-btn--secondary" href="#overview">Read the full case study</a></p>'
            '</div>')

TLDR = f'''      <dl class="cs-tldr__rows">
        <div class="cs-tldr__row"><dt>Background</dt><dd>Process plants, from chemicals to personal care, record every batch on paper forms that reviewers then check by hand.</dd></div>
        <div class="cs-tldr__row"><dt>Problem</dt><dd>Paper slowed decisions on the floor, and crowded, repetitive forms made mistakes easy.</dd></div>
        <div class="cs-tldr__row"><dt>Approach</dt><dd>I studied the forms and how they’re used, then designed the Digital Forms application for the tablets they carry.</dd></div>
        <div class="cs-tldr__row"><dt>Outcome</dt><dd>Two paper forms became one guided tablet flow. At Dr. Squatch, a Procense customer, batches now run 10% faster.</dd></div>
      </dl>
      {stats([('10%', 'Faster batch execution'), ('100%', 'Automated traceability'), ('100%', 'Data accuracy')], ' pm-stats--sm cs-tldr__stats')}
      {source(" pr-source--tldr")}'''

JS = r"""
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

  // Lightbox: every expand button opens the shared viewer at its own item; arrows, Previous/Next and the counter page
  // through all of them. Native <dialog> traps focus and closes on Esc; focus returns to the button that opened it.
  (function () {
    var dlg = document.querySelector('[data-lb]'); if (!dlg) return;
    var items = [].slice.call(document.querySelectorAll('[data-lb-item]')), opener = null, at = 0;
    var slot = dlg.querySelector('[data-lb-slot]'), cap = dlg.querySelector('[data-lb-cap]'), n = dlg.querySelector('[data-lb-n]');
    dlg.querySelector('[data-lb-total]').textContent = items.length;
    function show(i) {
      at = (i + items.length) % items.length; var it = items[at], ts = it.querySelector('.ts'), img = it.querySelector('img'), node;
      if (ts) {
        node = ts.cloneNode(true); node.classList.add('ts--lb');
        [].forEach.call(node.querySelectorAll('.ts__pin'), function (e) { e.remove(); });
        [].forEach.call(node.querySelectorAll('img'), function (e) { e.loading = 'eager'; });
        [].forEach.call(node.querySelectorAll('.ts__scroll'), function (e) { e._ts = 0; e.scrollTop = 0; });
      } else if (img) { node = new Image(); node.src = img.currentSrc || img.src; node.alt = img.alt; }
      slot.replaceChildren(node); if (ts) window.TabletScreen.init(node); cap.textContent = it.getAttribute('data-lb-caption'); n.textContent = at + 1;
      if (!reduce && node.animate) node.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 200, easing: 'ease-out' });
    }
    items.forEach(function (it, i) { var b = it.querySelector('[data-lb-open]'); if (b) b.addEventListener('click', function () { opener = b; show(i); dlg.showModal(); dlg.querySelector('[data-lb-close]').focus(); }); });
    dlg.querySelectorAll('[data-lb-prev]').forEach(function (b) { b.addEventListener('click', function () { show(at - 1); }); });
    dlg.querySelectorAll('[data-lb-next]').forEach(function (b) { b.addEventListener('click', function () { show(at + 1); }); });
    dlg.querySelector('[data-lb-close]').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') show(at - 1); if (e.key === 'ArrowRight') show(at + 1); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.classList.contains('pm-lightbox__stage')) dlg.close(); });
    dlg.addEventListener('close', function () { slot.replaceChildren(); if (opener) opener.focus(); });
  })();

  // Solution card animations loop; the button pauses them (WCAG 2.2.2), and they also rest while off screen
  document.querySelectorAll('[data-anim]').forEach(function (w) {
    var btn = w.querySelector('[data-anim-toggle]'), user = false, PAUSE = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/></svg>', PLAY = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><polygon points="6 3 20 12 6 21 6 3"/></svg>';
    function sync() { btn.setAttribute('aria-pressed', String(user)); btn.innerHTML = (user ? PLAY : PAUSE) + '<span>' + (user ? 'Play' : 'Pause') + '</span>'; }
    btn.addEventListener('click', function () { user = !user; w.classList.toggle('is-paused', user); sync(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { if (!user) w.classList.toggle('is-paused', !es[0].isIntersecting); }).observe(w);
    sync();
  });

  // Fig. 1 batch workflow: plays through the steps on its own (not with reduced motion, and only in the six-across layout).
  // Hover, focus or click a step to see it: hovering and focus pause the tour, a click stops it on that step.
  // The button pauses and resumes (WCAG 2.2.2); it also rests while off screen. Announcements start once someone interacts.
  document.querySelectorAll('[data-flow]').forEach(function (w) {
    var btns = [].slice.call(w.querySelectorAll('[data-step]')), wEl = w.querySelector('[data-fn-w]'), t = w.querySelector('[data-fn-t]'), d = w.querySelector('[data-fn-d]');
    var r = w.querySelector('[data-fn-r]'), live = w.querySelector('[data-fn-live]'), tog = w.querySelector('[data-flow-toggle]');
    var notes = [].map.call(w.querySelectorAll('template[data-step-note]'), function (x) { return x.innerHTML.split('|'); });
    var cur = 0, stopped = false, hold = false, offscreen = false, timer = null, STEP = 3500, PAUSE = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/></svg>', PLAY = '<svg class="pm-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><polygon points="6 3 20 12 6 21 6 3"/></svg>';
    var prog = w.querySelector('.pr-flow__prog'), body = [w.querySelector('.pr-flow__txt'), r], N = notes.length;
    // The line runs from step 1's centre; at step i it reaches step i's centre (i / N of the list's width)
    function line(frac, ms, ease) { prog.style.transition = reduce ? 'none' : 'width ' + ms + 'ms ' + ease; prog.style.width = (frac / N * 100) + '%'; }
    function show(i, fill) {
      var changed = i !== cur; cur = i;
      btns.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === i)); b.classList.toggle('is-done', j < i); });
      var n = notes[i]; wEl.textContent = 'Step ' + (i + 1) + ' of ' + N + ' · ' + n[1]; t.textContent = n[0]; d.textContent = n[2];
      r.querySelector('[data-fn-rl]').textContent = n[4]; r.querySelector('[data-fn-rt]').textContent = n[3];
      line(i, 450, 'cubic-bezier(.22,1,.36,1)');
      if (changed && !reduce && body[0].animate) body.forEach(function (el, k) { el.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: k * 60, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }); });
      // While the tour runs, the line keeps creeping toward the next step, arriving just as it opens
      if (fill && i < N - 1) setTimeout(function () { if (cur === i && canRun()) line(i + 1, STEP - 500, 'linear'); }, 460);
    }
    function wide() { return w.querySelector('.pr-flow__note').offsetParent !== null; }
    function canRun() { return !reduce && !stopped && !hold && !offscreen && wide(); }
    function tick() { clearTimeout(timer); if (!canRun()) { line(cur, 300, 'ease-out'); return; } if (cur < N - 1) setTimeout(function () { if (canRun()) line(cur + 1, STEP - 500, 'linear'); }, 460); timer = setTimeout(function () { if (canRun()) show((cur + 1) % N); tick(); }, STEP); }
    function syncBtn() { tog.setAttribute('aria-pressed', String(stopped)); tog.innerHTML = (stopped ? PLAY : PAUSE) + '<span>' + (stopped ? 'Play' : 'Pause') + '</span>'; }
    function interact() { live.setAttribute('aria-live', 'polite'); }
    btns.forEach(function (b, i) {
      b.addEventListener('mouseenter', function () { hold = true; show(i); tick(); });
      b.addEventListener('focus', function () { hold = true; interact(); show(i); tick(); });
      b.addEventListener('click', function () { stopped = true; interact(); show(i); syncBtn(); tick(); });
    });
    w.querySelector('.pr-flow__list').addEventListener('mouseleave', function () { hold = false; tick(); });
    w.addEventListener('focusout', function (e) { if (!w.contains(e.relatedTarget)) { hold = false; tick(); } });
    tog.addEventListener('click', function () { stopped = !stopped; interact(); syncBtn(); tick(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { offscreen = !es[0].isIntersecting; tick(); }).observe(w);
    window.addEventListener('resize', tick);
    if (reduce) tog.hidden = true;
    syncBtn(); tick();
  });

  // TL;DR stepper: the same motion as Fig. 1. Plays through the six steps every 3.5s, the line creeping toward the next
  // step while each is shown; loops after the last. Pause/Play (WCAG 2.2.2); rests while off screen or in the hidden view.
  // Reduced motion: no tour, no button.
  document.querySelectorAll('[data-tlf]').forEach(function (w) {
    var items = [].slice.call(w.querySelectorAll('.pr-tlf li')), ns = items.map(function (li) { return li.querySelector('.pr-tlf__n'); });
    var track = w.querySelector('.pr-tlf__track'), fill = w.querySelector('.pr-tlf__fill'), tog = w.querySelector('[data-tlf-toggle]');
    var N = items.length, cur = 0, stopped = false, offscreen = true, timer = null, creep = null, STEP = 3500, xs = null;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) return;
    tog.hidden = false;
    function layout() {
      var rs = ns.map(function (n) { return n.getBoundingClientRect(); });
      if (!rs[0].width || rs.some(function (r) { return Math.abs(r.top - rs[0].top) > 2; })) { track.hidden = true; xs = null; return; }
      var wr = w.getBoundingClientRect(), x0 = rs[0].left + rs[0].width / 2;
      track.hidden = false;
      track.style.left = (x0 - wr.left) + 'px'; track.style.top = (rs[0].top + rs[0].height / 2 - wr.top - 1) + 'px';
      track.style.width = (rs[N - 1].left + rs[N - 1].width / 2 - x0) + 'px';
      xs = rs.map(function (r) { return r.left + r.width / 2 - x0; });
    }
    function line(i, ms, ease) { if (!xs) return; fill.style.transition = ms ? 'width ' + ms + 'ms ' + ease : 'none'; fill.style.width = xs[i] + 'px'; }
    function show(i, ms) {
      cur = i;
      items.forEach(function (li, j) { li.classList.toggle('is-on', j === i); li.classList.toggle('is-done', j < i); });
      line(i, ms, 'cubic-bezier(.22,1,.36,1)');
    }
    function canRun() { return !stopped && !offscreen && w.offsetParent !== null; }
    function tick() {
      clearTimeout(timer); clearTimeout(creep);
      if (!canRun()) { line(cur, 300, 'ease-out'); return; }
      if (cur < N - 1) creep = setTimeout(function () { if (canRun()) line(cur + 1, STEP - 500, 'linear'); }, 460);
      timer = setTimeout(function () { show(cur < N - 1 ? cur + 1 : 0, cur < N - 1 ? 450 : 600); tick(); }, STEP);
    }
    function syncBtn() { var p = tog.querySelectorAll('.pr-tlf__bp'); p[0].hidden = stopped; p[1].hidden = !stopped; tog.setAttribute('aria-pressed', String(stopped)); }
    tog.addEventListener('click', function () { stopped = !stopped; syncBtn(); tick(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { offscreen = !es[0].isIntersecting; if (!offscreen) { layout(); line(cur, 0); } tick(); }).observe(w);
    else offscreen = false;
    window.addEventListener('resize', function () { layout(); line(cur, 0); tick(); });
    layout(); show(0, 0); syncBtn(); tick();
  });

  // Portrait: segmented tabs show one portrait screen at a time
  document.querySelectorAll('[data-ptabs]').forEach(function (w) {
    var bs = [].slice.call(w.querySelectorAll('[data-ptab]')), ps = [].slice.call(w.querySelectorAll('[data-ptab-p]'));
    bs.forEach(function (b, i) { b.addEventListener('click', function () {
      bs.forEach(function (x, k) { x.setAttribute('aria-pressed', String(k === i)); }); ps.forEach(function (p, k) { p.hidden = k !== i; }); }); });
  });

  // Fig. 1 pain points: hover, focus or tap a number to show its note under the form and highlight that part of the form
  document.querySelectorAll('[data-pains]').forEach(function (w) {
    var paper = w.querySelector('.pr-paper'), pins = [].slice.call(w.querySelectorAll('[data-pain]')), t = w.querySelector('[data-note-t]'), d = w.querySelector('[data-note-d]');
    var notes = [].map.call(w.querySelectorAll('template[data-pain-note]'), function (x) { return x.innerHTML.split('|'); });
    var base = [t.textContent, d.textContent], pinned = -1;
    function show(i) {
      pins.forEach(function (p, j) { p.setAttribute('aria-pressed', String(j === i)); });
      paper.setAttribute('data-active', i < 0 ? '' : String(i + 1));
      t.textContent = i < 0 ? base[0] : notes[i][0]; d.textContent = i < 0 ? base[1] : notes[i][1];
    }
    pins.forEach(function (p, i) {
      p.addEventListener('mouseenter', function () { show(i); });
      p.addEventListener('focus', function () { show(i); });
      p.addEventListener('click', function () { pinned = pinned === i ? -1 : i; show(pinned < 0 ? i : pinned); });
    });
    paper.addEventListener('mouseleave', function () { show(pinned); });
    w.addEventListener('focusout', function (e) { if (!w.contains(e.relatedTarget)) show(pinned); });
  });
"""

CSS = r"""
/* Final screens: screen left, its patterns right (side by side from a 700px column); label inside the stage above the image */
/* Final screens: full width in the stage; pattern cards inside the stage under the screen */
/* figures share the 760px reading column, like the other case studies (2026-12-10; was max-width: none) */
.pr-sfig + .pr-sfig { margin-top: var(--space-6); }
.pr-sfig .pm-frame__stage { container: pr-sfig / inline-size; }
.pr-slabel { margin: 0 0 var(--space-4); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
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
@keyframes pr-flash { 0% { box-shadow: 0 0 0 2px var(--paper), 0 0 0 2px var(--color-annotation); } 100% { box-shadow: 0 0 0 2px var(--paper), 0 0 0 12px rgb(192 83 58 / 0%); } }
.pr-note-card .pm-card__title, .pr-note-card .pm-card__summary { padding-inline: 0; }
.pr-note-card .pm-card__title { font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
@media (prefers-reduced-motion: no-preference) {
  .pr-mk { transition: transform .2s cubic-bezier(.22,1,.36,1), box-shadow .2s ease; }
  .pr-note-card { transition: transform .25s cubic-bezier(.22,1,.36,1), box-shadow .25s ease; }
  .pr-note-card.is-on { transform: translateY(-8px) scale(1.03); }
}

/* Expand control (ImageFrame) in each well's top-right corner; the shared Lightbox shows images and mockups contained */
.pr-zoom, .pr-sk { position: relative; }
.pr-expand { position: absolute; z-index: 2; top: var(--space-3); right: var(--space-3); bottom: auto; }
.pr-zoom > .pr-expand { top: calc(var(--frame-p) + var(--space-2)); right: calc(var(--frame-p) + var(--space-2)); }
.pr-sfig .pr-zoom > .pr-expand { top: calc(var(--frame-p) - var(--space-1)); right: var(--frame-p); }
.pr-sk .pr-expand { top: var(--space-2); right: var(--space-2); }
.pr-lb__figure { display: grid; place-items: center; min-height: 0; overflow: hidden; }
.pr-lb__slot { display: grid; place-items: center; width: 100%; height: min(calc(100svh - 190px), 1100px); }
.pr-lb__slot img { display: block; max-width: 100%; max-height: min(calc(100svh - 190px), 1100px); width: auto; height: auto; object-fit: contain; border-radius: var(--radius-sm); }
@media (max-width: 767px) { .pr-lb__slot img { max-height: min(calc(100svh - 220px), 900px); } }
/* Tablet screens in the viewer: as large as fits (framed landscape is 1.319x as wide as tall, framed portrait .762x); still scrollable */
.pr-lb__slot .ts--landscape { width: min(100%, calc((100svh - 190px) * 1.319)); }
.pr-lb__slot .ts--portrait { width: min(100%, calc((100svh - 190px) * .762)); }
@media (max-width: 767px) { .pr-lb__slot .ts--landscape { width: min(100%, calc((100svh - 220px) * 1.319)); } .pr-lb__slot .ts--portrait { width: min(100%, calc((100svh - 220px) * .762)); } }
.pr-lb__slot .ts img { max-width: none; max-height: none; width: 100%; height: auto; border-radius: 0; }
@media (max-width: 767px) { .pr-lb__slot { height: min(calc(100svh - 220px), 900px); } }

/* Fig. 3 sketches: Serena's images side by side inside the usual figure stage, rounded (nested radius), no outline; stacked below 480px */
.pr-sketches__row { container-type: inline-size; display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-4); align-items: start; }
@container (min-width: 480px) { .pr-sketches__row { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.pr-sketches img { display: block; width: 100%; height: auto; border-radius: var(--radius-sm); }
/* Body numbers share a top line even when a label wraps (as in the TL;DR) */
.cs-stats .pm-stats__item { justify-content: flex-end; }
/* What I learned: three lessons across from a 768px column */
@container (min-width: 768px) { .cs-pair.pr-trio { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.pr-quote figcaption .pm-icon { display: inline-block; width: 12px; height: 12px; margin-left: 2px; vertical-align: -1px; }
/* Source line under the result stats (Procense's Dr. Squatch case study) */
.pr-source { margin: var(--space-3) 0 0; max-width: 60ch; }
.pr-source .pm-link { font-weight: var(--weight-regular, 400); text-decoration-line: underline; white-space: nowrap; }
.pr-source .pm-icon { display: inline-block; width: 12px; height: 12px; margin-left: 2px; vertical-align: -1px; }
/* Figure stages a step lighter on this page (surface instead of sunken) */
.pm-frame__stage { background: var(--color-bg-surface); }
.pr-flow__n { --ring: var(--color-bg-surface); }
/* Feature cards: Card --outlined in the lean set's Default style (subtle ring + shadow-xs, v1.11); static, so no hover change */
.pr-cards { container-type: inline-size; list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
@container pr-cards (min-width: 600px) { .pr-cards--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@container pr-cards (min-width: 600px) { .pr-cards--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.pr-cards > li { display: flex; }
.pr-card.pm-card--outlined, .pr-card.pm-card--outlined:hover { flex: 1; padding: var(--space-5); gap: var(--space-2); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }
.pr-card .pm-card__title { font-size: var(--type-body-md); line-height: var(--line-body-md); letter-spacing: 0; }
.pr-card .pm-card__summary { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.pr-card.pm-card--outlined, .pr-card.pm-card--outlined:hover { padding: var(--space-3) var(--space-3) var(--space-5); }
.pr-card .pm-card__title, .pr-card .pm-card__summary { padding-inline: var(--space-2); }
/* Thumbnail: a close-up of the tablet UI on the app's own light background in both themes (project art; nested radius = outer - padding) */
.pr-card__thumb { aspect-ratio: 16 / 10; margin-bottom: var(--space-3); border-radius: var(--radius-sm); background: var(--color-bg-surface); box-shadow: inset 0 0 0 1px var(--color-border-subtle); container-type: inline-size; overflow: hidden; display: grid; place-items: center; }
.pr-th { width: 84%; font-family: var(--font-sans); font-size: 4.6cqw; line-height: 1.3; color: var(--color-text-primary); }
/* Default styles are the finished state (also what reduced motion shows); the loops run only without reduced motion */
/* Stepper */
.pr-th--flow { position: relative; display: grid; grid-template-columns: repeat(3, 1fr); row-gap: 3cqw; justify-items: center; }
.pr-c { position: relative; z-index: 1; display: grid; place-items: center; width: 11cqw; height: 11cqw; border-radius: 50%; background: var(--color-action-primary); color: var(--color-text-on-accent); font-size: 4.6cqw; font-weight: 600; }
.pr-c em, .pr-c strong { grid-area: 1 / 1; font-style: normal; }
.pr-c strong { display: grid; place-items: center; } .pr-c strong .pm-icon { width: 6cqw; height: 6cqw; }
.pr-c em { opacity: 0; } .pr-c strong { opacity: 1; }
.pr-l { position: absolute; top: 5.5cqw; height: 1px; width: calc(33.33% - 11cqw); background: var(--color-border-default); }
.pr-l1 { left: calc(16.67% + 5.5cqw); } .pr-l2 { left: calc(50% + 5.5cqw); }
.pr-l u { display: block; height: 100%; width: 100%; background: var(--color-action-primary); }
.pr-th--flow b { font-weight: 400; color: var(--color-text-secondary); text-align: center; white-space: nowrap; }
.pr-c1 { grid-column: 1; } .pr-c2 { grid-column: 2; } .pr-c3 { grid-column: 3; }
.pr-t1 { grid-column: 1; } .pr-t2 { grid-column: 2; } .pr-t3 { grid-column: 3; }
/* Auto-filled fields */
.pr-th--auto { display: grid; grid-template-columns: 1fr 1fr; gap: 2.6cqw 3cqw; }
.pr-af { display: grid; gap: 1cqw; min-width: 0; } .pr-af--w { grid-column: 1 / -1; }
.pr-lbl { font-size: 3.8cqw; color: var(--color-text-secondary); }
.pr-th__f { display: flex; align-items: center; gap: 2cqw; min-height: 9cqw; padding: 0 3cqw; border-radius: 1.6cqw; background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-default); white-space: nowrap; overflow: hidden; }
.pr-th__f em { margin-left: auto; font-style: normal; font-size: 3.8cqw; padding: .4cqw 2cqw; border-radius: 1.2cqw; background: var(--color-action-selected-bg); color: var(--color-action-selected-text); }
/* SOP checklist */
.pr-th--sop { display: grid; gap: 2.2cqw; padding: 4cqw; border-radius: 2cqw; background: var(--color-bg-elevated); border-left: 1.4cqw solid var(--color-action-primary); }
.pr-th--sop p { margin: 0 0 .6cqw; font-weight: 600; color: var(--color-action-selected-text); }
.pr-ck { display: flex; align-items: center; gap: 2.4cqw; }
.pr-ck b { font-weight: 600; }
.pr-ck i { flex: none; display: grid; place-items: center; width: 6cqw; height: 6cqw; border-radius: 1.2cqw; background: var(--color-action-primary); box-shadow: inset 0 0 0 1px var(--color-action-primary); }
.pr-ck i::after { content: ""; width: 1.6cqw; height: 3cqw; margin-top: -.6cqw; border: solid var(--color-text-on-accent); border-width: 0 .7cqw .7cqw 0; transform: rotate(45deg); }
@media (prefers-reduced-motion: no-preference) {
  .pr-c1 { animation: pr-c1 7s infinite; } .pr-c2 { animation: pr-c2 7s infinite; } .pr-c3 { animation: pr-c3 7s infinite; }
  .pr-c1 em { animation: pr-n1 7s infinite; } .pr-c1 strong { animation: pr-d1 7s infinite; }
  .pr-c2 em { animation: pr-n2 7s infinite; } .pr-c2 strong { animation: pr-d2 7s infinite; }
  .pr-c3 em { animation: pr-n3 7s infinite; } .pr-c3 strong { animation: pr-d3 7s infinite; }
  .pr-l1 u { animation: pr-l1 7s infinite; } .pr-l2 u { animation: pr-l2 7s infinite; }
  .pr-t1 { animation: pr-t1 7s infinite; } .pr-t2 { animation: pr-t2 7s infinite; } .pr-t3 { animation: pr-t3 7s infinite; }
  .pr-v1 { animation: pr-v1 6s infinite; } .pr-v2 { animation: pr-v2 6s infinite; } .pr-v3 { animation: pr-v3 6s infinite; }
  .pr-k1 i { animation: pr-k1 6s infinite; } .pr-k2 i { animation: pr-k2 6s infinite; } .pr-k3 i { animation: pr-k3 6s infinite; }
  .pr-k1 i::after { animation: pr-m1 6s infinite; } .pr-k2 i::after { animation: pr-m2 6s infinite; } .pr-k3 i::after { animation: pr-m3 6s infinite; }
  .pr-cards-wrap.is-paused .pr-th, .pr-cards-wrap.is-paused .pr-th *, .pr-cards-wrap.is-paused .pr-th *::after { animation-play-state: paused !important; }
}
@media (prefers-reduced-motion: reduce) { .pr-anim-btn { display: none; } }
/* step states: idle (white, grey ring) · active (blue, number) · done (blue, white Lucide check) */
@keyframes pr-c1 { 0%, 28% { background: var(--color-action-primary); color: var(--color-text-on-accent); } 32%, 100% { background: var(--color-action-primary); color: var(--color-text-on-accent); } }
@keyframes pr-c2 { 0%, 28% { background: var(--color-bg-elevated); color: var(--color-text-tertiary); box-shadow: inset 0 0 0 1px var(--color-border-default); } 32%, 58% { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; } 62%, 100% { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; } }
@keyframes pr-c3 { 0%, 58% { background: var(--color-bg-elevated); color: var(--color-text-tertiary); box-shadow: inset 0 0 0 1px var(--color-border-default); } 62%, 84% { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; } 88%, 100% { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; } }
@keyframes pr-n1 { 0%, 28% { opacity: 1; } 32%, 100% { opacity: 0; } } @keyframes pr-d1 { 0%, 28% { opacity: 0; } 32%, 100% { opacity: 1; } }
@keyframes pr-n2 { 0%, 58% { opacity: 1; } 62%, 100% { opacity: 0; } } @keyframes pr-d2 { 0%, 58% { opacity: 0; } 62%, 100% { opacity: 1; } }
@keyframes pr-n3 { 0%, 84% { opacity: 1; } 88%, 100% { opacity: 0; } } @keyframes pr-d3 { 0%, 84% { opacity: 0; } 88%, 100% { opacity: 1; } }
@keyframes pr-l1 { 0%, 22% { width: 0; } 30%, 100% { width: 100%; } }
@keyframes pr-l2 { 0%, 52% { width: 0; } 60%, 100% { width: 100%; } }
@keyframes pr-t1 { 0%, 28% { color: var(--color-text-primary); font-weight: 600; } 32%, 100% { color: var(--color-text-secondary); font-weight: 400; } }
@keyframes pr-t2 { 0%, 28% { color: var(--color-text-tertiary); } 32%, 58% { color: var(--color-text-primary); font-weight: 600; } 62%, 100% { color: var(--color-text-secondary); font-weight: 400; } }
@keyframes pr-t3 { 0%, 58% { color: var(--color-text-tertiary); } 62%, 84% { color: var(--color-text-primary); font-weight: 600; } 88%, 100% { color: var(--color-text-secondary); font-weight: 400; } }
/* fields fill in one after another, hold, then clear for the next loop */
@keyframes pr-v1 { 0%, 10% { opacity: 0; transform: translateY(2cqw); } 18%, 88% { opacity: 1; transform: none; } 96%, 100% { opacity: 0; } }
@keyframes pr-v2 { 0%, 26% { opacity: 0; transform: translateY(2cqw); } 34%, 88% { opacity: 1; transform: none; } 96%, 100% { opacity: 0; } }
@keyframes pr-v3 { 0%, 44% { opacity: 0; transform: translateY(2cqw); } 52%, 88% { opacity: 1; transform: none; } 96%, 100% { opacity: 0; } }
/* boxes tick in order, hold, then clear */
@keyframes pr-k1 { 0%, 14% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } 18%, 90% { background: var(--color-action-primary); box-shadow: inset 0 0 0 1px var(--color-action-primary); } 95%, 100% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } }
@keyframes pr-k2 { 0%, 34% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } 38%, 90% { background: var(--color-action-primary); box-shadow: inset 0 0 0 1px var(--color-action-primary); } 95%, 100% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } }
@keyframes pr-k3 { 0%, 54% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } 58%, 90% { background: var(--color-action-primary); box-shadow: inset 0 0 0 1px var(--color-action-primary); } 95%, 100% { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-control); } }
@keyframes pr-m1 { 0%, 14% { opacity: 0; } 18%, 90% { opacity: 1; } 95%, 100% { opacity: 0; } }
@keyframes pr-m2 { 0%, 34% { opacity: 0; } 38%, 90% { opacity: 1; } 95%, 100% { opacity: 0; } }
@keyframes pr-m3 { 0%, 54% { opacity: 0; } 58%, 90% { opacity: 1; } 95%, 100% { opacity: 0; } }
.pr-cards-wrap { container: pr-cards / inline-size; display: grid; gap: var(--space-3); justify-items: end; }
.pr-cards-wrap > .pr-cards { justify-self: stretch; }
/* North Star: the one accent-tinted surface on the page, so it reads first */
.pr-ns { display: grid; gap: var(--space-2); padding: var(--space-6); }
@container (min-width: 768px) { .pr-ns { padding: var(--space-8); } }
.pr-ns__label { margin: 0; display: flex; align-items: center; gap: var(--space-2); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-action-selected-text); }
.pr-ns__label .pm-icon { width: 16px; height: 16px; flex: none; }
.pr-ns__text { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); color: var(--color-text-primary); text-wrap: balance; }

/* Batch workflow (Fig. 1): six steps in a row from a 620px container, a list with details below that */
.pr-flow { container: pr-flow / inline-size; width: 100%; display: grid; gap: var(--space-5); }
.pr-flow template { display: none; }
.pr-flow__list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
.pr-flow__b { all: unset; box-sizing: border-box; display: grid; grid-template-columns: auto minmax(0, 1fr); align-items: center; gap: var(--space-1) var(--space-3); cursor: pointer; border-radius: var(--radius-sm); }
.pr-flow__b:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }
.pr-flow__n { display: grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; background: var(--color-bg-elevated); color: var(--color-text-primary); box-shadow: inset 0 0 0 1px var(--color-border-default); font: var(--weight-medium) var(--type-label) / 1 var(--font-sans); font-variant-numeric: tabular-nums; }
.pr-flow__b[aria-pressed="true"] .pr-flow__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 4px var(--ring, var(--color-bg-sunken)); }
/* Number for upcoming and current steps, a check once a step is behind the tour (like the solution stepper) */
.pr-flow__n em, .pr-flow__n strong { grid-area: 1 / 1; font-style: normal; }
.pr-flow__n strong { opacity: 0; }
.pr-flow__n strong { display: grid; place-items: center; } .pr-flow__n strong .pm-icon { width: 16px; height: 16px; }
.pr-flow__b.is-done .pr-flow__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 4px var(--ring, var(--color-bg-sunken)); }
.pr-flow__b.is-done .pr-flow__n em { opacity: 0; } .pr-flow__b.is-done .pr-flow__n strong { opacity: 1; }
.pr-flow__prog { display: none; }
@media (prefers-reduced-motion: no-preference) {
  .pr-flow__n, .pr-flow__n em, .pr-flow__n strong, .pr-flow__t { transition: background-color .35s ease, color .35s ease, box-shadow .35s ease, opacity .25s ease; }
}
.pr-flow__t { font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.pr-flow__d p { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
/* Risk: a filled, outlined box (warning tint + warning ring) with the label and icon, then the risk itself */
.pr-flow__risk { display: grid; gap: var(--space-1); align-content: start; padding: var(--space-3) var(--space-4); border-radius: var(--radius-sm); background: var(--color-state-warning-bg); box-shadow: inset 0 0 0 1px var(--color-state-warning); }
.pr-flow__d .pr-flow__risk { margin-top: var(--space-3); }
.pr-flow__rl { display: inline-flex; align-items: center; gap: var(--space-1); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-state-warning); }
.pr-flow__rl .pm-status__icon { width: 16px; height: 16px; margin: 0; flex: none; }
.pr-flow__rt { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); text-wrap: pretty; }
.pr-flow__d .pr-flow__rt { margin: 0; }
.pr-flow__bar { display: none; justify-content: flex-end; }
.pr-flow__d { padding-left: calc(32px + var(--space-3)); }

.pr-flow__note { display: none; }
@container pr-flow (min-width: 620px) {
  .pr-flow__list { grid-template-columns: repeat(6, minmax(0, 1fr)); gap: var(--space-2); position: relative; }
  .pr-flow__prog { display: block; position: absolute; z-index: 0; left: calc(100% / 12); top: 15.5px; width: 0; height: 2px; border-radius: 1px; background: var(--color-action-primary); pointer-events: none; }
  .pr-flow__s { z-index: 1; }
  .pr-flow__list::before { content: ""; position: absolute; left: calc(100% / 12); right: calc(100% / 12); top: 16px; height: 1px; background: var(--color-border-default); }
  .pr-flow__s { position: relative; }
  .pr-flow__b { grid-template-columns: minmax(0, 1fr); justify-items: center; text-align: center; width: 100%; padding: 0 var(--space-1); }
  .pr-flow__n { grid-row: auto; box-shadow: inset 0 0 0 1px var(--color-border-default), 0 0 0 4px var(--ring, var(--color-bg-sunken)); }
  .pr-flow__d { display: none; }
  .pr-flow__bar { display: flex; margin-top: calc(-1 * var(--space-2)); }
  .pr-flow__note { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 15rem); gap: var(--space-6); align-items: start; min-height: 7rem; padding: var(--space-4) var(--space-5); border-radius: var(--radius-md); background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }
  .pr-flow__note .pm-meta-text { margin: 0 0 var(--space-1); display: flex; align-items: center; gap: var(--space-1); }
}

/* Lists without numbers */
.cs-points--plain li { grid-template-columns: minmax(0, 1fr); }
/* Fig. 1: pain points with a note under the form */
.pr-pain { width: 100%; max-width: 640px; display: grid; gap: var(--space-5); justify-items: center; }
.pr-pain template { display: none; }
.pr-note { justify-self: stretch; min-height: 5.5rem; padding: var(--space-4) var(--space-5); }
.pr-note__t { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.pr-note__d { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
/* The paper is always light, so its annotations use the light-theme values of the same tokens in both themes */
.pr-paper { --color-action-selected-bg: var(--cobalt-50); --color-action-primary: var(--cobalt-500); --color-bg-inverse: var(--ink); --color-text-inverse: var(--paper); --color-text-on-accent: var(--white); --color-focus-ring: var(--cobalt-600); }
/* Fig. 2 markers use the annotation coral, like every other mockup annotation; the part they point to gets a light coral tint */
.pr-paper[data-active="1"] .crit { background: color-mix(in srgb, var(--color-annotation) 10%, transparent); box-shadow: inset 0 0 0 2px var(--color-annotation); }
.pr-paper[data-active="2"] td:nth-child(-n+2), .pr-paper[data-active="2"] th:nth-child(-n+2) { background: color-mix(in srgb, var(--color-annotation) 10%, transparent); }
.pr-pin:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }
.pr-pin[aria-pressed="true"] { transform: translate(-50%, -50%) scale(1.15); box-shadow: 0 0 0 0.6cqw #FBFAF6, 0 0 0 1cqw var(--color-annotation); }
@media (pointer: coarse) { .pr-pin::after { content: ""; position: absolute; inset: -10px; } }
/* Insights -> goals: one row per pair, the insight on a tint, an arrow, then the goal as a lifted card */
.pr-ig { container: pr-ig / inline-size; margin: var(--space-2) 0; display: grid; gap: var(--space-3); }
.pr-ig__head { display: none; }
.pr-ig__list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
.pr-ig__row { display: grid; gap: var(--space-2); justify-items: center; }
.pr-ig__row > div { justify-self: stretch; }
.pr-ig__in { padding: var(--space-5); display: grid; gap: var(--space-1); align-content: start; }
.pr-ig h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); letter-spacing: 0; color: var(--color-text-primary); }
.pr-ig__in p:not(.pr-ig__k), .pr-ig__goal .pm-card__summary { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.pr-ig__goal.pm-card--outlined, .pr-ig__goal.pm-card--outlined:hover { padding: var(--space-5); gap: var(--space-1); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }
.pr-ig__k { margin: 0 0 var(--space-1); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.pr-ig__arrow { color: var(--color-text-tertiary); transform: rotate(90deg); }
.pr-ig__arrow .pm-icon { width: 20px; height: 20px; }
@container pr-ig (min-width: 600px) {
  .pr-ig__head { display: grid; grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
  .pr-ig__row { grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr); align-items: stretch; gap: 0; }
  .pr-ig__arrow { align-self: center; transform: none; }
  .pr-ig__k { display: none; }
}

/* ===== Procense media: first-pass reconstructions (project art: Procense navy #1B2026 and blue #2483FF) ===== */
.pr-stage { display: grid; place-items: center; }
/* Paper form */
.pr-paper { position: relative; width: 100%; max-width: 640px; aspect-ratio: 8.5 / 6; container-type: inline-size; background: #FBFAF6; color: #2B2B2B; box-shadow: 0 1px 2px rgb(0 0 0 / 10%), 0 12px 32px rgb(0 0 0 / 10%); transform: rotate(-0.6deg); overflow: hidden; }
.pr-paper > div { position: absolute; inset: 0; padding: 5cqw; font-family: var(--font-sans); font-size: 2.1cqw; }
.pr-paper__t { margin: 0 0 2cqw; text-align: center; font-weight: 700; font-size: 3cqw; letter-spacing: .06em; }
.pr-paper__m { margin: 2cqw 0; }
.pr-paper table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: inherit; }
.pr-paper td, .pr-paper th { overflow-wrap: break-word; }
.pr-paper th, .pr-paper td { border: 1px solid #8A8A8A; padding: 1.1cqw 1cqw; text-align: left; font-weight: 400; height: 3.4cqw; }
.pr-paper th { background: #EFEDE6; }
.pr-paper th, .pr-paper td { color: #2B2B2B; }
.pr-paper .crit { color: #C62828; font-weight: 700; }
.pr-paper td { position: relative; }
.pr-pin { position: absolute; z-index: 1; transform: translate(-50%, -50%); padding: 0; border: 0; cursor: pointer; display: grid; place-items: center; width: 5cqw; height: 5cqw; border-radius: 50%; background: var(--color-annotation); color: var(--color-text-on-annotation); font: var(--weight-medium) 2.6cqw / 1 var(--font-sans); box-shadow: 0 0 0 0.6cqw #FBFAF6; }
"""

PT_CSS = """
/* ===== TL;DR view: five quick blocks (text left, visual right from a 900px column; stacked below) ===== */
.pr-tls { container: pr-tls / inline-size; display: grid; gap: var(--space-16); margin-top: var(--space-16); }
.pr-tl { display: grid; gap: var(--space-6); grid-template-columns: minmax(0, 1fr); }
@container pr-tls (min-width: 900px) { .pr-tl { grid-template-columns: 17rem minmax(0, 1fr); column-gap: var(--space-12); align-items: start; }
  .pr-tl--wide { grid-template-columns: minmax(0, 1fr); }
  .pr-tl--wide .pr-tl__txt { grid-template-columns: 17rem minmax(0, 36rem); column-gap: var(--space-12); }
  .pr-tl--wide .pr-tl__k, .pr-tl--wide .pr-tl__h { grid-column: 1; } .pr-tl--wide .pr-tl__p, .pr-tl--wide .pr-tl__more { grid-column: 2; }
  .pr-tl--wide .pr-tl__p { grid-row: 1 / span 2; align-self: end; } }
.pr-tl__txt { display: grid; gap: var(--space-3); align-content: start; }
.pr-tl__k { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.pr-tl__h { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); color: var(--color-text-primary); text-wrap: balance; }
.pr-tl__p { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }
.pr-tl__more { justify-self: start; display: inline-flex; align-items: center; gap: var(--space-1); margin-top: var(--space-1); }
.pr-tl__more .pm-icon { width: 16px; height: 16px; }
.pr-tl__col { container: pr-tlv / inline-size; min-width: 0; display: grid; gap: var(--space-4); align-content: start; }  /* the visual, plus any separate container under it */
.pr-tl__vis { container: pr-tlv / inline-size; min-width: 0; padding: var(--space-6); border-radius: var(--radius-lg); background: var(--color-bg-surface); }
/* The paper process, compact: six steps across from a 640px stage, three or two across below */
.pr-tlf { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-5) var(--space-4); grid-template-columns: repeat(2, minmax(0, 1fr)); }
@container pr-tlv (min-width: 420px) { .pr-tlf { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@container pr-tlv (min-width: 640px) { .pr-tlf { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
.pr-tlf li { display: grid; grid-template-rows: auto auto auto 1fr; gap: var(--space-1); align-content: start; }
.pr-tlf__n { position: relative; display: grid; place-items: center; width: 28px; height: 28px; margin-bottom: var(--space-2); border-radius: 50%; background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-default), 0 0 0 4px var(--color-bg-surface); font-family: var(--font-meta); font-size: var(--type-label); font-variant-numeric: tabular-nums; color: var(--color-text-primary); }
.pr-tlf__t > span { display: block; white-space: nowrap; }
.pr-tlf__t { margin: 0; min-height: calc(2 * var(--line-body-sm) * var(--type-body-sm)); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }  /* two lines for every title, so the risk badges line up */
.pr-tlf__who { margin: 0; white-space: nowrap; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.pr-tlf__r { display: inline-flex; align-items: center; gap: var(--space-1); justify-self: start; align-self: start; margin: var(--space-2) 0 0; padding: 2px var(--space-2); border-radius: var(--radius-sm); background: var(--color-state-warning-bg); box-shadow: inset 0 0 0 1px var(--color-state-warning); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-state-warning); white-space: nowrap; }
.pr-tlf__r svg { flex: none; width: 12px; height: 12px; margin: 0; }  /* drop the status icon's text-line offset so it centres in the badge */
/* The stepper's motion, as in Fig. 1: the line fills toward the next step, finished steps turn solid cobalt with a check,
   the current step is solid cobalt. The line only shows when all six steps share a row. */
.pr-tlfw { position: relative; }
.pr-tlf { position: relative; z-index: 1; }
.pr-tlf__track { position: absolute; z-index: 0; height: 2px; border-radius: 1px; background: var(--color-border-default); pointer-events: none; }
.pr-tlf__fill { display: block; width: 0; height: 100%; border-radius: 1px; background: var(--color-action-primary); }
.pr-tlf__n em, .pr-tlf__n strong { grid-area: 1 / 1; font-style: normal; }
.pr-tlf__n strong { display: grid; place-items: center; opacity: 0; } .pr-tlf__n strong .pm-icon { width: 14px; height: 14px; }
.pr-tlf li.is-on .pr-tlf__n, .pr-tlf li.is-done .pr-tlf__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 4px var(--color-bg-surface); }
.pr-tlf li.is-done .pr-tlf__n em { opacity: 0; } .pr-tlf li.is-done .pr-tlf__n strong { opacity: 1; }
@media (prefers-reduced-motion: no-preference) { .pr-tlf__n, .pr-tlf__n em, .pr-tlf__n strong { transition: background-color .35s ease, color .35s ease, box-shadow .35s ease, opacity .25s ease; } }
.pr-tlf__bar { display: flex; justify-content: flex-end; margin-top: var(--space-4); }
.pr-tlf__bar .pm-btn[hidden] { display: none; }
.pr-tlf__bp { display: contents; } .pr-tlf__bp[hidden] { display: none; }
/* Four goals: two by two from a 480px stage */
.pr-tlg { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); grid-template-columns: minmax(0, 1fr); }
@container pr-tlv (min-width: 480px) { .pr-tlg { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.pr-tlg .pm-card.pm-card--outlined, .pr-tlg .pm-card.pm-card--outlined:hover { padding: var(--space-4); gap: var(--space-2); cursor: default; }  /* outranks the shared .pr-card hover padding, so nothing moves */
.pr-tlg .pm-card--outlined, .pr-tlg .pm-card--outlined:hover, .pr-tlsc__note.pm-card--outlined, .pr-tlsc__note.pm-card--outlined:hover { box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }  /* static: no hover */
.pr-tlg .pm-card__title, .pr-tlg .pm-card__summary { padding-inline: 0; }
/* Sketches side by side, then the assumed / found panels from the Detailed view */
.pr-tls__sk { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-4); align-items: start; }
.pr-tls__sk img { display: block; width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; object-position: top; border-radius: var(--radius-sm); }  /* tops of the sketches, as previews */
.pr-tls__pair { margin: 0; }  /* its own container under the sketches, on the page background */
@container pr-tlv (min-width: 520px) { .pr-tls__pair { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
/* Final screens, one per row: the screen on the left, its note card on the right (stacked below a 640px stage) */
.pr-tlsc { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-6); }
.pr-tlsc li { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); align-items: center; }
@container pr-tlv (min-width: 640px) { .pr-tlsc li { grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: var(--space-6); } }
.pr-tlsc__img { min-width: 0; }
.pr-tlsc__note.pm-card.pm-card--outlined, .pr-tlsc__note.pm-card.pm-card--outlined:hover { flex-direction: row; padding: var(--space-4); gap: var(--space-2); cursor: default; }
.pr-tlsc__note .pm-card__title, .pr-tlsc__note .pm-card__summary { padding-inline: 0; }
.pr-tlsc__note .pm-card__title { font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
.pr-tl__q { margin: 0; }
.pr-tls__cta { margin: 0; }

/* Portrait screens: two by two from a 600px stage, stacked below; each cell opens in the lightbox */
/* the supporting screens, side by side from a 720px stage */
.pr-gp { container-type: inline-size; width: 100%; display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-6); }
@container (min-width: 600px) { .pr-gp { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-5); } }
.pr-gp__cap { margin: var(--space-3) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
@container (max-width: 599px) { .pr-gp .ts { max-width: 520px; } }
/* portrait: one screen at a time */
.pr-pts[data-ptabs] { display: flex; flex-direction: column; align-items: center; gap: var(--space-6); }
.pr-pts[data-ptabs] .pr-pt { max-width: 420px; align-self: center; }
.pr-pts[data-ptabs] .pr-pt[hidden] { display: none; }
.pr-ptabs { max-width: 100%; overflow-x: auto; }
.pr-ptabs .pm-tabs__tab[aria-pressed="true"] { background: var(--color-bg-elevated); box-shadow: var(--shadow-xs); color: var(--color-text-primary); }
.pr-pts { container-type: inline-size; width: 100%; display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-6); }
@container (min-width: 600px) { .pr-pts { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-6) var(--space-5); } }
.pr-pt { position: relative; min-width: 0; width: 100%; align-self: start; }
.pr-pt .pr-slabel { min-height: 32px; display: flex; align-items: center; margin-bottom: var(--space-3); }
.pr-pt > .pr-expand { top: 0; right: 0; }
@container (max-width: 599px) { .pr-pt .ts { max-width: 420px; } }
/* Web vs tablet slider sits on the figure stage */
.pr-stage .cs-ba__side p { max-width: 30ch; }
"""

PROCENSE = dict(page_title='Procense Case Study', out='procense/base.html', sections=SECTIONS, body=BODY, header=HEADER, tldr=TLDR,
                css=TS.CSS + CSS + BA_CSS + PT_CSS + PH.CSS, js=TS.JS + JS + BA_JS + PH.JS,
                hero=PH.html(), head_extra=PH.HEAD, tldr_after=tldr_story())

if __name__ == '__main__':
    print(len(C.render(PROCENSE)))
