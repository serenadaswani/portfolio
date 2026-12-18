"""Mensio case-study visuals, brought over from the older Mensio page (artifact 91d61863, 2026-11-30) and rebuilt
on Paper × Midnight: semantic tokens, Panel / Badge / Button / ImageFrame, Lucide icons, no literal colours.
Exceptions, as the design rules allow: the sticky notes are an illustration (state *-bg tints as paper colours).

Builders return markup; MP_CSS and MP_JS hold the styles and behaviour for all of them.
Everything moving has a Pause control (WCAG 2.2.2), stops off screen, and rests on a finished frame with reduced motion.
"""
from lib import I, _l

A = 'assets/'  # relative to mensio/index.html
KEYCLS, ONCLS = ' class="is-key"', ' class="is-on"'

def _pause(target):
    return (f'<div class="ms-ctl"><button type="button" class="pm-btn pm-btn--ghost pm-btn--sm" data-pause="{target}" aria-pressed="false">'
            f'<span data-pause-icon>{_l("pause")}</span><span data-pause-label>Pause</span></button></div>')

# ---------- What analysts told us: a board with two views, after the Apple case study's Round 1 board (same structure and
# sticky treatment, Mensio content). "Grouped" (default, works without JS): a picker of the four findings, one cluster
# shown (finding, what it meant, its notes). "Raw notes": every note, mixed, like the wall after the interviews; switching
# moves the notes between views (FLIP), no motion with reduced motion. Note colour = who said it (legend). ----------
# Notes are the analysts' own words from Serena's interview doc (two analysts on the analytics team; names kept off the page)
SPEAKERS = [('a', 'Analyst A'), ('b', 'Analyst B')]
CLUSTERS = [  # (finding, what it meant, notes, quote) — three strongest notes each (Serena, 2026-11-30)
    ('Follow-up questions were consistent', 'Date range, live vs. replay, competitors, asset breakdown. Customers rarely specified these upfront.', [
        ('a', '“Customers would email us with one sentence that usually just included the metric and TV program or brand.”'),
        ('a', '“We then have to follow up and ask for the date range, whether they want shoulder programming, whether they want live events…”'),
        ('a', '“Sometimes it is too complex or there are too many questions, so we have to hop on a call to clarify.”')], None),
    ('Analysts over-pulled data', 'To avoid missing something, they pulled extra and filtered it in Excel.', [
        ('a', '“Often we pull way more data than we eventually need because we are afraid to miss something.”'),
        ('a', '“We export more data than we need and manually filter out what we don’t need in Excel.”'),
        ('a', '“35% of the day is spent exporting the data and manually cleaning up the data exports.”')], None),
    ('Errors surfaced a month later', 'Finding a missing filter took about an hour, plus explaining the change to the customer.', [
        ('a', '“The bulk of the time is when we have to go back and add a metric about a month later.”'),
        ('a', '“Usually once in every three data requests.”'),
        ('a', '“Finding the reason or metric that we forgot takes a lot of reflection and discovery time (often around 1 hour).”')],
     ('There is no checklist, so you are trying to remember off the top of your head…', 'Analyst A')),
    ('Customers didn’t know the data model', 'Groupings and filters, such as programs vs. episodes, caused the most confusion.', [
        ('b', '“Understanding basic data groupings: Brands, Programs, Episodes, Asset Types, Logo Occurrences, Networks.”'),
        ('b', '“Users often don’t understand how to interpret the data when segmented in different ways.”'),
        ('a', '“Clients only get the Excel usually because they don’t know how to modify the chart.”')], None)]
RAW_ORDER = [4, 9, 0, 7, 2, 11, 5, 1, 10, 6, 3, 8]  # a mixed order for the raw view

def stickies():
    i, clusters, picks = 0, '', ''
    for k, (t, d, notes, qt) in enumerate(CLUSTERS):
        lis = ''
        for who, txt in notes:
            lis += (f'<li class="ms-st ms-st--{who}" data-st="{i}" style="--o:{RAW_ORDER.index(i)}"><span class="ms-st__k">{dict(SPEAKERS)[who]}</span>'
                    f'<span class="ms-st__t">{txt}</span></li>')
            i += 1
        picks += (f'<button type="button" class="ms-ins__b" aria-pressed="{"true" if k == 0 else "false"}" aria-controls="ms-cl-{k}" data-ins="{k}">'
                  f'<span class="pm-meta-text">Finding {k + 1}</span><span class="ms-ins__t">{t}</span></button>')
        qb = (f'<figure class="ms-cl__q"><span class="ms-cl__mark" aria-hidden="true">“</span><blockquote><p>{qt[0]}</p></blockquote>'
              f'<figcaption class="pm-meta-text">{qt[1]}</figcaption></figure>') if qt else ''
        clusters += (f'<section class="ms-cl" id="ms-cl-{k}" aria-label="{t}"><div class="ms-cl__head"><h4 class="ms-cl__t">{t}</h4><p class="ms-cl__d">{d}</p></div>{qb}'
                     f'<ul class="ms-cl__notes">{lis}</ul></section>')
    legend = ('<ul class="ms-board__legend" aria-label="Note colours">' + ''.join(
        f'<li><span class="ms-st__chip ms-st--{c}" aria-hidden="true"></span>{l}</li>' for c, l in SPEAKERS) + '</ul>')
    toggle = ('<div class="pm-tabs pm-tabs--segmented ms-seg2 ms-board__toggle" hidden><div class="pm-tabs__list" role="group" aria-label="Board view">'
              '<button type="button" class="pm-tabs__tab" aria-pressed="false" aria-controls="ms-board-view" data-view="raw">Raw notes</button>'
              '<button type="button" class="pm-tabs__tab" aria-pressed="true" aria-controls="ms-board-view" data-view="grouped">Grouped</button></div></div>')
    return (f'<div class="ms-board" data-board><div class="ms-board__bar">{legend}{toggle}</div>'
            '<div id="ms-board-view"><ul class="ms-board__raw" data-raw hidden aria-label="Raw notes"></ul>'
            f'<div class="ms-board__groups" data-groups><div class="ms-ins" role="group" aria-label="Choose a finding" hidden>{picks}</div>{clusters}</div></div></div>')

# ---------- What analysts told us, as a finding map (2026-12-10, Serena approved the sketch): the four findings side by side,
# each with its number, one key figure in the accent, and two trimmed quotes on paper-coloured notes (no outlines, square).
# "Raw notes" swaps in all twelve notes in full. Who said it = a small A / B on each note. Works without JS (grouped). ----------
FM = [  # (figure, what it counts, [(speaker, trimmed quote)])
    ('1 line', 'was all a typical request said', [
        ('a', '“One sentence that usually just included the metric and TV program or brand.”'),
        ('a', '“Too many questions, so we have to hop on a call to clarify.”')]),
    ('35%', 'of the day spent exporting and cleaning', [
        ('a', '“We pull way more data than we need because we are afraid to miss something.”'),
        ('a', '“We manually filter out what we don’t need in Excel.”')]),
    ('1 in 3', 'requests came back for rework', [
        ('a', '“We have to go back and add a metric about a month later.”'),
        ('a', '“Finding the metric that we forgot… often around 1 hour.”')]),
    ('6', 'data groupings to learn first', [
        ('b', '“Users often don’t understand how to interpret the data when segmented in different ways.”'),
        ('a', '“Clients only get the Excel because they don’t know how to modify the chart.”')])]

def _fm_note(who, txt):
    return (f'<li class="ms-fm__n"><span class="ms-fm__q">{txt}</span>'
            f'<span class="ms-fm__who" aria-label="{dict(SPEAKERS)[who]}" title="{dict(SPEAKERS)[who]}">{who.upper()}</span></li>')

def finding_map():
    cols = ''
    for k, ((t, _d, _notes, _qt), (fig, lab, picks)) in enumerate(zip(CLUSTERS, FM)):
        cols += (f'<li class="ms-fm__col" id="ms-cl-{k}" tabindex="-1"><h4 class="ms-fm__t">{t}</h4>'
                 f'<p class="ms-fm__stat"><span class="ms-fm__fig">{fig}</span><span class="ms-fm__lab">{lab}</span></p></li>')  # quotes live in Raw notes only (cut plan, 2026-12-10)
    allnotes = [n for c in CLUSTERS for n in c[2]]
    raw = ''.join(_fm_note(*allnotes[i]) for i in RAW_ORDER)
    toggle = ('<div class="ms-fm__tabs" role="group" aria-label="Board view" hidden>'
              '<button type="button" aria-pressed="true" data-fm-view="grouped">Grouped</button>'
              '<button type="button" aria-pressed="false" data-fm-view="raw">Raw notes</button></div>')
    return (f'<div class="ms-fm" data-fm><div class="ms-fm__bar"><p class="ms-fm__key">A, B: the two analysts</p>{toggle}</div>'
            f'<ol class="ms-fm__cols" data-fm-grouped>{cols}</ol>'
            f'<ul class="ms-fm__raw" data-fm-raw hidden aria-label="All twelve notes">{raw}</ul>'
            f'<button type="button" class="ms-fm__more" data-fm-more hidden>See all {len(allnotes)} notes →</button></div>')

# ---------- Related items, editorial (2026-12-10): columns under a rule, no icon tiles, no numbers ----------
def numbered(items):
    return ('<ul class="ms-nc">' + ''.join(f'<li><h4 class="ms-nc__t">{t}</h4><p class="ms-nc__d">{d}</p></li>' for t, d in items) + '</ul>')

# ---------- What we built, and why: each row is a short sequence on one thread, asked, then found, then built. Hollow stops
# for what came before, a filled accent stop and the largest type for what was built. Stop names show once, on the first row. ----------
BUILT_STEPS = ['Stakeholders asked', 'Interviews found', 'We built']
def built(rows):
    out = ''
    for t, d, asked, found in rows:
        stops = [(asked, ''), (found, ''), (t, d)]
        out += ('<li class="ms-br__row">' + ''.join(
            f'<div class="ms-br__s{" ms-br__s--built" if k == 2 else ""}" style="--k:{k}"><span class="ms-br__dot" aria-hidden="true"></span>'
            f'<p class="ms-br__k">{BUILT_STEPS[k]}</p>'
            + (f'<h4 class="ms-br__t">{txt}</h4><p class="ms-br__d">{dd}</p>' if k == 2 else f'<p class="ms-br__x">{txt}</p>') + '</div>'
            for k, (txt, dd) in enumerate(stops)) + '</li>')
    return f'<ol class="ms-br" aria-label="What we built, and why">{out}</ol>'

def callout(label, text=None):
    """Key statement callout (Panel --tonal --callout): a small label over an h4-size line. Used for the Insight and the Design goal.
    Pass a list of (label, text) pairs to stack several statements in one callout."""
    rows = label if text is None else [(label, text)]
    return ('<aside class="pm-panel pm-panel--tonal pm-panel--callout ms-qi">'
            + ''.join(f'<p class="ms-qi__k">{k}</p><p class="ms-qi__t">{t}</p>' for k, t in rows) + '</aside>')

def annotated(img, w, h, alt, notes, caption, pid, start=0):
    """An annotated screen, as on Procense's final screens: note cards (three across from a 720px stage) above the image,
    coral badges on the image; hovering either side lights up its partner. The expand button opens the shared Lightbox."""
    cards = ''.join(
        f'<li class="pm-card pm-card--outlined pr-card pr-note-card" data-ann-card="{i}"><span class="pr-mk pr-mk--key" aria-hidden="true">{start + i + 1}</span>'
        f'<div><h4 class="pm-card__title"><button type="button" class="pr-note-card__btn" data-ann-jump="{i}" aria-describedby="{pid}-{i}">{t}</button></h4>'
        f'<p class="pm-card__summary" id="{pid}-{i}">{d}</p></div></li>' for i, (t, d, x, y, *_) in enumerate(notes))
    def pin(i, note):
        t, x, y = note[0], note[2], note[3]
        if len(note) > 4:  # a spotlight: (x0, y0, x1, y1) in % of the screen; the rest of the screen dims while it is lit
            x0, y0, x1, y1 = note[4]
            return (f'<button type="button" class="pr-mk--btn ms-spot" data-ann="{i}" style="left:{x0}%;top:{y0}%;width:{round(x1 - x0, 2)}%;height:{round(y1 - y0, 2)}%" '
                    f'aria-label="Annotation {start + i + 1}: {t}" aria-describedby="{pid}-{i}"><span class="ms-spot__n">{start + i + 1}</span></button>')
        return (f'<button type="button" class="pr-mk pr-mk--btn" data-ann="{i}" style="left:{x}%;top:{y}%" aria-label="Annotation {start + i + 1}: {t}" aria-describedby="{pid}-{i}">{start + i + 1}</button>')
    pins = ''.join(pin(i, note) for i, note in enumerate(notes))
    return (f'<div class="pr-sfig ms-ann" data-ann-fig data-lb-item data-lb-caption="{caption}"><ol class="ms-ann__cards">{cards}</ol>'
            f'<div class="ms-pinwrap ms-ann__img"><img class="ms-shot" src="{img}" width="{w}" height="{h}" loading="lazy" alt="{alt}">{pins}'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand cs-expand" data-lb-open aria-label="View larger: {caption}">{I["expand"]}</button></div></div>')

def shot(src, w, h, alt):
    """A screen in a frame, with ImageFrame's expand button (shared Lightbox; caption from the figure)."""
    return (f'<div class="ms-pinwrap ms-shotwrap" data-lb-item data-lb-caption="{alt}"><img class="ms-shot" src="{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
            f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand cs-expand" data-lb-open aria-label="View larger">{I["expand"]}</button></div>')

def annotated_tabs(screens):
    """Several annotated screens behind one segmented toggle (one shows at a time); badges number on across screens.
    screens: [(tab label, img, w, h, alt, notes)]."""
    btns, panels, n = '', '', 0
    for i, (lab, img, w, h, alt, notes) in enumerate(screens):
        btns += f'<button type="button" class="pm-tabs__tab" aria-pressed="{"true" if i == 0 else "false"}" data-at="{i}"><span class="pm-meta-text">{i + 1}</span>{lab}</button>'
        panels += (f'<div class="ms-at__p" data-at-p="{i}"{"" if i == 0 else " hidden"}>' + annotated(img, w, h, alt, notes, f'{lab}: the old builder, annotated', f'at{i}', n) + '</div>')
        n += len(notes)
    return ('<div class="ms-at" data-at><div class="pm-tabs pm-tabs--segmented ms-seg2 ms-at__tabs"><div class="pm-tabs__list" role="group" aria-label="Old builder screen">'
            + btns + '</div></div>' + panels + '</div>')

OS_SHORT = {'Too many options': 'Too many', 'No sense of order': 'No order', 'Unchecked choices': 'No checks'}  # segment labels stay one line
def old_scroll(screens):
    """The old builder as a self-playing tour (Serena, 2026-12-14; a scroll-driven version was tried and replaced): one screen at a
    time, its problems marked in the solution's spec-callout language (ink dot on the UI, hairline leader, filled ink tag in the
    margin, from 1280px; dots only below). It plays through the five problems on its own (5s each, a story-style progress bar
    per problem, looping) while in view; Prev / Pause / Next and the bars move through by hand. Reduced motion starts paused.
    screens: [(label, img, w, h, alt, [(title, text, x, y, (x0, y0, x1, y1))])]."""
    shots, n, flat = '', 0, []
    for k, (lab, img, w, h, alt, notes) in enumerate(screens):
        tags, lis = '', ''
        for (t, d, x, y, box) in notes:
            x0, y0, x1, y1 = box
            dx, dy = x1, (round((y0 + y1) / 2, 2) if y1 - y0 < 30 else 30)
            tags += (f'<span class="ms-spec__t ms-spec__t--r ms-os__t" data-n="{n}" style="left:{dx}%;top:{dy}%">'
                     f'<i class="ms-spec__dot"></i><span class="ms-spec__lab">{t}</span></span>')
            lis += f'<li>{t}: {d}</li>'
            flat.append((k, t, d)); n += 1
        shots += (f'<div class="ms-os__shot" data-s="{k}" data-lb-item data-lb-caption="{lab}: the old builder"{"" if k == 0 else " hidden"}>'
                  f'<div class="ms-spec ms-os__spec"><div class="ms-spec__img ms-os__img"><img src="{img}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
                  f'<div class="ms-spec__tags" aria-hidden="true">{tags}</div>'
                  f'<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm pm-frame__expand cs-expand" data-lb-open aria-label="View larger: {lab}">{I["expand"]}</button></div></div>'
                  f'<ul class="ms-os__sr">{lis}</ul></div>')
    on1 = ' class="is-on"'
    labs = ''.join(f'<span data-sl="{k}"{on1 if k == 0 else ""}>{k + 1} · {s_[0]}</span>' for k, s_ in enumerate(screens))
    bars = ''.join(f'<button type="button" class="ms-os__bar" data-go="{i}" aria-label="Problem {i + 1}: {t}"><span class="ms-os__bl" aria-hidden="true">{OS_SHORT.get(t, t)}</span><i></i></button>'
                   for i, (k, t, d) in enumerate(flat))  # a caps label over each segment (after magnific.com's log-in carousel)
    now = ''.join(f'<div class="ms-os__nt{" is-on" if i == 0 else ""}" data-nt="{i}" data-ns="{k}"><p class="ms-os__nh"><b>{i + 1}</b>{t}</p><p class="ms-os__nd">{d}</p></div>'
                  for i, (k, t, d) in enumerate(flat))
    btn = lambda a, ic, lab: f'<button type="button" class="pm-btn pm-btn--secondary pm-btn--icon pm-btn--sm ms-os__b" data-{a} aria-label="{lab}">{ic}</button>'
    ctl = ('<div class="ms-os__ctl"><div class="ms-os__bars" role="group" aria-label="Problems">' + bars + '</div>'
           '<div class="ms-os__btns">'  # the labelled segments replace Prev / Next; Pause stays (WCAG 2.2.2)
           + f'<button type="button" class="pm-btn pm-btn--secondary pm-btn--icon pm-btn--sm ms-os__b" data-play aria-label="Pause">{_l("pause", "pm-icon ms-os__ip")}{_l("play", "pm-icon ms-os__ipl")}</button>'
           + '</div></div>')
    return (f'<div class="ms-os" data-os><p class="ms-os__where" aria-hidden="true">{labs}</p><div class="ms-os__shots">{shots}</div>'
            f'<div class="ms-os__now" aria-live="polite">{now}</div>{ctl}</div>')

# ---------- Customer groups: usage vs. self-trust ----------
# (name, subtitle, description, x %, y %, key group, share of users %): shares from Serena, 2026-12-01
GROUPS = [('Super users', '5–10 people', 'Live in Data Explorer, but still make mistakes they don’t know about.', 70, 12, False, 5),
          ('Power users', 'tweak dashboards', 'Tweak custom dashboards, but wouldn’t build a chart from scratch.', 57, 30, False, 30),
          ('High-involvement users', 'about 20 people', 'Settle for core modules and email the team every couple of weeks.', 55, 78, False, 15),
          ('New users &amp; requesters', 'often the budget owners', 'Need the most guidance, and are often the people who renew the contract.', 7, 88, True, 50)]
TIP_ABOVE = {3}  # group 4: its description sits above its label

def customer_map():
    """Each group sits by how often they use Mensio and how much they trust themselves; a soft circle behind its number
    shows its share of users (area to scale), and the subtitle states the share."""
    halos = ''.join(f'<span class="ms-map__halo{" is-key" if key else ""}" style="left:{x}%;top:{y}%;--d:{round(2.55 * pct ** .5, 2)}cqi"></span>'
                    for w, s, d, x, y, key, pct in GROUPS)
    dots = ''.join(
        f'<button type="button" class="ms-map__dot{" is-key" if key else ""}" style="left:{x}%;top:{y}%" data-desc="{d}"{" data-above" if i in TIP_ABOVE else ""} '
        f'aria-describedby="map-d{i}"><span class="ms-map__n">{i + 1}</span><span class="ms-map__lbl"><b>{w}</b><small>~{pct}% of users · {s}</small></span></button>'
        for i, (w, s, d, x, y, key, pct) in enumerate(GROUPS))
    key = '<ol class="ms-map__key">' + ''.join(
        f'<li{KEYCLS if key else ""}><span class="ms-map__n" aria-hidden="true">{i + 1}</span><div><b>{w}</b><small>~{pct}% of users · {s}</small>'
        f'<p id="map-d{i}">{d}</p></div></li>' for i, (w, s, d, x, y, key, pct) in enumerate(GROUPS)) + '</ol>'
    return ('<div class="ms-map"><div class="ms-map__area">'
            '<p class="ms-map__ax ms-map__ax--y"><span>Low</span><span class="ms-map__title">Trust in themselves</span><span>High</span></p>'
            f'<div class="ms-map__plot"><div class="ms-map__halos" aria-hidden="true">{halos}</div>{dots}<div class="pm-panel ms-map__tip" role="tooltip" hidden></div></div>'
            '<p class="ms-map__ax ms-map__ax--x"><span>Rarely</span><span class="ms-map__title">How often they use Mensio</span><span>Daily</span></p></div>'
            + key + '</div>')

# ---------- The stakeholders' left-to-right vision: a six-step wizard that steps itself ----------
WIZ = ['Chart type', 'Metrics', 'Data groupings', 'Date range', 'Filters', 'Schedule', 'Review']  # Serena, 2026-11-30
def wizard():
    """The stakeholders' left-to-right vision as a process, not a UI (Serena, 2026-11-30: don't give away the wizard):
    seven chevron segments that fill one after another, left to right, then loop. Below a 560px stage they stack as a list."""
    segs = ''.join(f'<li class="ms-lr__seg"><span class="ms-lr__n"><b>{i + 1}</b>{_l("check")}</span><span class="ms-lr__lab">{t}</span></li>' for i, t in enumerate(WIZ))
    return ('<div class="ms-lr" data-wiz><ol class="ms-lr__steps" aria-label="The flow stakeholders asked for, left to right: ' + ', '.join(WIZ) + '">'
            + segs + '</ol>' + _pause('wiz') + '</div>')

# ---------- Navigating the mess: each key turn as one wireframe that animates from what we explored to what shipped ----------
# One visual language for all three (Serena, 2026-11-30): the same dialog, option cards, vertical stepper and skeleton bars,
# sized in em from the stage width. The part that changes is outlined in annotation coral. CSS keyframes on one 8s loop
# (explored holds, changes, final holds, resets); a state label reads Explored → Final in step. Pause/Play under the three
# (WCAG 2.2.2); they rest off screen; reduced motion shows the final state.
def _radio(on=False): return f'<span class="ms-wf__r{" is-on" if on else ""}"></span>'
def _opt(t, s, on=False, cls='', extra=''): return f'<div class="ms-wf__box{cls}">{_radio(on)}<div><p class="ms-wf__t">{t}</p><p class="ms-wf__s">{s}</p>{extra}</div></div>'
def _bars(*ws): return ''.join(f'<span class="ms-wf__bar" style="width:{w}%"></span>' for w in ws)
def _head(title, sub): return f'<p class="ms-wf__h">{title}</p><p class="ms-wf__s ms-wf__sub">{sub}</p>'
def _vs(i, label, cls='', num=''):
    return f'<div class="ms-wf__vs{cls}"><span class="ms-wf__nd">{num or i}</span><span>{label}</span></div>'

def _scene_paths():
    # the chooser is a modal, so the page sits dimmed behind it (Serena, 2026-12-14)
    page = f'<div class="ms-wf__page"><div class="ms-wf__pbar"><b>mensio</b></div><div class="ms-wf__pbody">{_bars(30)}<div class="ms-wf__chartph"></div></div><span class="ms-wf__dim ms-wf__dim--on"></span></div>'
    return page + (f'<div class="ms-wf__win ms-wf__win--top">{_head("Create New Chart", "Chart setup")}<p class="ms-wf__t ms-wf__q">How would you like to create this chart?</p>'
            f'<div class="ms-wf__g2">{_opt("Guided Setup", "Step-by-step guidance", True)}{_opt("Preset Templates", "Start from a common question")}</div>'
            f'<div class="ms-a-out ms-a-out--box">{_opt("Custom Build", "Pick any metrics, groupings and filters", cls=" ms-wf__box--hi")}</div></div>')

FIVE = ['Metrics', 'Date range', 'Data grouping', 'Filters', 'Review']
def _pbar(extra=''): return f'<div class="ms-wf__pbar"><b>mensio</b>{extra}{_bars(8, 8)}</div>'
def _scene_modal():
    """Explored: a full-page wizard. Final: the page clears to its header, dims, and the wizard opens as a modal."""
    hs = ''.join(f'<span class="ms-wf__hs"><span class="ms-wf__nd{" is-on" if i == 0 else ""}">{i + 1}</span>{l}</span>' for i, l in enumerate(FIVE))
    cards = ''.join(f'<div class="ms-wf__box ms-wf__box--col">{_bars(60, 85)}</div>' for _ in range(4))
    page = (f'<div class="ms-wf__page">{_pbar()}'
            f'<div class="ms-wf__pbody ms-a-fade"><p class="ms-wf__h">New chart</p><div class="ms-wf__hstep">{hs}</div><div class="ms-wf__g2">{cards}</div></div>'
            '<span class="ms-wf__dim ms-a-dim"></span></div>')
    steps = ''.join(_vs(i + 1, l, ' is-on' if i == 0 else '') for i, l in enumerate(FIVE))
    modal = (f'<div class="ms-wf__win ms-wf__win--modal ms-a-pop">{_head("Create New Chart", "Guided Setup · Table")}'
             f'<div class="ms-wf__split"><div class="ms-wf__vstep">{steps}</div><div class="ms-wf__pane">{_bars(55, 90, 75, 82, 40)}</div></div></div>')
    return page + modal

def _scene_six():
    """A modal over the page (header and all, dimmed). The Schedule step lifts out of the stepper and travels up into the
    page header as Schedule Report; Review renumbers from 6 to 5."""
    labels = ['Metrics', 'Date range', 'Data grouping', 'Filters']
    steps = ''.join(_vs(i + 1, l, ' is-done') for i, l in enumerate(labels))
    steps += f'<div class="ms-a-out ms-a-out--step">{_vs(5, "Schedule", " is-on ms-wf__vs--hi")}</div>'
    steps += ('<div class="ms-wf__vs ms-wf__vs--rv"><span class="ms-wf__vsbg ms-a-in"></span>'
              '<span class="ms-wf__nd"><span class="ms-wf__ndbg ms-a-in"></span><span class="ms-a-fade">6</span><span class="ms-a-in ms-wf__ndw">5</span></span><span>Review</span></div>')
    page = f'<div class="ms-wf__page"><div class="ms-wf__pbar"><b>mensio</b></div><div class="ms-wf__pbody">{_bars(30)}<div class="ms-wf__chartph"></div></div><span class="ms-wf__dim ms-wf__dim--on"></span></div>'
    dlg = (f'<div class="ms-wf__win ms-wf__win--six">{_head("Create New Chart", "Guided Setup · Table")}'
           f'<div class="ms-wf__split"><div class="ms-wf__vstep">{steps}</div><div class="ms-wf__pane"><p class="ms-wf__t ms-wf__swap"><span class="ms-a-fade">Schedule</span><span class="ms-a-in">Review</span></p>{_bars(80, 64, 88, 50, 72)}</div></div></div>')
    fly = f'<span class="ms-wf__flybox"><span class="ms-wf__fly ms-a-fly" data-fly>{_l("calendar")}<span>Schedule Report</span></span></span>'
    return page + dlg + fly

TURNS = [('paths', 'Three separate flows', 'Three paths became two', 'Custom folded into Guided Setup as “Frequently Selected Options.”', _scene_paths,
          'Create New Chart with three options, Guided Setup, Preset Templates and Custom Build; Custom Build fades away, leaving two.'),
         ('modal', 'Full-page wizard', 'The wizard became a modal', 'Create and edit a chart in one flow, without leaving the chart.', _scene_modal,
          'A full-page chart wizard clears to its header, the page dims, and the same five steps open in a modal.'),
         ('six', 'Six-step flow', 'Six steps became five', 'Scheduling moved to the nav bar, so the modal stays on building a chart.', _scene_six,
          'A six-step wizard in a modal; the Schedule step lifts out and moves up into the page header as Schedule Report, and Review becomes step 5.')]

EX_TABS = ['Two paths', 'A modal', 'Five steps']  # tab labels for the three key turns

def explore(n0):
    """Three rows: an animated, reconstructed wireframe (explored → final) and the key turn beside it. n0 = first figure number."""
    tabs = ''.join(f'<button type="button" class="pm-tabs__tab" aria-pressed="{"true" if i == 0 else "false"}" data-at="{i}"><span class="pm-meta-text">{i + 1}</span>{EX_TABS[i]}</button>'
                   for i in range(len(TURNS)))
    out = ('<div class="ms-exs ms-at" data-exs data-at><div class="pm-tabs pm-tabs--segmented ms-seg2 ms-at__tabs"><div class="pm-tabs__list" role="group" aria-label="Key turn">'
           + tabs + '</div></div>')
    for i, (key, label, t, d, scene, alt) in enumerate(TURNS):
        out += (f'<figure class="ms-ex ms-at__p" data-at-p="{i}"{"" if i == 0 else " hidden"}><div class="ms-ex__fig"><div class="pm-frame__stage ms-ex__stage">'
                f'<div class="ms-ex__top"><span class="ms-ex__state" aria-hidden="true"><span class="ms-ex__s1">Explored</span><span class="ms-ex__s2">Final</span></span>'
                f'<span class="pm-badge pm-badge--meta">Reconstructed</span></div>'
                f'<div class="ms-ex__wf"><div class="ms-wf ms-wf--{key}" role="img" aria-label="{alt}">{scene()}</div></div></div>'
                f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n0 + i:02d}</span><span>{label}: explored, then final.</span></figcaption></div>'
                f'<div class="ms-ex__txt"><p class="pm-meta-text">Key turn {i + 1}</p><h3 class="cs-h4">{t}</h3><p>{d}</p></div></figure>')
    return out + '</div>' + _pause('exs')

def explore_bento(n0):
    """Navigating the mess as a bento (Serena, 2026-12-14: more visible than tabs): the first key turn as one long cell
    (wireframe beside its text), the other two as equal cells below (wireframe over text). Same animated wireframes, one Pause."""
    out = '<div class="ms-exs ms-exb" data-exs>'
    for i, (key, label, t, d, scene, alt) in enumerate(TURNS):
        out += (f'<figure class="ms-exb__c ms-exb__c--{"long" if i == 0 else "half"}"><div class="ms-exb__media">'
                f'<div class="ms-ex__top"><span class="ms-ex__state" aria-hidden="true"><span class="ms-ex__s1">Explored</span><span class="ms-ex__s2">Final</span></span>'
                f'<span class="pm-badge pm-badge--meta">Reconstructed</span></div>'
                f'<div class="ms-ex__wf"><div class="ms-wf ms-wf--{key}" role="img" aria-label="{alt}">{scene()}</div></div></div>'
                f'<figcaption class="ms-exb__txt"><span class="pm-frame__index">Fig. {n0 + i:02d}</span><h3 class="ms-exb__h">{t}</h3><p>{d}</p></figcaption></figure>')
    return out + '</div>' + _pause('exs')

# ---------- The thesis (Serena, 2026-12-14; round 3): a typical request, the questions an analyst always had to ask, and the
# Guided Setup step that now asks each. Built as aligned rows: a request bracket (one spine, equal ticks) into the questions, and
# from one fixed column equal straight connectors into a Mensio-blue Guided Setup panel (the two filter questions curve into one
# Filters row). One family (Instrument Sans) plus the page's caps labels. Draws itself once in view; a stacked list below 640px. ----------
THESIS_Q = [('Which metrics?', 0), ('Over what dates?', 1), ('Broken out by asset or network?', 2), ('Live or replay?', 3), ('Against which competitors?', 3)]
THESIS_S = ['Metrics', 'Date range', 'Data grouping', 'Filters']
def thesis():
    W, H = 760, 300
    qy = [92, 136, 180, 224, 268]
    sy = [92, 136, 180, 246]
    sp, qx, cx0, px = 212, 236, 476, 556    # bracket spine, questions, connector start, panel left
    nx = px + 24                             # node x
    svg = (f'<svg class="ms-th__svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ms-th-t"><title id="ms-th-t">A typical one-line request '
           'leads to the five questions an analyst always had to ask; each connects to the Guided Setup step that now asks it.</title>')
    svg += f'<rect class="ms-th__panel" x="{px}" y="0" width="{W - px}" height="{H}" rx="14"/>'
    svg += (f'<text class="ms-th__k" data-k="0" x="0" y="44">A typical request</text><text class="ms-th__k" data-k="1" x="{qx}" y="44">What the analyst had to ask</text>'
            f'<text class="ms-th__k ms-th__k--gs" data-k="2" x="{nx}" y="44">Guided Setup asks</text>')
    req = ['“Can you send me a chart', 'of how Brand A did on', 'Monday Night Football?”']
    cy = qy[2]
    svg += f'<text class="ms-th__req" data-req x="0" y="{cy - 22 + 5}">' + ''.join(
        f'<tspan x="0" dy="{0 if i == 0 else 22}">{t}</tspan>' for i, t in enumerate(req)) + '</text>'
    # Lines (Serena, 2026-12-14: cleaner): one style, orthogonal runs with the same 8px rounded corner everywhere.
    # Each question gets one route from the request (they share the trunk, so the draw-in branches out like a tree);
    # connectors run straight, and the two Filters questions elbow into their one row.
    R = 8
    def elbow(x0, y0, xm, y1, x1, x2):  # x0,y0 -> across to xm, turn, down/up to y1, turn, across to x2 (x1 unused)
        if y0 == y1: return f'M{x0},{y0} H{x2}'
        d = 1 if y1 > y0 else -1
        return (f'M{x0},{y0} H{xm - R} Q{xm},{y0} {xm},{y0 + d * R} V{y1 - d * R} Q{xm},{y1} {xm + R},{y1} H{x2}')
    xm = px - 26                             # where the Filters elbows turn, just short of the panel
    for i, (q, si) in enumerate(THESIS_Q):
        y = qy[i]; y1 = sy[si]
        route = elbow(sp - 20, cy, sp, y, None, qx - 12)
        svg += f'<path class="ms-th__ln" style="--i:{2 + i}" pathLength="1" d="{route}"/>'
        svg += f'<text class="ms-th__q" style="--i:{i}" x="{qx}" y="{y + 5}" data-q="{i}">{q}</text>'
        d = elbow(cx0, y, xm, y1, None, nx)
        svg += f'<path class="ms-th__ln ms-th__ln--to" style="--i:{7 + i}" pathLength="1" data-to="{i}" data-si="{si}" d="{d}"/>'
        # blue overlays the hover trace draws: request -> this question, and this question -> its step
        svg += f'<path class="ms-th__ov" pathLength="1" data-r="{i}" d="{route}"/>'
        svg += f'<path class="ms-th__ov" pathLength="1" data-c="{i}" d="{d}"/>'
    for j, st in enumerate(THESIS_S):
        svg += f'<circle class="ms-th__node" style="--i:{j}" cx="{nx}" cy="{sy[j]}" r="4" data-node="{j}"/>'
        svg += f'<text class="ms-th__s" style="--i:{j}" x="{nx + 16}" y="{sy[j] + 5}" data-step="{j}">{st}</text>'
    # hover targets: one band per question (question to panel edge), one per step (several rows for Filters)
    for i in range(len(THESIS_Q)):
        svg += f'<rect class="ms-th__hit" data-row="{i}" x="{qx - 12}" y="{qy[i] - 22}" width="{px - qx + 12}" height="44"/>'
    for j in range(len(THESIS_S)):
        rows = ','.join(str(i) for i, (_, si) in enumerate(THESIS_Q) if si == j)
        svg += f'<rect class="ms-th__hit" data-row="{rows}" x="{px}" y="{sy[j] - 22}" width="{W - px}" height="44"/>'
    svg += '</svg>'
    lst = ('<div class="ms-th__list"><p class="ms-th__k2">A typical request</p><p class="ms-th__lreq">“Can you send me a chart of how Brand A did on Monday Night Football?”</p>'
           '<p class="ms-th__k2 ms-th__k2--two"><span>What the analyst had to ask</span><span>Guided Setup asks</span></p><ol>'
           + ''.join(f'<li><span class="ms-th__lq">{q}</span><span class="ms-th__ls">{THESIS_S[si]}</span></li>' for q, si in THESIS_Q) + '</ol></div>')
    return f'<figure class="ms-th" data-thesis>{svg}{lst}</figure>'

# ---------- The solution: seven decisions, each with a crop of the real screen ----------
SEG = ['Preset or Guided Setup', 'Metrics', 'Date Range', 'Data Grouping', 'Filters', 'Review &amp; Fetch']
CROP_K = 1200 / 2880  # each crop is a 2x region of a 2880-wide export, shown as if the screen were 1200px wide: one scale for every card
def _crop(name, w2x, h2x):
    return (f'screens/{name}.webp', w2x, h2x)

BENTO = [  # area, title, text, crop (image, 2x width, 2x height), alt, findings behind it (1-based)
    ('hero', 'Presets for common questions', 'Six presets answer the requests analysts got most, from season totals to scatterplots.',
     _crop('bento-presets', 1411, 946), 'Create New Chart with Preset Templates selected and the list of presets', [1]),
    ('side', 'Smart defaults', 'Picking a metric group pre-selects its most-used metrics, so nobody over-pulls to be safe.',
     _crop('bento-defaults', 1574, 622), 'Guided Setup Metrics step with pre-selected metric pills and TV Sponsorship [Visual] selected', [2]),
    ('strip', 'Guardrails in the copy', 'Tooltips explain the trade-off before customers make a choice.',
     _crop('bento-guardrails', 1574, 564), 'Tooltip on TV Sponsorship [Visual & Verbal] noting it limits access to certain visual and verbal metrics', [3, 4]),
    ('pairw', 'Chart types beyond tables', 'Scatterplots and heatmaps, which analysts had never built for clients.',
     _crop('bento-chart-types', 1411, 377), 'Chart Style options including Stacked Bar, Horizontal Bar, Scatterplot and Heatmap', []),
    ('pairn', 'A Seasons date picker', 'Pick a league and a year, and the start and end dates fill in.',
     _crop('bento-seasons', 873, 348), 'League and Season dropdown with the start date filled in', [1])]

def _from(ns):
    """'From Finding n' chips: each opens that finding on the analyst board."""
    if not ns: return ''
    return ('<p class="ms-bc__from"><span class="pm-meta-text">From</span>'
            + ''.join(f'<a class="pm-badge ms-bc__chip" href="#interviews" data-goto-ins="{n - 1}">Finding {n}</a>' for n in ns) + '</p>')
def _top(num, ns): return ''  # cut plan (2026-12-10): no numbers or 'From Finding' chips; title and screen only

def bento():
    seg = ('<ol class="ms-seg-steps" aria-label="Six steps: ' + ', '.join(s.replace('&amp;', '&') for s in SEG) + '">'
           + ''.join(f'<li><span class="ms-seg-steps__bar"><i></i></span><span class="ms-seg-steps__lab">{s}</span></li>' for s in SEG) + '</ol>')
    cells = (f'<article class="pm-panel ms-bc ms-bc--wide"><header>{_top("01", [1])}<h4>One path from question to chart</h4></header>{seg}</article>')
    for k, (area, t, d, (img, cw, ch), alt, ns) in enumerate(BENTO):
        cells += (f'<article class="pm-panel ms-bc ms-bc--{area}"><header>{_top(f"{k + 2:02d}", ns)}<h4>{t}</h4></header>'
                  f'<div class="ms-bc__fr"><img src="{A}{img}" alt="{alt}" loading="lazy" decoding="async" width="{cw}" height="{ch}" '
                  f'style="width:{round(cw * CROP_K)}px"></div></article>')
    return f'<div class="ms-bento-wrap"><div class="ms-bento" data-bento>{cells}</div></div>' + _pause('bento')

# Spec callouts on the solution crops: (x %, y % of the crop, side the tag sits on, what the decision is). DRAFT copy.
# The dot sits in the clear space just right of what it names, never on it (Serena, 2026-12-15).
SPECS = {
    'hero': [(98, 16.2, 'r', 'Chart type named upfront'), (59.6, 42.8, 'r', 'An example before committing')],
    'side': [(92.3, 19.3, 'r', 'Pre-selected, one tap to remove'), (72.2, 89.5, 'r', 'Asked as a question, not a category')],
    'strip': [(98.5, 13, 'r', 'Trade-off, upfront'), (98.5, 32.4, 'r', 'Only where a choice limits others')],
    'pairw': [(97.95, 40, 'r', 'Icons preview the shape'), (97.95, 78, 'r', 'New for clients: scatter, heatmap')],
}

def features():
    """The six design decisions as alternating rows (Serena, 2026-12-14, after bradleyziffer.com): a screen on a soft plate
    beside its title and one line, the sides swapping row by row; stacked on narrow screens."""
    seg = ('<ol class="ms-seg-steps" aria-label="Six steps: ' + ', '.join(s.replace('&amp;', '&') for s in SEG) + '">'
           + ''.join(f'<li><span class="ms-seg-steps__bar"><i></i></span><span class="ms-seg-steps__lab">{s}</span></li>' for s in SEG) + '</ol>')
    # four rows (Serena, 2026-12-14): 'One path' and 'Seasons' are steps in Step by step, so they show there only
    rows = []
    for area, t, d, (img, cw, ch), alt, ns in BENTO:
        if area == 'pairn': continue
        im = f'<img src="{A}{img}" alt="{alt}" loading="lazy" decoding="async" width="{cw}" height="{ch}">'
        sp = SPECS.get(area)
        if sp:  # spec callouts (Serena, 2026-12-14, after byclaireli.com): tags with leader lines name the decision on the UI
            tags = ''.join(f'<span class="ms-spec__t ms-spec__t--{side}" style="left:{x}%;top:{y}%;--i:{k}"><i class="ms-spec__dot"></i>'
                           f'<span class="ms-spec__lab">{txt}</span></span>' for k, (x, y, side, txt) in enumerate(sp))
            lst = '<ul class="ms-spec__list">' + ''.join(f'<li>{txt}</li>' for x, y, side, txt in sp) + '</ul>'
            im = f'<div class="ms-spec" data-spec><div class="ms-spec__img">{im}<div class="ms-spec__tags" aria-hidden="true">{tags}</div></div></div>{lst}'
        rows.append((im, t, d))
    return ('<div class="ms-feats">' + ''.join(
        f'<article class="ms-feat"><div class="ms-feat__media">{m}</div><div class="ms-feat__txt"><h3 class="ms-feat__h">{t}</h3><p>{d}</p></div></article>'
        for m, t, d in rows) + '</div>')

# ---------- Guided Setup, step by step (Serena, 2026-11-30): the whole path from question to chart on the real screens.
# Numbered tabs with a progress track; plays through while in view unless paused; arrow keys move between steps.
# Steps without an export yet show a labelled placeholder. ----------
WALK = [  # screen (None = export to come), tab label, what the customer decides there
    ('new-choose-path', 'Choose a path', 'Preset Templates for recurring questions, or Guided Setup for everything else.'),
    ('new-metrics', 'Metrics', 'Pick a metric group; its usual metrics come pre-selected.'),
    ('new-date-range', 'Date range', 'Type dates, pick a preset range, or choose a league and season.'),
    ('walk-data-grouping', 'Data grouping', 'Choose how the data is broken out; the most common groupings come first.'),
    ('walk-filters', 'Filters', 'Narrow the data, with each filter explaining what it includes and leaves out.'),
    ('new-review', 'Review', 'Check every choice in one place, and edit any step, before fetching the data.'),
    ('new-chart', 'Your chart', 'A live chart with its own filters, not a one-off Excel file.')]
WALK_ALT = {'new-choose-path': 'Create New Chart: Guided Setup or Preset Templates, then a chart style', 'new-metrics': 'Guided Setup’s Metrics step',
            'new-date-range': 'Guided Setup’s Date Range step with presets and a league and season picker', 'new-review': 'Guided Setup’s Review step',
            'new-chart': 'The finished table with its own filters',
            'walk-data-grouping': 'Guided Setup’s Data Grouping step: frequently selected groupings as checkboxes, other options below',
            'walk-filters': 'Guided Setup’s Filters step: frequently selected filters, each with a line explaining what it does'}

# ---------- Step by step (Serena, 2026-12-01): a step rail like Guided Setup's own stepper beside the screen.
# Watch (default): the prototype video, muted and looping; the rail and caption follow it, and a step jumps the video there.
# Explore: the same steps as stills with coral hotspots; a hotspot opens a short note. Reduced motion starts in Explore. ----------
SG_STARTS = [0, 14.92, 19.51, 23.84, 28.24, 32.64, 34.74]  # seconds where each step begins in prototype.mp4
SG_SPOTS = [  # per step: (x %, y % of the still, title, note)
    [(26.1, 43.3, 'Two ways in', 'Guided Setup for anything; presets for the common questions.'),
     (26.1, 59.8, 'Chart first', 'Picking the chart type first means later steps only show what fits.')],
    [(31.0, 13.6, 'Usual metrics, pre-selected', 'Choosing a group fills in its most-used metrics.'),
     (83.1, 50.5, 'Guardrails in context', 'An info tip explains a trade-off before you choose.')],
    [(31.9, 39.2, 'Quick ranges', 'Common ranges are one click.'),
     (36.0, 63.8, 'Seasons', 'Pick a league and season, and the dates fill in.')],
    [(31.0, 45.4, 'Most common first', 'Frequent groupings sit on top; the rest fold away.'),
     (70.0, 49.1, 'Definitions inline', 'Info tips explain what each grouping means.')],
    [(31.0, 24.7, 'Every choice in view', 'Each filter joins the pills at the top.'),
     (34.1, 81.3, 'Rules in the copy', 'The Teams filter says how to avoid double-counting.')],
    [(79.2, 44.6, 'Edit any step', 'Jump back to fix one step without starting over.')],
    [(3.1, 21.6, 'Filters stay live', 'Change brands, teams or dates right on the chart.'),
     (56.0, 2.9, 'Shortcuts', 'Add to Dashboard, Schedule Report and Duplicate are one click away.')]]

def guided_steps():
    rail = ''.join(
        f'<li><button type="button" class="ms-sg__step" data-sg-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<span class="ms-sg__n"><b>{i + 1}</b>{_l("check")}</span><span class="ms-sg__lab">{lab}</span></button></li>' for i, (k, lab, d) in enumerate(WALK))
    shots = ''
    for i, (k, lab, d) in enumerate(WALK):
        spots = ''.join(
            f'<button type="button" class="pr-mk pr-mk--btn ms-sg__hs" style="left:{x}%;top:{y}%" data-hs aria-expanded="false" aria-controls="sg-n{i}-{j}" aria-label="{t}">{j + 1}</button>'
            f'<div class="pm-panel ms-sg__note{" ms-sg__note--l" if x > 55 else ""}" id="sg-n{i}-{j}" role="note" style="left:{x}%;top:{y}%" hidden><b>{t}</b>{n}</div>'
            for j, (x, y, t, n) in enumerate(SG_SPOTS[i]))
        shots += (f'<div class="ms-sg__shot" data-sg-shot="{i}"{"" if i == 0 else " hidden"}>'
                  f'<img src="{A}screens/{k}.webp" alt="{WALK_ALT[k]}" width="1440" height="1024" loading="lazy">{spots}</div>')
    caps = ''.join(f'<template data-sg-cap>{d}</template>' for k, lab, d in WALK)
    labs = ''.join(f'<template data-sg-lab>{lab}</template>' for k, lab, d in WALK)
    return ('<div class="ms-sg" data-sg data-starts="' + ','.join(map(str, SG_STARTS)) + '">' + caps + labs +
            '<div class="ms-sg__top"><div class="pm-tabs pm-tabs--segmented ms-seg2"><div class="pm-tabs__list" role="group" aria-label="View">'
            '<button type="button" class="pm-tabs__tab" aria-pressed="true" data-sg-mode="watch">Watch</button>'
            '<button type="button" class="pm-tabs__tab" aria-pressed="false" data-sg-mode="explore">Explore</button></div></div>'
            f'<div class="ms-sg__acts"><button type="button" class="pm-btn pm-btn--ghost pm-btn--sm" data-sg-play aria-pressed="false">{_l("pause")}<span>Pause</span></button>'
            f'<button type="button" class="pm-btn pm-btn--ghost pm-btn--icon pm-btn--sm" data-sg-full aria-label="View full screen" title="View full screen">{_l("maximize-2")}</button></div></div>'
            f'<div class="ms-sg__body"><ol class="ms-sg__rail" aria-label="Guided Setup steps">{rail}</ol><div class="ms-sg__stage">'
            f'<div class="ms-sg__watch"><video class="ms-sg__video" muted playsinline loop preload="metadata" poster="{A}screens/prototype-poster.webp" '
            f'aria-label="Prototype: building a chart in Guided Setup, from Create to the finished table"><source src="{A}prototype.mp4" type="video/mp4"></video></div>'
            f'<div class="ms-sg__explore" hidden>{shots}</div>'
            f'<p class="ms-sg__cap" aria-live="polite"><b>Step 1 · {WALK[0][1]}.</b> {WALK[0][2]}</p></div></div></div>')

MP_CSS = r"""
/* ===== Mensio visuals (mensio_parts.py), rebuilt on tokens ===== */
.ms-ctl { display: flex; justify-content: flex-end; margin-top: var(--space-3); }
.ms-ctl .pm-icon { width: 14px; height: 14px; }

/* Finding map (replaces the sticky board on the page): four findings side by side, a rule over each, one figure in the
   accent, notes on the paper-plate colour with square corners and no outline; Raw notes shows all twelve, three across. */
.ms-fm { container: msfm / inline-size; --fm-note: var(--lb-plate, #F0EEE9); }
.ms-fm__bar { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: var(--space-3) var(--space-6); margin-bottom: var(--space-6); }
.ms-fm__key, .ms-fm__k, .ms-fm__tabs button, .ms-fm__more { font: 400 11px/1.5 "Instrument Sans", var(--font-body), sans-serif; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); }
.ms-fm__key { margin: 0; }
.ms-fm__tabs { display: flex; gap: var(--space-8); margin-left: auto; } .ms-fm__tabs[hidden] { display: none; }
.ms-fm__tabs button, .ms-fm__more { all: unset; box-sizing: border-box; cursor: pointer; font: 400 11px/1.5 "Instrument Sans", var(--font-body), sans-serif; letter-spacing: .16em; text-transform: uppercase;
  color: var(--color-text-secondary); padding-bottom: var(--space-1); min-height: 32px; display: inline-flex; align-items: flex-end; border-bottom: 1px solid transparent; }
.ms-fm__tabs button[aria-pressed="true"] { color: var(--color-text-primary); border-bottom-color: var(--color-text-primary); }
@media (hover: hover) { .ms-fm__tabs button:hover, .ms-fm__more:hover { color: var(--color-text-primary); } }
.ms-fm__tabs button:focus-visible, .ms-fm__more:focus-visible, .ms-fm__col:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }
.ms-fm__cols, .ms-fm__notes, .ms-fm__raw { list-style: none; margin: 0; padding: 0; }
.ms-fm__cols { display: grid; gap: var(--space-8) var(--space-5); grid-template-columns: minmax(0, 1fr); }
@container msfm (min-width: 520px) { .ms-fm__cols { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@container msfm (min-width: 840px) { .ms-fm__cols { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.ms-fm__col { display: grid; grid-template-rows: subgrid; grid-row: span 4; row-gap: 0; align-content: start; border-top: 1px solid var(--color-border-strong); padding-top: var(--space-3); }
.ms-fm__t { margin: var(--space-2) 0 var(--space-5); font: 500 16px/1.35 "Instrument Sans", var(--font-body), sans-serif; letter-spacing: 0; color: var(--color-text-primary); text-wrap: balance; }
.ms-fm__stat { margin: 0 0 var(--space-5); display: grid; gap: var(--space-1); align-content: start; }
.ms-fm__fig { font-family: var(--font-display, "Instrument Serif"), serif; font-size: 40px; line-height: 1; color: var(--lb-acc, var(--color-text-primary)); }
.ms-fm__lab { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.ms-fm__notes { display: grid; gap: var(--space-2); align-content: start; }
.ms-fm__raw { display: grid; gap: var(--space-2); grid-template-columns: minmax(0, 1fr); }
@container msfm (min-width: 520px) { .ms-fm__raw { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@container msfm (min-width: 820px) { .ms-fm__raw { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.ms-fm__raw[hidden], .ms-fm__cols[hidden], .ms-fm__more[hidden] { display: none; }
.ms-fm__n { position: relative; background: var(--fm-note); padding: var(--space-3) var(--space-8) var(--space-3) var(--space-3); border-radius: 0; }
.ms-fm__q { display: block; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); text-wrap: pretty; }
.ms-fm__who { position: absolute; top: var(--space-3); right: var(--space-3); font: 400 11px/1.5 "Instrument Sans", var(--font-body), sans-serif; letter-spacing: .08em; color: var(--color-text-secondary); }
.ms-fm__more { margin-top: var(--space-5); }
/* Analyst board (after the Apple case study's Round 1 board): classic sticky colours by speaker (illustration: exempt from
   token-only colour, pinned light in both themes so the ink stays dark), a segmented Raw notes | Grouped toggle with the
   page's selected state, a picker of the four findings, one cluster at a time; notes three across from a 480px stage. */
.ms-board { container: msb / inline-size; }
.ms-board__bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-3) var(--space-4); margin-bottom: var(--space-5); }
.ms-board__legend { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: var(--space-2) var(--space-4); }
.ms-board__legend li { display: inline-flex; align-items: center; gap: var(--space-2); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-secondary); }
.ms-st__chip { width: 14px; height: 14px; border-radius: 3px; background: var(--st); box-shadow: inset 0 0 0 1px rgb(30 35 43 / 22%); }
.ms-board__toggle { margin-left: auto; } .ms-board__toggle[hidden] { display: none; }
.ms-seg2 .pm-tabs__tab[aria-pressed="true"] { background: var(--color-bg-elevated); box-shadow: var(--shadow-xs); color: var(--color-text-primary); }
.ms-st--a { --st: #FAEDB3; } .ms-st--b { --st: #D8E7F8; }
.ms-st { list-style: none; box-sizing: border-box; min-width: 0; min-height: 9.5rem; display: grid; gap: var(--space-2); align-content: start; padding: var(--space-2) var(--space-3) var(--space-3); background: var(--st);
  color: #1E232B; box-shadow: 0 1px 1px rgb(11 18 32 / 10%), 0 10px 10px -9px rgb(11 18 32 / 30%); transform: rotate(-1deg); }
.ms-st:nth-child(3n+2) { transform: rotate(1.1deg); } .ms-st:nth-child(3n) { transform: rotate(-.4deg); }
.ms-st__k { font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: #4A5160; }
.ms-st__t { font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); text-wrap: pretty; }
.ms-board__groups[hidden], .ms-board__raw[hidden] { display: none; }
.ms-board__groups { display: grid; gap: var(--space-4); }
.ms-cl { display: grid; gap: var(--space-4); align-content: start; padding: var(--space-5); border-radius: var(--radius-md); background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); }
.ms-cl[hidden] { display: none; }
.ms-cl__head { display: grid; gap: var(--space-2); }
.ms-cl__t { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); color: var(--color-text-primary); }
.ms-cl__d { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }
.ms-cl__notes, .ms-board__raw { list-style: none; margin: 0; display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
.ms-cl__notes { padding: var(--space-1) 0 0; }
@container msb (min-width: 480px) { .ms-cl__notes, .ms-board__raw { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.ms-board__raw { padding: var(--space-2) var(--space-5); }
.ms-board__raw .ms-st:nth-child(4n+1) { transform: rotate(-2deg) translateY(4px); } .ms-board__raw .ms-st:nth-child(4n+2) { transform: rotate(1.6deg); }
.ms-board__raw .ms-st:nth-child(4n+3) { transform: rotate(-.8deg) translateY(-3px); } .ms-board__raw .ms-st:nth-child(4n) { transform: rotate(2.2deg) translateY(2px); }
@media (prefers-reduced-motion: reduce) { .ms-st, .ms-board__raw .ms-st { transform: none !important; } }
.ms-ins { display: grid; gap: var(--space-2); grid-template-columns: minmax(0, 1fr); margin-bottom: var(--space-4); }
.ms-ins[hidden] { display: none; }
@container msb (min-width: 640px) { .ms-ins { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
@container msb (max-width: 639px) { .ms-ins { display: flex; overflow-x: auto; scroll-snap-type: x proximity; padding: 2px 2px var(--space-1); scrollbar-width: none; }
  .ms-ins::-webkit-scrollbar { display: none; } .ms-ins .ms-ins__b { flex: 0 0 10.5rem; scroll-snap-align: start; } .ms-ins[hidden] { display: none; } }
.ms-ins__b { all: unset; box-sizing: border-box; cursor: pointer; display: grid; gap: var(--space-1); align-content: start; padding: var(--space-3) var(--space-4) var(--space-4); border-radius: var(--radius-md);
  background: var(--color-bg-surface); box-shadow: inset 0 0 0 1px var(--color-border-subtle); }
.ms-ins__t { font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
.ms-ins__b[aria-pressed="true"] { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 2px var(--color-selected-indicator), var(--shadow-xs); }
.ms-ins__b:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: var(--focus-ring-offset); }
@media (hover: hover) { .ms-ins__b:not([aria-pressed="true"]):hover { background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-default), var(--shadow-sm); } }
@media (pointer: coarse) { .ms-ins__b { min-height: 44px; } }
/* Quote band inside a finding (as on the Apple board) */
.ms-cl__q { margin: 0; padding: var(--space-3) var(--space-4); border-radius: var(--radius-sm); background: var(--color-bg-surface); display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: var(--space-2); row-gap: 2px; }
.ms-cl__mark { grid-row: 1 / span 2; font-size: 28px; line-height: 1; margin-top: 2px; color: var(--color-text-tertiary); }
.ms-cl__q blockquote { margin: 0; } .ms-cl__q blockquote p { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-primary); text-wrap: pretty; }
.ms-cl__q figcaption { grid-column: 2; }
/* Callout: Insight and Design goal share this style */
.ms-qi { display: grid; gap: var(--space-1); padding: var(--space-5) var(--space-6); }
.ms-qi__k { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-secondary); }
.ms-qi__t { margin: 0; font-size: var(--type-h4); line-height: var(--line-h4); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h4); color: var(--color-text-primary); text-wrap: balance; }

/* Old builder: segmented toggle over three annotated screens */
.ms-at__tabs { margin-bottom: var(--space-5); } .ms-at__tabs .pm-tabs__list { display: flex; width: 100%; } .ms-at__tabs .pm-tabs__tab { flex: 1 1 0; justify-content: center; gap: var(--space-2); }
.ms-at__p[hidden] { display: none; }

/* Annotated screen: cards above, image below */
.ms-ann { container: msann / inline-size; display: grid; gap: var(--space-5); margin: 0; }
.ms-ann__cards { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); grid-template-columns: minmax(0, 1fr); }
@container msann (min-width: 600px) { .ms-ann__cards { grid-template-columns: repeat(3, minmax(0, 1fr)); } }

/* Customer map: a 2x2 plot with labelled dots from a 480px stage; numbered dots and a key with descriptions below */
.ms-map { container: ms-map / inline-size; display: grid; gap: var(--space-6); }
.ms-map__area { position: relative; display: grid; grid-template-columns: var(--space-6) minmax(0, 1fr); grid-template-rows: minmax(0, 1fr) auto; column-gap: var(--space-3); }
.ms-map__plot { position: relative; grid-column: 2; grid-row: 1; aspect-ratio: 16 / 10; border-radius: var(--radius-md); background: var(--color-bg-elevated);
  box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs);
  background-image: linear-gradient(var(--color-border-subtle), var(--color-border-subtle)), linear-gradient(var(--color-border-subtle), var(--color-border-subtle));
  background-size: 1px 100%, 100% 1px; background-position: 50% 0, 0 50%; background-repeat: no-repeat; }
.ms-map__ax { margin: 0; display: flex; justify-content: space-between; gap: var(--space-3); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-map__title { color: var(--color-text-secondary); }
.ms-map__ax--y { grid-column: 1; grid-row: 1; writing-mode: vertical-rl; transform: rotate(180deg); justify-self: center; }
.ms-map__ax--x { grid-column: 2; grid-row: 2; margin-top: var(--space-2); }
.ms-map__dot { position: absolute; transform: translate(-50%, -50%); display: flex; align-items: center; gap: var(--space-2); padding: 0; border: 0; background: none; font: inherit; color: inherit; cursor: default; }
.ms-map__n { flex: none; display: grid; place-items: center; width: 24px; height: 24px; border-radius: 50%; background: var(--color-bg-inverse); color: var(--color-text-inverse);
  font-family: var(--font-meta); font-size: var(--type-label); line-height: 1; font-variant-numeric: tabular-nums; box-shadow: 0 0 0 3px var(--color-bg-elevated); }
.is-key > .ms-map__n { background: var(--color-action-primary); color: var(--color-text-on-accent); }
.ms-map__dot { transform: translate(-12px, -50%); }  /* the number sits on the point, the label to its right */
.ms-map__lbl { display: none; text-align: left; white-space: nowrap; }
.ms-map__lbl b, .ms-map__key b { display: block; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-map__lbl small, .ms-map__key small { display: block; font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.is-key .ms-map__lbl b { color: var(--color-action-selected-text); }
.ms-map__dot:focus-visible { outline: none; } .ms-map__dot:focus-visible .ms-map__n { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 3px; }
@media (pointer: coarse) { .ms-map__n { position: relative; } .ms-map__n::after { content: ""; position: absolute; inset: -10px; } }
.ms-map__tip { position: absolute; z-index: 3; width: 15rem; padding: var(--space-3) var(--space-4); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-md);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); pointer-events: none; }
.ms-map__tip b { display: block; color: var(--color-text-primary); font-weight: var(--weight-medium); }
.ms-map__halos { position: absolute; inset: 0; overflow: hidden; border-radius: inherit; pointer-events: none; }
.ms-map__halo { position: absolute; width: var(--d); aspect-ratio: 1; border-radius: 50%; transform: translate(-50%, -50%);
  background: color-mix(in srgb, var(--color-text-primary) 7%, transparent); }
.ms-map__halo.is-key { background: color-mix(in srgb, var(--color-action-primary) 14%, transparent); }
.ms-map__key { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); }
.ms-map__key li { display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: var(--space-3); align-items: start; }
.ms-map__key p { margin: var(--space-1) 0 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
@container ms-map (min-width: 480px) {
  .ms-map__lbl { display: block; }
  .ms-map__key { display: none; }
}
@container ms-map (max-width: 479px) { .ms-map__plot { aspect-ratio: 1 / 1; } }

/* Left-to-right flow: chevron segments (pending: elevated · current: cobalt · done: selection tint with a check) */
.ms-lr { container: ms-lr / inline-size; }
.ms-lr__steps { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
.ms-lr__seg { display: flex; align-items: center; gap: var(--space-3); min-height: 3rem; padding: var(--space-2) var(--space-4); border-radius: var(--radius-sm); background: var(--color-bg-elevated); color: var(--color-text-secondary); box-shadow: var(--shadow-xs); }
.ms-lr__n { flex: none; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; box-shadow: inset 0 0 0 1px var(--color-border-default); font-family: var(--font-meta); font-size: var(--type-label); font-variant-numeric: tabular-nums; }
.ms-lr__n b, .ms-lr__n .pm-icon { grid-area: 1 / 1; font-weight: var(--weight-regular); } .ms-lr__n .pm-icon { width: 12px; height: 12px; opacity: 0; }
.ms-lr__lab { font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); text-wrap: balance; }
.ms-lr__seg.is-current { background: var(--color-action-primary); color: var(--color-text-on-accent); }
.ms-lr__seg.is-current .ms-lr__n { box-shadow: inset 0 0 0 1.5px currentColor; }
.ms-lr__seg.is-done { background: var(--color-action-selected-bg); color: var(--color-action-selected-text); }
.ms-lr__seg.is-done .ms-lr__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; }
.ms-lr__seg.is-done .ms-lr__n b { opacity: 0; } .ms-lr__seg.is-done .ms-lr__n .pm-icon { opacity: 1; }
@container ms-lr (min-width: 560px) {
  .ms-lr__steps { grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 3px; }
  .ms-lr__seg { --tip: 12px; flex-direction: column; justify-content: center; gap: var(--space-2); min-height: 6.5rem; padding: var(--space-3) calc(var(--tip) + var(--space-2)); border-radius: 0; text-align: center; box-shadow: none;
    clip-path: polygon(0 0, calc(100% - var(--tip)) 0, 100% 50%, calc(100% - var(--tip)) 100%, 0 100%, var(--tip) 50%); margin-right: calc(var(--tip) * -1 + 3px); }
  .ms-lr__seg:first-child { clip-path: polygon(0 0, calc(100% - var(--tip)) 0, 100% 50%, calc(100% - var(--tip)) 100%, 0 100%); border-radius: var(--radius-sm) 0 0 var(--radius-sm); padding-left: var(--space-3); }
  .ms-lr__seg:last-child { clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%, var(--tip) 50%); border-radius: 0 var(--radius-sm) var(--radius-sm) 0; padding-right: var(--space-3); margin-right: 0; }
  .ms-lr__lab { font-size: var(--type-label); line-height: var(--line-label); min-height: calc(2 * var(--line-label) * var(--type-label)); }  /* every label holds two lines */
  .ms-lr__seg { justify-content: flex-start; padding-top: var(--space-5); }  /* icons share one row, labels start on one line */
}
@media (prefers-reduced-motion: no-preference) { .ms-lr__seg, .ms-lr__n, .ms-lr__n b, .ms-lr__n .pm-icon { transition: background-color .35s ease, color .35s ease, opacity .25s ease; } }

/* Navigating the mess: animated wireframes (explored → final), the key turn beside each from 768px */
.ms-exs { display: grid; gap: var(--space-8); }
.ms-exs.ms-at { gap: 0; }
.ms-qi__t + .ms-qi__k { margin-top: var(--space-5); }
.ms-ex { margin: 0; display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); align-items: center; }
@container (min-width: 768px) { .ms-ex { grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: var(--space-8); } }
.ms-ex__txt p { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }
.ms-ex__txt .pm-meta-text { margin-bottom: var(--space-2); font-size: var(--type-label); }
.ms-ex__stage { display: grid; gap: var(--space-4); }
.ms-ex__top { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); }
.ms-ex__state { display: inline-grid; justify-items: start; } .ms-ex__state > span { grid-area: 1 / 1; width: max-content; display: inline-flex; align-items: center; height: 24px; padding: 0 var(--space-2); border-radius: var(--radius-sm); font-size: var(--type-label); line-height: var(--line-label); font-weight: var(--weight-medium); }
.ms-ex__s1 { background: var(--color-bg-elevated); color: var(--color-text-secondary); box-shadow: inset 0 0 0 1px var(--color-border-default); }
.ms-ex__s2 { background: var(--color-action-selected-bg); color: var(--color-action-selected-text); opacity: 0; }
.ms-ex__wf { container-type: inline-size; }
.ms-wf { --wfu: calc(100cqw / 38); position: relative; aspect-ratio: 4 / 3; font-size: var(--wfu); overflow: hidden; border-radius: var(--radius-md); background: var(--color-bg-surface); box-shadow: inset 0 0 0 1px var(--color-border-subtle); }
.ms-wf__win { position: absolute; left: 50%; top: 50%; width: 84%; transform: translate(-50%, -50%); padding: 1.3em 1.4em; border-radius: .8em; background: var(--color-bg-elevated); box-shadow: 0 0 0 .1em var(--color-border-subtle), var(--shadow-sm); color: var(--color-text-primary); }
.ms-wf__h { margin: 0; font-size: 1.15em; line-height: 1.3; font-weight: var(--weight-medium); }
.ms-wf__t { margin: 0; font-size: 1em; line-height: 1.3; font-weight: var(--weight-medium); }
.ms-wf__s { margin: .2em 0 0; font-size: .85em; line-height: 1.3; color: var(--color-text-tertiary); }
.ms-wf__sub { margin-bottom: 1.1em; } .ms-wf__q { margin-bottom: .7em; }
.ms-wf__g2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .7em; align-items: stretch; }
.ms-wf__box { display: flex; gap: .7em; padding: .9em 1em; border-radius: .5em; background: var(--color-bg-elevated); box-shadow: inset 0 0 0 .1em var(--color-border-default); min-width: 0; }
.ms-wf__box--col { flex-direction: column; gap: .5em; }
.ms-wf__box--hi, .ms-wf__vs--hi { box-shadow: inset 0 0 0 .2em var(--color-annotation); }  /* the part that changes */
.ms-wf__r { flex: none; width: 1.1em; height: 1.1em; margin-top: .1em; border-radius: 50%; box-shadow: inset 0 0 0 .1em var(--color-border-control); }
.ms-wf__r.is-on { box-shadow: inset 0 0 0 .35em var(--color-action-primary); }
.ms-wf__bar { display: block; height: .7em; border-radius: .3em; background: var(--color-bg-sunken); } .ms-wf__bar + .ms-wf__bar { margin-top: .6em; }
.ms-a-out--box { overflow: hidden; max-height: 6em; padding-top: .7em; }
.ms-wf__vstep > .ms-a-out--step { margin-top: .45em; }
.ms-wf__nd { display: inline-grid; place-items: center; flex: none; width: 1.6em; height: 1.6em; border-radius: 50%; box-shadow: inset 0 0 0 .1em var(--color-border-default); font-size: .8em; color: var(--color-text-tertiary); }
.ms-wf__nd > span { grid-area: 1 / 1; }
.is-on > .ms-wf__nd, .ms-wf__nd.is-on, .is-done > .ms-wf__nd { background: var(--color-action-primary); box-shadow: none; color: var(--color-text-on-accent); }
.ms-wf__split { display: flex; gap: 1.2em; }
.ms-wf__vstep { display: grid; align-content: start; flex: none; width: 38%; }
.ms-wf__vs { display: flex; align-items: center; gap: .5em; padding: .3em .5em .3em .3em; border-radius: .4em; font-size: .85em; color: var(--color-text-secondary); white-space: nowrap; }
.ms-wf__vstep > .ms-wf__vs + .ms-wf__vs, .ms-wf__vstep > * + * { margin-top: .45em; }
.ms-wf__vs.is-on { background: var(--color-action-selected-bg); color: var(--color-action-selected-text); }
.ms-a-out--step { overflow: hidden; max-height: 2.4em; }
.ms-wf__pane { flex: 1; min-width: 0; padding-left: 1em; border-left: .1em solid var(--color-border-subtle); }
.ms-wf__pane .ms-wf__t { margin-bottom: .8em; }
.ms-wf__page { position: absolute; inset: 0; overflow: hidden; border-radius: inherit; background: var(--color-bg-elevated); }
.ms-wf__dim { position: absolute; inset: 0; background: color-mix(in srgb, var(--color-bg-inverse) 45%, transparent); }
.ms-wf__pbar { display: flex; align-items: center; gap: .8em; height: 2.7em; padding: 0 1.2em; box-sizing: border-box; border-bottom: .1em solid var(--color-border-subtle); }
.ms-wf__pbar b { margin-right: auto; font-size: 1em; font-weight: var(--weight-medium); color: var(--color-text-secondary); } .ms-wf__pbar .ms-wf__bar { margin: 0; }
.ms-wf__pbody { padding: 1.2em; }
.ms-wf__hstep { display: flex; gap: .4em; margin: .9em 0 1.1em; }
.ms-wf__hs { display: flex; align-items: center; gap: .4em; padding: .3em .6em .3em .3em; border-radius: .4em; box-shadow: inset 0 0 0 .1em var(--color-border-subtle); font-size: .8em; color: var(--color-text-secondary); white-space: nowrap; }
.ms-wf__win--modal { width: 80%; top: 54%; }
.ms-wf__win--top { top: 2.2em; transform: translateX(-50%); }
.ms-wf__win--six { top: 5.4em; transform: translateX(-50%); }
.ms-wf__page .ms-wf__pbar { position: relative; z-index: 0; }
.ms-wf__dim--on { opacity: 1; }
.ms-wf__chartph { height: 12em; margin-top: 1em; border-radius: .5em; box-shadow: inset 0 0 0 .1em var(--color-border-subtle); }
/* The chip that travels from the stepper into the header (--fx/--fy: its start, relative to where it lands) */
.ms-wf__vs--rv { position: relative; } .ms-wf__vs--rv > :not(.ms-wf__vsbg) { position: relative; }
.ms-wf__vsbg { position: absolute; inset: 0; border-radius: .4em; background: var(--color-action-selected-bg); }
.ms-wf__vs--rv .ms-wf__nd { position: relative; } .ms-wf__ndbg { position: absolute; inset: 0; border-radius: 50%; background: var(--color-action-primary); }
.ms-wf__ndw { position: relative; color: var(--color-text-on-accent); }
.ms-wf__swap { display: grid; } .ms-wf__swap > span { grid-area: 1 / 1; }
.ms-wf__flybox { position: absolute; z-index: 3; top: 0; right: 1.2em; height: 2.7em; display: flex; align-items: center; pointer-events: none; }  /* the nav bar's height: the chip lands centred in it */
.ms-wf__fly { --fx: 0px; --fy: 0px; display: inline-flex; align-items: center; gap: .35em; padding: .3em .55em; border-radius: .4em; background: var(--color-bg-elevated);
  box-shadow: inset 0 0 0 .15em var(--color-annotation), var(--shadow-sm); font-size: .8em; line-height: 1.3; font-weight: var(--weight-medium); color: var(--color-text-primary); white-space: nowrap; opacity: 0; }
.ms-wf__fly .pm-icon { width: 1.1em; height: 1.1em; }
/* The loop (6s): explored holds 0–20%, changes 20–38%, final holds 38–84%, reverts 84–96% */
@keyframes ms-ex-out { 0%, 20% { opacity: 1; max-height: var(--mh); padding-top: var(--pt, 0); margin-top: var(--mt, 0); } 27% { opacity: 0; max-height: var(--mh); padding-top: var(--pt, 0); margin-top: var(--mt, 0); }
  38%, 84% { opacity: 0; max-height: 0; padding-top: 0; margin-top: 0; } 91% { opacity: 0; max-height: var(--mh); padding-top: var(--pt, 0); margin-top: var(--mt, 0); } 97%, 100% { opacity: 1; max-height: var(--mh); padding-top: var(--pt, 0); margin-top: var(--mt, 0); } }
@keyframes ms-ex-in { 0%, 24% { opacity: 0; transform: translateY(.25em); } 36%, 84% { opacity: 1; transform: none; } 94%, 100% { opacity: 0; transform: translateY(.25em); } }
@keyframes ms-ex-fade { 0%, 20% { opacity: 1; } 30%, 86% { opacity: 0; } 96%, 100% { opacity: 1; } }
@keyframes ms-ex-dim { 0%, 20% { opacity: 0; } 30%, 86% { opacity: 1; } 96%, 100% { opacity: 0; } }
@keyframes ms-ex-pop { 0%, 22% { opacity: 0; transform: translate(-50%, -48%) scale(.97); } 34%, 84% { opacity: 1; transform: translate(-50%, -50%) scale(1); } 92%, 100% { opacity: 0; transform: translate(-50%, -48%) scale(.97); } }
@keyframes ms-ex-fly { 0%, 19% { opacity: 0; transform: translate(var(--fx), var(--fy)); } 24% { opacity: 1; transform: translate(var(--fx), var(--fy)); } 40%, 84% { opacity: 1; transform: translate(0, 0); } 92%, 100% { opacity: 0; transform: translate(0, 0); } }
@keyframes ms-ex-s1 { 0%, 21% { opacity: 1; } 27%, 86% { opacity: 0; } 92%, 100% { opacity: 1; } }
@keyframes ms-ex-s2 { 0%, 21% { opacity: 0; } 27%, 86% { opacity: 1; } 92%, 100% { opacity: 0; } }
.ms-a-out--box { --mh: 6em; --pt: .7em; } .ms-a-out--step { --mh: 2.4em; --mt: .45em; }
.ms-a-in, .ms-a-pop, .ms-a-dim { opacity: 0; } .ms-wf__win--modal.ms-a-pop { transform: translate(-50%, -50%); }
@media (prefers-reduced-motion: no-preference) {
  .ms-exs .ms-a-out { animation: ms-ex-out 6s cubic-bezier(.65,0,.35,1) infinite; }
  .ms-exs .ms-a-in { animation: ms-ex-in 6s cubic-bezier(.65,0,.35,1) infinite; }
  .ms-exs .ms-a-fade { animation: ms-ex-fade 6s cubic-bezier(.65,0,.35,1) infinite; }
  .ms-exs .ms-a-dim { animation: ms-ex-dim 6s cubic-bezier(.65,0,.35,1) infinite; }
  .ms-exs .ms-a-pop { animation: ms-ex-pop 6s cubic-bezier(.22,1,.36,1) infinite; }
  .ms-exs .ms-a-fly { animation: ms-ex-fly 6s cubic-bezier(.45,0,.2,1) infinite; }
  .ms-exs .ms-ex__s1 { animation: ms-ex-s1 6s ease infinite; } .ms-exs .ms-ex__s2 { animation: ms-ex-s2 6s ease infinite; }
  .ms-exs:not(.is-playing) *, .ms-exs:not(.is-playing) { animation-play-state: paused !important; }
}
@media (prefers-reduced-motion: reduce) {  /* the final state, still */
  .ms-a-out, .ms-a-fade { display: none; } .ms-a-in, .ms-a-pop, .ms-a-fly, .ms-a-dim { opacity: 1; } .ms-ex__s1 { opacity: 0; } .ms-ex__s2 { opacity: 1; }
}

/* Bento: five columns from a 640px stage (01 and 05 full width, 02 tall beside 03 and 04, 06 and 07 share a row); one column below */
.ms-bento-wrap { container: ms-bento / inline-size; }
.ms-bento { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
.ms-bc { display: flex; flex-direction: column; gap: var(--space-5); padding: var(--space-5) var(--space-5) 0; overflow: hidden; }
.ms-bc header { display: grid; gap: var(--space-1); }
.ms-bc h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-bc header p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.ms-bc--wide { padding-bottom: var(--space-5); }
.ms-bc__top { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); min-height: 24px; }
.ms-bc__from { margin: 0; display: flex; flex-wrap: wrap; justify-content: flex-end; align-items: center; gap: var(--space-1) var(--space-2); }
.ms-bc__chip { text-decoration: none; cursor: pointer; }
@media (hover: hover) { .ms-bc__chip:hover { box-shadow: inset 0 0 0 1px var(--color-border-strong); color: var(--color-text-primary); } }
.ms-bc__chip:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 2px; }
.ms-bc__fr { position: relative; overflow: hidden; margin-top: auto; height: 11rem; border-radius: var(--radius-md) var(--radius-md) 0 0; background: var(--color-bg-elevated);
  box-shadow: 0 0 0 1px var(--color-border-subtle); }  /* a lighter edge: one subtle hairline, no shadow */
.ms-bc__fr img { position: absolute; left: 0; top: 0; max-width: none; height: auto; }
@container ms-bento (min-width: 640px) {
  .ms-bento { grid-template-columns: repeat(5, minmax(0, 1fr)); }
  .ms-bc--wide, .ms-bc--strip { grid-column: 1 / -1; }
  .ms-bc--hero { grid-column: span 3; grid-row: span 2; } .ms-bc--hero .ms-bc__fr { flex: 1; height: auto; min-height: 16rem; }
  .ms-bc--side { grid-column: span 2; grid-row: span 2; } .ms-bc--side .ms-bc__fr { flex: 1; height: auto; min-height: 12rem; }
  .ms-bc--pairw { grid-column: span 3; } .ms-bc--pairn { grid-column: span 2; }
  .ms-bc--pairw .ms-bc__fr, .ms-bc--pairn .ms-bc__fr { flex: 1; height: auto; min-height: 9rem; }
}
.ms-seg-steps { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3) var(--space-2); grid-template-columns: repeat(3, minmax(0, 1fr)); }
@container ms-bento (min-width: 640px) { .ms-seg-steps { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
.ms-seg-steps li { display: grid; gap: var(--space-2); align-content: start; }
.ms-seg-steps__bar { display: block; height: 4px; border-radius: 2px; background: var(--color-bg-sunken); overflow: hidden; }
.ms-seg-steps__bar i { display: block; height: 100%; width: 0; background: var(--color-action-primary); }
.ms-seg-steps li.is-done .ms-seg-steps__bar i { width: 100%; }
.ms-seg-steps li.is-on .ms-seg-steps__bar i { animation: ms-seg var(--seg, 1600ms) linear forwards; }
@keyframes ms-seg { from { width: 0; } to { width: 100%; } }
.ms-seg-steps__lab { font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-secondary); }
.ms-seg-steps li.is-on .ms-seg-steps__lab, .ms-seg-steps li.is-done .ms-seg-steps__lab { color: var(--color-text-primary); }

/* Step by step: a step rail like Guided Setup's stepper (numbered circles on a line; done = cobalt check) beside the screen */
.ms-sg { container: ms-sg / inline-size; display: grid; gap: var(--space-4); }
.ms-sg template { display: none; }
.ms-sg__top { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); }
.ms-sg__top .pm-btn .pm-icon { width: 14px; height: 14px; } .ms-sg__top .pm-btn[hidden] { display: none; }
.ms-sg__acts { display: flex; align-items: center; gap: var(--space-1); }
/* Expanded: the whole figure (rail, screen, caption) fills the window on the canvas colour, the screen as large as fits */
html.ms-noscroll { overflow: hidden; }
.ms-sg.is-expanded { position: fixed; inset: 0; z-index: 50; box-sizing: border-box; padding: var(--space-6) var(--space-8); background: var(--color-bg-canvas); align-content: start; overflow: auto; }
@container ms-sg (min-width: 640px) { .ms-sg.is-expanded .ms-sg__body { grid-template-columns: 13rem minmax(0, 1fr); } }
.ms-sg.is-expanded .ms-sg__stage { max-width: calc((100svh - 11rem) * 1.406); }
.ms-sg.is-expanded .ms-sg__cap { font-size: var(--type-body-md); line-height: var(--line-body-md); }
.ms-sg.is-expanded .ms-sg__n { box-shadow: inset 0 0 0 1px var(--color-border-default), 0 0 0 3px var(--color-bg-canvas); }
.ms-sg__body { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
@container ms-sg (min-width: 640px) { .ms-sg__body { grid-template-columns: 11rem minmax(0, 1fr); gap: var(--space-6); align-items: start; } }
.ms-sg__rail { list-style: none; margin: 0; padding: 0; display: flex; gap: var(--space-1); overflow-x: auto; scrollbar-width: none; }
.ms-sg__rail::-webkit-scrollbar { display: none; }
@container ms-sg (min-width: 640px) { .ms-sg__rail { position: relative; flex-direction: column; gap: var(--space-4); overflow: visible; padding-top: var(--space-1); }
  .ms-sg__rail::before { content: ""; position: absolute; left: 13px; top: 18px; bottom: 18px; width: 2px; background: var(--color-border-default); } }
.ms-sg__step { all: unset; box-sizing: border-box; position: relative; display: flex; align-items: center; gap: var(--space-2); padding: var(--space-1) var(--space-2) var(--space-1) 0; border-radius: var(--radius-sm); cursor: pointer; white-space: nowrap; color: var(--color-text-secondary); }
.ms-sg__step:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 2px; }
.ms-sg__n { flex: none; position: relative; z-index: 1; display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-default), 0 0 0 3px var(--color-bg-sunken);
  font-family: var(--font-meta); font-size: var(--type-label); font-variant-numeric: tabular-nums; }
.ms-sg__n b, .ms-sg__n .pm-icon { grid-area: 1 / 1; font-weight: var(--weight-regular); } .ms-sg__n .pm-icon { width: 14px; height: 14px; opacity: 0; }
.ms-sg__lab { font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
.ms-sg__step.is-done .ms-sg__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 3px var(--color-bg-sunken); }
.ms-sg__step.is-done .ms-sg__n b { opacity: 0; } .ms-sg__step.is-done .ms-sg__n .pm-icon { opacity: 1; }
.ms-sg__step[aria-pressed="true"] { color: var(--color-text-primary); }
.ms-sg__step[aria-pressed="true"] .ms-sg__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: 0 0 0 3px var(--color-bg-sunken), 0 0 0 5px color-mix(in srgb, var(--color-action-primary) 30%, transparent); }
.ms-sg__step[aria-pressed="true"] .ms-sg__lab { font-weight: var(--weight-medium); }
@media (hover: hover) { .ms-sg__step:hover { color: var(--color-text-primary); } }
@media (prefers-reduced-motion: no-preference) { .ms-sg__n, .ms-sg__n b, .ms-sg__n .pm-icon { transition: background-color .3s ease, box-shadow .3s ease, opacity .2s ease; } }
.ms-sg__stage { min-width: 0; display: grid; gap: var(--space-3); }
.ms-sg__video, .ms-sg__shot { position: relative; display: block; width: 100%; aspect-ratio: 1440 / 1024; border-radius: var(--radius-md); background: var(--color-bg-elevated); box-shadow: 0 0 0 1px var(--color-border-subtle), var(--shadow-sm); }
.ms-sg__shot[hidden], .ms-sg__explore[hidden], .ms-sg__watch[hidden] { display: none; }
.ms-sg__shot img { display: block; width: 100%; height: 100%; border-radius: inherit; }
.ms-sg__hs { z-index: 2; cursor: pointer; }
.ms-sg__hs[aria-expanded="true"] { transform: translate(-50%, -50%) scale(1.2); box-shadow: 0 0 0 2px var(--paper), 0 2px 6px rgb(11 18 32 / 30%); }
@media (prefers-reduced-motion: no-preference) { .ms-sg__hs:not([aria-expanded="true"]) { animation: ms-hs 2.4s ease-in-out infinite; } }
@keyframes ms-hs { 0%, 100% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--color-annotation) 45%, transparent), 0 1px 3px rgb(11 18 32 / 28%); } 50% { box-shadow: 0 0 0 8px color-mix(in srgb, var(--color-annotation) 0%, transparent), 0 1px 3px rgb(11 18 32 / 28%); } }
.ms-sg__note { position: absolute; z-index: 3; width: 14rem; margin: var(--space-4) 0 0 var(--space-4); padding: var(--space-3) var(--space-4);
  border-radius: var(--radius-sm); background: var(--color-bg-inverse); box-shadow: var(--shadow-lg);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: color-mix(in srgb, var(--color-text-inverse) 82%, transparent); }  /* dark, like the system's Tooltip */
.ms-sg__note b { display: block; margin-bottom: 2px; font-weight: var(--weight-medium); color: var(--color-text-inverse); }
.ms-sg__note::before { content: ""; position: absolute; top: -5px; left: 12px; width: 10px; height: 10px; background: inherit; transform: rotate(45deg); border-radius: 2px 0 0 0; }  /* points up at its hotspot */
.ms-sg__note--l { transform: translateX(calc(-100% - 2 * var(--space-4))); }
.ms-sg__note--l::before { left: auto; right: 12px; }
.ms-sg__note[hidden] { display: none; }
.ms-sg__cap { margin: 0; min-height: calc(2 * var(--line-body-sm) * var(--type-body-sm)); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
.ms-sg__cap b { font-weight: var(--weight-medium); color: var(--color-text-primary); }

"""

MP_JS = r"""
  // ---- Mensio visuals (mensio_parts.py) ----
  // Pause/Play buttons for the looping visuals (WCAG 2.2.2); each loop also rests while off screen
  var msLoops = {};
  function msLoop(name, el, start, stop) {
    var btn = document.querySelector('[data-pause="' + name + '"]'), seen = false, paused = false;
    if (reduce || !('IntersectionObserver' in window)) { if (btn) btn.parentNode.hidden = true; return; }
    function sync() { if (!btn) return; btn.setAttribute('aria-pressed', String(paused)); btn.querySelector('[data-pause-label]').textContent = paused ? 'Play' : 'Pause';
      btn.querySelector('[data-pause-icon]').innerHTML = paused ? __PLAY__ : __PAUSE__; }
    function upd() { if (seen && !paused && !el.closest('[hidden]')) start(); else stop(); }
    new IntersectionObserver(function (es) { seen = es[0].isIntersecting; upd(); }, { threshold: .3 }).observe(el);
    if (btn) btn.addEventListener('click', function () { paused = !paused; sync(); upd(); });
    msLoops[name] = upd; sync();
  }
  // Thesis trace (Serena, 2026-12-14; replaces the flow loops, which weren't smooth): the diagram draws in once, then rests.
  // Pointing at a question or a Guided Setup step traces its path in blue: request -> question -> step; the other rows dim.
  // Hover only: it adds no information (every connection is drawn), so the figure's title carries it for assistive tech.
  document.querySelectorAll('[data-thesis]').forEach(function (fig) {
    function on(list) {
      fig.classList.toggle('is-trace', !!list);
      [].forEach.call(fig.querySelectorAll('.is-on'), function (e) { e.classList.remove('is-on'); });
      if (!list) return;
      list.forEach(function (i) {
        var si = fig.querySelector('[data-to="' + i + '"]').getAttribute('data-si');
        ['[data-r="' + i + '"]', '[data-c="' + i + '"]', '[data-q="' + i + '"]', '[data-step="' + si + '"]', '[data-node="' + si + '"]']
          .forEach(function (sel) { fig.querySelector(sel).classList.add('is-on'); });
      });
    }
    [].forEach.call(fig.querySelectorAll('[data-row]'), function (h) {
      h.addEventListener('pointerenter', function () { on(h.getAttribute('data-row').split(',')); });
      h.addEventListener('pointerleave', function () { on(null); });
    });
  });

  // re-check when the Detailed tab is shown or hidden
  document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener('click', function () { setTimeout(function () { for (var k in msLoops) msLoops[k](); }, 0); }); });

  // Finding map: Grouped (default) | Raw notes; "See all 12 notes" opens Raw notes. A short fade, none with reduced motion.
  document.querySelectorAll('[data-fm]').forEach(function (fm) {
    var tabs = fm.querySelector('.ms-fm__tabs'), btns = [].slice.call(tabs.querySelectorAll('[data-fm-view]')), more = fm.querySelector('[data-fm-more]');
    var views = { grouped: fm.querySelector('[data-fm-grouped]'), raw: fm.querySelector('[data-fm-raw]') };
    tabs.hidden = false; more.hidden = false;
    fm.setView = function (v) {
      btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.fmView === v)); });
      views.grouped.hidden = v !== 'grouped'; views.raw.hidden = v !== 'raw'; more.hidden = v !== 'grouped';
      if (!reduce && views[v].animate) views[v].animate([{ opacity: 0 }, { opacity: 1 }], { duration: 280, easing: 'ease-out' });
    };
    btns.forEach(function (b) { b.addEventListener('click', function () { if (b.getAttribute('aria-pressed') !== 'true') fm.setView(b.dataset.fmView); }); });
    more.addEventListener('click', function () { fm.setView('raw'); btns[1].focus({ preventScroll: true }); });
  });

  // Analyst board: Raw notes | Grouped. The same note elements move between the views and glide (FLIP); the picker shows
  // one finding at a time. Without JS every cluster shows (grouped). No motion with reduced motion.
  document.querySelectorAll('.ms-board[data-board]').forEach(function (bd) {
    var tog = bd.querySelector('.ms-board__toggle'), raw = bd.querySelector('[data-raw]'), groups = bd.querySelector('[data-groups]');
    var notes = [].slice.call(bd.querySelectorAll('[data-st]')), homes = notes.map(function (n) { return n.parentNode; });
    var btns = [].slice.call(tog.querySelectorAll('[data-view]')); tog.hidden = false;
    function set(view) {
      var first = notes.map(function (n) { return n.getBoundingClientRect(); });
      btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.view === view)); });
      if (view === 'raw') { notes.slice().sort(function (a, b) { return a.style.getPropertyValue('--o') - b.style.getPropertyValue('--o'); }).forEach(function (n) { raw.appendChild(n); }); raw.hidden = false; groups.hidden = true; }
      else { notes.forEach(function (n, i) { homes[i].appendChild(n); }); raw.hidden = true; groups.hidden = false; }
      if (reduce) return;
      notes.forEach(function (n, i) { var l = n.getBoundingClientRect(), dx = first[i].left - l.left, dy = first[i].top - l.top;
        if (!n.animate || !l.width) return;
        if (!first[i].width) { n.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 360, delay: 120 + (i % 6) * 18, easing: 'ease-out', fill: 'backwards' }); return; }
        if (!dx && !dy) return;
        n.animate([{ translate: dx + 'px ' + dy + 'px' }, { translate: '0 0' }], { duration: 560, delay: (i % 6) * 18, easing: 'cubic-bezier(.22,1,.36,1)' }); });
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { if (b.getAttribute('aria-pressed') !== 'true') set(b.dataset.view); }); });
    var picker = bd.querySelector('.ms-ins'), picks = [].slice.call(picker.querySelectorAll('[data-ins]')), cls = [].slice.call(bd.querySelectorAll('.ms-cl'));
    picker.hidden = false;
    function pick(i, anim) {
      picks.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === i)); });
      cls.forEach(function (c, j) { c.hidden = j !== i; });
      if (anim && !reduce && cls[i].animate) cls[i].animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 360, easing: 'cubic-bezier(.22,1,.36,1)' });
    }
    picks.forEach(function (b, i) { b.addEventListener('click', function () { pick(i, true); if (picker.scrollWidth > picker.clientWidth) b.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: reduce ? 'auto' : 'smooth' }); }); });
    pick(0, false);
  });

  // Old builder toggle: one annotated screen at a time
  document.querySelectorAll('[data-at]').forEach(function (at) {
    var bs = [].slice.call(at.querySelectorAll('[data-at]')).filter(function (b) { return b !== at; }), ps = [].slice.call(at.querySelectorAll('[data-at-p]'));
    bs.forEach(function (b, i) { b.addEventListener('click', function () {
      bs.forEach(function (x, j) { x.setAttribute('aria-pressed', String(j === i)); }); ps.forEach(function (p, j) { p.hidden = j !== i; });
      if (!reduce && ps[i].animate) ps[i].animate([{ opacity: 0 }, { opacity: 1 }], { duration: 240, easing: 'ease-out' });
    }); });
  });

  // Old builder notes (Serena, 2026-12-14): one note is selected per screen (the first to start); clicking a note or its
  // area selects it, hover or focus previews; the selected note reads in ink and its area stays lit on the screen
  document.querySelectorAll('.ms-ann').forEach(function (fig) {
    var spots = [].slice.call(fig.querySelectorAll('.ms-spot')), cards = [].slice.call(fig.querySelectorAll('[data-ann-card]'));
    if (!spots.length) return;
    function sel(i) {
      spots.forEach(function (x, j) { x.classList.toggle('is-sel', j === i); });
      cards.forEach(function (c, j) { c.classList.toggle('is-sel', j === i); var b = c.querySelector('[data-ann-jump]'); if (b) b.setAttribute('aria-pressed', String(j === i)); });
    }
    sel(0);
    cards.forEach(function (c, i) { c.addEventListener('click', function () { sel(i); }); });
    spots.forEach(function (x, i) { x.addEventListener('click', function () { sel(i); }); });
    fig.classList.add('is-sel-ready');
  });

  // Scroll reveal and reading progress (Serena, 2026-12-14). Reveal: each block fades up 14px once as it enters (screens
  // also settle from 98.5%), staggered 70ms within a batch; none with reduced motion. Progress: a 2px blue line under the
  // masthead and, below 1280px (where no heading is pinned), the current section's number and name under it.
  (function () {
    var view = document.getElementById('view-detailed'), mast = document.querySelector('.lb-mast');
    if (!view) return;
    var secs = [].slice.call(view.querySelectorAll('.cs-main > .cs-section'));
    var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!still && 'IntersectionObserver' in window) {
      var sel = '.cs-glance > *, .cs-main > .cs-section > :not(.cs-eyebrow):not(dialog):not(.ms-feats):not(.ms-exs), .ms-feats > .ms-feat, .ms-exs > .ms-exb__c';
      var els = [].slice.call(view.querySelectorAll(sel));
      document.documentElement.classList.add('ms-rv');
      els.forEach(function (e) { e.classList.add('rv'); });
      var io = new IntersectionObserver(function (ents) {
        ents.filter(function (en) { return en.isIntersecting; })
          .sort(function (a, b) { return a.boundingClientRect.top - b.boundingClientRect.top || a.boundingClientRect.left - b.boundingClientRect.left; })
          .forEach(function (en, i) {
            var e = en.target; io.unobserve(e);
            e.style.transitionDelay = Math.min(i, 5) * 70 + 'ms'; e.classList.add('is-in');
            setTimeout(function () { e.classList.remove('rv', 'is-in'); e.style.transitionDelay = ''; }, 900 + Math.min(i, 5) * 70);
          });
      }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
      els.forEach(function (e) { io.observe(e); });
    }
    // spec callouts draw in once their crop is well in view
    if (!still && 'IntersectionObserver' in window) {
      var specs = [].slice.call(view.querySelectorAll('[data-spec]'));
      if (specs.length) {
        document.documentElement.classList.add('ms-spec-anim');
        var sio = new IntersectionObserver(function (ents) { ents.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-shown'); sio.unobserve(en.target); } }); }, { threshold: 0.6 });
        specs.forEach(function (t) { sio.observe(t); });
      }
    }
    [].forEach.call(view.querySelectorAll('[data-os]'), function (os) {  // the old builder tour: plays itself, Prev / Pause / Next by hand
      var q = function (sel) { return [].slice.call(os.querySelectorAll(sel)); };
      var nts = q('[data-nt]'), shots = q('[data-s]'), tags = q('.ms-os__t'), bars = q('[data-go]'), sl = q('[data-sl]'),
          play = os.querySelector('[data-play]'), N = nts.length, cur = 0, playing = !still, seen = false, t0 = 0, held = 0, DUR = 5000, raf = 0;
      function set(i) { cur = (i + N) % N; var s = +nts[cur].getAttribute('data-ns');
        nts.forEach(function (e, j) { e.classList.toggle('is-on', j === cur); });
        shots.forEach(function (e, j) { e.hidden = j !== s; });
        sl.forEach(function (e, j) { e.classList.toggle('is-on', j === s); });
        tags.forEach(function (e) { e.classList.toggle('is-on', +e.getAttribute('data-n') === cur); });
        bars.forEach(function (e, j) { e.classList.toggle('is-done', j < cur); e.classList.toggle('is-on', j === cur); e.style.setProperty('--p', j < cur ? 1 : 0);
          if (j === cur) e.setAttribute('aria-current', 'step'); else e.removeAttribute('aria-current'); });
        held = 0; t0 = performance.now(); }
      function frame(now) { raf = 0; if (!playing || !seen || document.hidden) return;
        var p = (held + now - t0) / DUR; if (p >= 1) { set(cur + 1); p = 0; }
        bars[cur].style.setProperty('--p', Math.min(1, p)); raf = requestAnimationFrame(frame); }
      function go() { if (!raf && playing && seen) { t0 = performance.now(); raf = requestAnimationFrame(frame); } }
      function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; held += performance.now() - t0; } }
      function setPlay(on) { playing = on; os.classList.toggle('is-paused', !on); play.setAttribute('aria-label', on ? 'Pause' : 'Play'); if (on) go(); else stop(); }
      bars.forEach(function (b, i) { b.addEventListener('click', function () { stop(); set(i); go(); }); });
      play.addEventListener('click', function () { setPlay(!playing); });
      document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else go(); });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { seen = es[0].isIntersecting; if (seen) go(); else stop(); }, { threshold: 0.5 }).observe(os);
      else seen = true;
      var fc = os.closest('figure') && os.closest('figure').querySelector('figcaption'), bt = os.querySelector('.ms-os__btns');
      if (fc && bt) { fc.classList.add('ms-os__fc'); fc.appendChild(bt); }  // the buttons sit on the caption's row, right
      os.classList.add('is-tour'); set(0); setPlay(playing);
    });
    if (!still && 'IntersectionObserver' in window) {  // the thesis diagram draws itself once
      var ths = [].slice.call(view.querySelectorAll('[data-thesis]'));
      if (ths.length) {
        document.documentElement.classList.add('ms-th-anim');
        var hio = new IntersectionObserver(function (ents) { ents.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-drawn'); hio.unobserve(en.target); } }); }, { threshold: 0.5 });
        ths.forEach(function (t) { hio.observe(t); });
      }
    }
    if (!mast || !secs.length) return;
    var bar = document.createElement('div'); bar.className = 'ms-prog'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
    var now = document.createElement('div'); now.className = 'ms-now lb-caps'; now.setAttribute('aria-hidden', 'true');
    mast.appendChild(bar); mast.appendChild(now);
    var fill = bar.firstChild, names = secs.map(function (s, i) {
      var k = s.querySelector('.cs-eyebrow'); return k ? k.textContent.trim() : '';
    }), cur = -1, tick = false;
    function upd() {
      tick = false;
      var main = secs[0].parentNode, r = main.getBoundingClientRect(), vh = innerHeight, top = mast.getBoundingClientRect().bottom;
      var p = Math.min(1, Math.max(0, (top - r.top) / Math.max(1, r.height - vh + top)));
      fill.style.transform = 'scaleX(' + p.toFixed(4) + ')';
      var on = r.top < top + 40 && r.bottom > top + 40;
      bar.classList.toggle('is-on', on);
      var i = -1; secs.forEach(function (s, j) { if (s.getBoundingClientRect().top < top + 120) i = j; });
      if (i !== cur) { cur = i; if (i >= 0) now.textContent = names[i]; }
      now.classList.toggle('is-on', on && i >= 0);
    }
    function req() { if (!tick) { tick = true; requestAnimationFrame(upd); } }
    addEventListener('scroll', req, { passive: true }); addEventListener('resize', req); upd();
  })();

  // Customer map: the description sits beside the dot it belongs to (hover or focus)
  document.querySelectorAll('.ms-map').forEach(function (map) {
    var plot = map.querySelector('.ms-map__plot'), tip = map.querySelector('.ms-map__tip'), dots = [].slice.call(map.querySelectorAll('.ms-map__dot'));
    function on(d) {
      if (!d) { tip.hidden = true; return; }
      tip.innerHTML = '<b>' + d.querySelector('b').innerHTML + '</b>' + d.dataset.desc; tip.hidden = false;
      var pw = plot.clientWidth, ph = plot.clientHeight, tw = tip.offsetWidth, th = tip.offsetHeight;
      var x = d.offsetLeft, y = d.offsetTop, lw = d.offsetWidth;  // dot's left edge (after the -12px shift) and its label width
      var left = x - 12 > pw / 2 ? x - 12 - 12 - tw : x + lw + 8;
      if (left + tw > pw - 6) left = pw - tw - 6; if (left < 6) left = 6;
      var top = Math.min(Math.max(y - th / 2, 6), ph - th - 6);
      if (x - 12 <= pw / 2 && left < x + lw) top = y < ph / 2 ? y + 20 : y - th - 20;  // no room beside it: above or below
      if (d.hasAttribute('data-above')) { left = Math.min(Math.max(x - 12, 6), pw - tw - 6); top = Math.max(y - th - 20, 6); }  // directly above its label
      tip.style.left = left + 'px'; tip.style.top = top + 'px';
    }
    dots.forEach(function (d) { d.addEventListener('mouseenter', function () { on(d); }); d.addEventListener('mouseleave', function () { on(null); });
      d.addEventListener('focus', function () { on(d); }); d.addEventListener('blur', function () { on(null); }); });
  });

  // Left-to-right flow: the segments fill one after another, hold complete, then start again
  document.querySelectorAll('[data-wiz]').forEach(function (wz) {
    var segs = [].slice.call(wz.querySelectorAll('.ms-lr__seg')), N = segs.length, i = 0, t = null, running = false;
    function render() { segs.forEach(function (s, k) { s.classList.toggle('is-done', k < i); s.classList.toggle('is-current', k === i); }); }
    function tick() {
      if (!running) return;
      render();
      t = setTimeout(function () {
        if (i < N) { i++; tick(); } else { t = setTimeout(function () { i = 0; tick(); }, 1400); }
      }, i < N ? 1000 : 0);
    }
    i = reduce ? N : 0; render();
    msLoop('wiz', wz, function () { if (!running) { running = true; tick(); } }, function () { running = false; clearTimeout(t); });
  });

  // Navigating the mess: the three animated wireframes play only while in view and not paused (their own CSS loop)
  document.querySelectorAll('[data-exs]').forEach(function (exs) {
    msLoop('exs', exs, function () { exs.classList.add('is-playing'); }, function () { exs.classList.remove('is-playing'); });
    exs.querySelectorAll('[data-fly]').forEach(function (fly) {
      var wf = fly.closest('.ms-wf'), step = wf.querySelector('.ms-wf__vs--hi');
      function place() {
        var w = wf.getBoundingClientRect(), s = step.getBoundingClientRect(), box = fly.parentNode;
        if (!w.width) return;
        var landX = box.offsetLeft, landY = box.offsetTop + (box.offsetHeight - fly.offsetHeight) / 2;  // layout boxes, unaffected by the animation
        fly.style.setProperty('--fx', (s.left - w.left - landX) + 'px');
        fly.style.setProperty('--fy', (s.top - w.top + (s.height - fly.offsetHeight) / 2 - landY) + 'px');
      }
      if ('ResizeObserver' in window) new ResizeObserver(place).observe(wf); place();
    });
  });

  // 'From Finding n' chips: open that finding on the analyst board (grouped view) and scroll to it
  document.querySelectorAll('[data-goto-ins]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var fm = document.querySelector('[data-fm]');
      if (fm) { e.preventDefault(); if (fm.setView) fm.setView('grouped'); var col = document.getElementById('ms-cl-' + a.dataset.gotoIns);
        if (col) { col.scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' }); setTimeout(function () { col.focus({ preventScroll: true }); }, reduce ? 0 : 450); } return; }
      var bd = document.querySelector('.ms-board[data-board]'); if (!bd) return; e.preventDefault();
      var g = bd.querySelector('[data-view="grouped"]'); if (g && g.getAttribute('aria-pressed') !== 'true') g.click();
      var b = bd.querySelector('[data-ins="' + a.dataset.gotoIns + '"]'); if (b) b.click();
      bd.scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' }); if (b) setTimeout(function () { b.focus({ preventScroll: true }); }, reduce ? 0 : 450);
    });
  });

  // Bento 01: the six segments fill one after another, then loop
  document.querySelectorAll('[data-bento] .ms-seg-steps').forEach(function (ol) {
    var items = [].slice.call(ol.querySelectorAll('li')), SEG = 1600, i = 0, t = null, running = false;
    ol.style.setProperty('--seg', SEG + 'ms');
    function rest() { items.forEach(function (li) { li.classList.add('is-done'); li.classList.remove('is-on'); }); }
    function tick() {
      if (!running) return;
      items.forEach(function (li, k) { li.classList.toggle('is-done', k < i); li.classList.remove('is-on'); });
      void items[i].offsetWidth; items[i].classList.add('is-on');
      t = setTimeout(function () { if (i < items.length - 1) { i++; tick(); } else { items[i].classList.add('is-done'); t = setTimeout(function () { i = 0; tick(); }, 1400); } }, SEG);
    }
    rest();
    msLoop('bento', ol, function () { if (!running) { running = true; i = 0; tick(); } }, function () { running = false; clearTimeout(t); rest(); });
  });

  // Step by step: Watch follows the video (rail + caption); Explore shows stills with hotspots; a step jumps either view
  document.querySelectorAll('[data-sg]').forEach(function (sg) {
    var starts = sg.dataset.starts.split(',').map(Number), steps = [].slice.call(sg.querySelectorAll('[data-sg-i]')), shots = [].slice.call(sg.querySelectorAll('[data-sg-shot]'));
    var caps = [].map.call(sg.querySelectorAll('template[data-sg-cap]'), function (t) { return t.innerHTML; }), labs = [].map.call(sg.querySelectorAll('template[data-sg-lab]'), function (t) { return t.innerHTML; });
    var cap = sg.querySelector('.ms-sg__cap'), video = sg.querySelector('video'), watch = sg.querySelector('.ms-sg__watch'), explore = sg.querySelector('.ms-sg__explore');
    var modes = [].slice.call(sg.querySelectorAll('[data-sg-mode]')), playBtn = sg.querySelector('[data-sg-play]'), mode = 'watch', cur = -1, userPaused = false, seen = false;
    var PAUSE = __PAUSE__, PLAY = __PLAY__;
    function show(i) {
      if (i === cur) return; cur = i;
      steps.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === i)); b.classList.toggle('is-done', j < i); });
      shots.forEach(function (s, j) { s.hidden = j !== i; }); closeNotes();
      cap.innerHTML = '<b>Step ' + (i + 1) + ' · ' + labs[i] + '.</b> ' + caps[i];
    }
    function stepAt(t) { var i = 0; starts.forEach(function (s, j) { if (t >= s) i = j; }); return i; }
    function syncBtn() { var p = userPaused || video.paused; playBtn.setAttribute('aria-pressed', String(userPaused)); playBtn.innerHTML = (userPaused ? PLAY : PAUSE) + '<span>' + (userPaused ? 'Play' : 'Pause') + '</span>'; }
    function run() { if (mode === 'watch' && seen && !userPaused && !sg.closest('[hidden]')) { var pr = video.play(); if (pr && pr.catch) pr.catch(function () {}); } else video.pause(); syncBtn(); }
    video.addEventListener('timeupdate', function () { if (mode === 'watch') show(stepAt(video.currentTime)); });
    steps.forEach(function (b, i) { b.addEventListener('click', function () {
      cur = -1; show(i);
      if (mode === 'watch') { try { video.currentTime = starts[i] + 0.05; } catch (e) {} run(); }
    }); });
    function setMode(m) {
      mode = m; modes.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.sgMode === m)); });
      watch.hidden = m !== 'watch'; explore.hidden = m !== 'explore'; playBtn.hidden = m !== 'watch';
      if (m === 'watch') { try { video.currentTime = starts[Math.max(cur, 0)] + 0.05; } catch (e) {} } run();
    }
    modes.forEach(function (b) { b.addEventListener('click', function () { setMode(b.dataset.sgMode); }); });
    playBtn.addEventListener('click', function () { userPaused = !userPaused; run(); });
    // Expand: the whole figure fills the window (an in-page overlay, so it works in every browser and embedded view);
    // Esc or the button closes it, focus stays on the button, the page behind doesn't scroll
    var fullBtn = sg.querySelector('[data-sg-full]'), MAX = __MAX__, MIN = __MIN__;
    function expand(on) {
      sg.classList.toggle('is-expanded', on); document.documentElement.classList.toggle('ms-noscroll', on);
      fullBtn.innerHTML = on ? MIN : MAX; fullBtn.setAttribute('aria-label', on ? 'Exit full screen' : 'View full screen'); fullBtn.title = fullBtn.getAttribute('aria-label');
      sg.setAttribute('aria-modal', on ? 'true' : 'false'); if (on) sg.setAttribute('role', 'dialog'); else sg.removeAttribute('role');
      if (on) { seen = true; } run(); fullBtn.focus();
    }
    fullBtn.addEventListener('click', function () { expand(!sg.classList.contains('is-expanded')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sg.classList.contains('is-expanded')) expand(false); });
    // hotspots: one note open at a time; Esc or a click elsewhere closes it
    function closeNotes(except) { sg.querySelectorAll('[data-hs]').forEach(function (h) { if (h === except) return; h.setAttribute('aria-expanded', 'false'); document.getElementById(h.getAttribute('aria-controls')).hidden = true; }); }
    sg.querySelectorAll('[data-hs]').forEach(function (h) { h.addEventListener('click', function (e) { e.stopPropagation();
      var open = h.getAttribute('aria-expanded') !== 'true'; closeNotes(h); h.setAttribute('aria-expanded', String(open)); document.getElementById(h.getAttribute('aria-controls')).hidden = !open; }); });
    document.addEventListener('click', function (e) { if (!sg.contains(e.target)) closeNotes(); });
    sg.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNotes(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { seen = es[0].isIntersecting; run(); }, { threshold: .35 }).observe(sg);
    document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]').forEach(function (t) { t.addEventListener('click', function () { setTimeout(run, 0); }); });
    show(0); if (reduce) setMode('explore'); else syncBtn();
  });

"""
MP_JS = MP_JS.replace('__PLAY__', repr(I['play'])).replace('__PAUSE__', repr(I['pause'])).replace('__MAX__', repr(_l('maximize-2'))).replace('__MIN__', repr(_l('minimize-2')))
