"""Case-study template (v1.8), first instance: Mensio.
Structure (Leah Kim): back link + eyebrow -> title + badges -> summary panel -> StatRow ->
sticky InPageNavigation + sections with ImageFrame -> learnings -> more case studies (Card --showcase).
Built only from design-system components; page CSS composes them with semantic tokens.
Copy is ported from projects/mensio.html. Images are still placeholders there, so figures show an
"Image to come" slot with the planned content as text.
Run: python3 design-system/tools/previews/src/casestudy.py  ->  mensio/index.html
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import I, S, showcase, _l
import cs_parts as CS
import mensio_parts as MP
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
tokens = open(os.path.join(REPO, 'design-system', 'css', 'tokens.css')).read()
comps = open(os.path.join(REPO, 'design-system', 'css', 'components.css')).read()
VER = 'v1.9'
NAME = 'Serena Daswani'

import re
A = 'assets/'  # project media, relative to mensio/index.html

_fig = [0]
def fig(caption, planned, ratio='16x10', variant=''):
    """ImageFrame with an empty slot. Swap the fallback div for <img alt="..."> once the asset exists."""
    _fig[0] += 1
    n = f'{_fig[0]:02d}'
    return (f'<figure class="pm-frame{variant}"><div class="pm-frame__stage">'
            + ('<div class="pm-frame__chrome" aria-hidden="true"><b></b></div>' if 'browser' in variant else '') +
            f'<div class="pm-media pm-media--{ratio}" role="img" aria-label="Image to come: {planned}">'
            f'<div class="pm-media__fallback">{I["image"]}<span>Image to come</span><span>{planned}</span></div></div></div>'
            f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {n}</span><span>{caption}</span></figcaption></figure>')

def stats(items, cls=''):
    return f'<dl class="pm-stats{cls}">' + ''.join(f'<div class="pm-stats__item"><dt class="pm-stats__label">{l}</dt><dd class="pm-stats__value">{v}</dd></div>' for v, l in items) + '</dl>'

def meta(rows):
    return '<dl class="pm-meta">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'

def points(items, cls='cs-points'):
    """Numbered title + description list."""
    return f'<ol class="{cls}">' + ''.join(f'<li><span class="pm-meta-text" aria-hidden="true">{i+1:02d}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for i, (t, d) in enumerate(items)) + '</ol>'

def panel(title, body, cls='', pid=''):
    return (f'<section class="pm-panel{cls}" aria-labelledby="{pid}"><div class="pm-panel__header"><h4 class="pm-panel__title" id="{pid}">{title}</h4></div>'
            f'<div class="pm-panel__body">{body}</div></section>')

SECTIONS = [  # id, TOC label (the older Mensio page's structure and labels, 2026-11-30)
    ('overview', 'Overview'), ('assumption', 'Starting assumption'), ('problem', 'The problem'), ('oldbuilder', 'The old builder'), ('interviews', 'Analyst interviews'),
    ('roadmap', 'Wishlist to roadmap'), ('exploration', 'Navigating the mess'),
    ('solution', 'The solution'), ('reflection', 'Impact &amp; reflection')]

def section(sid, eyebrow, title, body, q=''):
    """q: the question the section answers, set above its statement heading (Mensio pilot, 2026-12-17, after bradleyziffer.com)."""
    qh = f'<span class="cs-q">{q}</span>' if q else ''
    return (f'<section class="cs-section" id="{sid}" aria-labelledby="h-{sid}">'
            f'<p class="cs-eyebrow">{eyebrow}</p><h2 class="cs-h2" id="h-{sid}">{qh}{title}</h2>{body}</section>')

# Mensio pilot (Serena, 2026-12-17; DRAFT copy): goals up front, scored at the end; one big-number moment; tradeoff notes
GOALS = [('Customers build their own charts', 'Without emailing an analyst first.'),
         ('Analysts get their time back', 'Less time on requests and cleanup.'),
         ('Charts come out right the first time', 'Fewer pulls sent back for rework.')]
SCORE = [('Shipped', 'Live now. Early customer feedback, via stakeholders: “This is awesome, makes it way easier.”'),
         ('To measure', 'We’ll track custom requests to the analytics team and the hours analysts spend on them.'),
         ('To measure', 'Guardrails flag bad combinations before Fetch. We’ll track how many pulls come back for rework.')]

def goals(rows=None):
    rows = rows or GOALS
    return ('<div class="ms-goals"><p class="ms-goals__k">What we set out to do</p><ol class="ms-goals__l">'
            + ''.join(f'<li><h3 class="ms-goals__h">{t}</h3><p>{d}</p></li>' for t, d in rows) + '</ol></div>')

def _st(st):
    """A status (Shipped / To measure) as a dot and caps label, or a measured figure (starts with a digit) as a 32px stat."""
    if st[:1].isdigit():
        return f'<p class="ms-score__fig">{st}</p>'
    return f'<p class="ms-score__st" data-st="{"done" if st == "Shipped" else "open"}"><i aria-hidden="true"></i>{st}</p>'

def scorecard(rows=None, score=None, k='Where it landed'):
    """A status of None drops the status row (the label carries it, e.g. 'How each goal shipped')."""
    rows, score = rows or GOALS, score or SCORE
    plain = all(st is None for st, _ in score)
    return (f'<div class="ms-score"><p class="ms-goals__k">{k}</p><ol class="ms-score__l{" ms-score__l--plain" if plain else ""}">'
            + ''.join(f'<li><h3 class="ms-goals__h">{t}</h3>{_st(st) if st else ""}<p class="ms-score__t">{d}</p></li>'
                      for (t, _), (st, d) in zip(rows, score)) + '</ol></div>')

def big(n, k, line, sub):
    return (f'<div class="ms-big"><p class="ms-goals__k">{k}</p><div class="ms-big__row"><p class="ms-big__n">{n}</p>'
            f'<div class="ms-big__t"><p class="ms-big__h">{line}</p><p>{sub}</p></div></div></div>')

def tradeoff(t):
    return f'<aside class="ms-to"><p class="ms-to__k">Tradeoff</p><p class="ms-to__t">{t}</p></aside>'

def lede(*ps):
    return '<div class="cs-prose">' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'

STEPS = ['Client emails one line', 'Analyst follows up', 'Call if too complex', 'Analyst builds the pull',
         'Manager reviews', 'Export, clean in Excel', 'Send to client', 'Revise']

def vis(content, caption='', cls=''):
    """ImageFrame around a built visual (diagram, mockup, chart), numbered like fig(); no caption, no number."""
    if not caption:
        return f'<figure class="pm-frame{cls}"><div class="pm-frame__stage">{content}</div></figure>'
    _fig[0] += 1
    return (f'<figure class="pm-frame{cls}"><div class="pm-frame__stage">{content}</div>'
            f'<figcaption class="pm-frame__caption"><span class="pm-frame__index">Fig. {_fig[0]:02d}</span><span>{caption}</span></figcaption></figure>')

def sub(label, title):
    """A subsection inside a section: its label above an h3 (from the older page's subsections)."""
    return f'<div class="cs-sub"><p class="cs-sub__k">{label}</p><h3 class="cs-h3">{title}</h3></div>'


def explore_rows():
    n0 = _fig[0] + 1
    _fig[0] += len(MP.TURNS)
    return MP.explore_bento(n0)

QA_COLS = [('To fix', [('P0', 'Save &amp; Fetch stays enabled with no date range', 'Guided Setup'), ('P1', 'Tooltip covers the Next button on small screens', 'Metrics')]),
           ('In review', [('P1', 'Seasons dates don’t fill in after picking a year', 'Date range'), ('P2', 'Selection pills overflow without Show less', 'Edit chart')]),
           ('Done', [('P2', 'Stepper spacing differs between steps', 'Guided Setup'), ('P3', 'Preset tags use the wrong text style', 'Presets'), ('P4', 'Icon size in the chart bar', 'Chart bar')])]

BODY = ''.join([  # copy matches Serena's latest Mensio build (landing preview artifact C1XbodJG, mensio.html), 2026-11-30
    section('overview', 'Overview', 'We let customers build their own charts, without an analyst.', q='What did we set out to change?', body=
        # cut plan (Serena, 2026-12-10): the reach stats fold into one lede; the "…but customers couldn't" h3 goes
        lede('Mensio tracks brand exposure across 185 TV networks and 2,000+ social handles, but customers couldn’t get that data out on their own, so they asked Mensio’s analysts to pull it.',
             'Another product designer and I co-led the redesign: Guided Setup, a step-by-step wizard with presets, shipped in 14 weeks.')
        + goals()
        + vis(CS.before_after(f'{A}screens/old-builder-add-metric.webp', 'Before: the Add Metric dialog listing every metric at once',
                              f'{A}screens/new-metrics.webp', 'After: Guided Setup on the Metrics step, with a metric group chosen and its usual metrics pre-selected',
                              'Every metric in one dialog, with no order and no guidance.', 'Five steps in a fixed order, with the usual metrics pre-selected.', w=1440, h=821))),

    section('assumption', 'Starting assumption', 'We assumed customers were our primary users. We were wrong.', q='Who actually builds the charts?', body=
        # customer groups came first (Serena): the first analytics-team conversations sorted customers into groups
        lede('Our stakeholder interviews with the analytics team came first. What we heard led us to sort customers into four buckets by how they use Mensio.')
        + vis(MP.customer_map(), 'How often they use Mensio vs. how much they trust themselves. Circle size shows each group’s share of users.')
        + lede('We planned to start with customer pain points. Those conversations changed that.')
        # Each panel holds its evidence (Serena, 2026-11-30): the emails customers sent analysts in What we assumed,
        # a customer's session in What we found; both wells 16:10, aligned to the panels' bottoms
        + '<div class="cs-pair cs-pair--ev">'
        + panel('What we assumed', '<p>Customers built their own charts.</p>'
                + CS.email_well('A customer asked an analyst to check their own pull', only='brand', fit=640, wide=True), ' pm-panel--tonal', 'p-assumed')
        + panel('What we found', '<p>Analysts built them, so we studied their workflow.</p>'
                + CS.clip(f'{A}analyst-session.mp4', f'{A}screens/analyst-session-poster.webp', 'Screen recording: an analyst picks creatives and asset types in the old builder, then hits a vague “Invalid selection combinations” error', 1908, 932, 'An analyst’s session in the old builder',
                          [(0, 'An analyst picks two groupings: Asset Types and Creative Groups'),
                           (3.7, 'No warning: every requirement shows as met'),
                           (4.9, 'Fetch fails with a vague “Invalid selection combinations”')]), '', 'p-found')
        + '</div>'),

    section('problem', 'The problem', 'Every custom chart went through an analyst.', q='Why did every chart need an analyst?', body=
        lede('A one-line customer email became an eight-step process across three roles and three tools.')
        + vis(CS.timeline(), 'A custom request, before and after.')
        + big('85%', 'Impact on analysts', 'of an analyst’s day went to custom requests, exports and cleanup.',
              'Requests came in faster than two analysts could answer them, and mistakes surfaced weeks later, after the customer had already used the data.')
        + stats([('~1 day', 'End to end, per request'), ('1 in 3', 'Requests came back for rework')], ' pm-stats--sm')
        + sub('Impact on the business', 'Customers couldn’t see Mensio’s value or potential unless they used it themselves.')
        + lede('Customers rarely used Mensio after the demo, so buyers couldn’t speak to its value at renewal. Its full value was only reachable through the analytics team.')),

    # Draft callouts on the only old screen we have (Serena will name 3–5 issues and send exports)
    section('oldbuilder', 'The old builder', 'The old builder showed every option and explained none.', q='Why couldn’t customers do it themselves?', body=
        # the old builder, start to finish, with the UX issues on each screen (Serena: add the issues to the old screens)
        vis(MP.old_scroll([
            ('Start', f'{A}screens/old-builder-blank.webp', 1440, 821, 'The old chart builder on a new chart: an empty canvas, one Add button and three requirements to meet.',
             [('Blank start', 'One Add button for everything, and no hint where to begin.', 12.4, 12.6, (3.6, 9.0, 12.1, 16.3))]),
            ('Add a metric', f'{A}screens/old-builder-add-metric.webp', 1440, 821, 'The old Add Metric dialog: nine categories of metrics as checkboxes, a selection count, and Done and Cancel buttons.',
             [('No guidance', 'It says how many to pick, not which ones.', 6.6, 13.6, (7.2, 11.4, 36.4, 16.1)),
              ('Too many options', 'Every metric in one long list.', 28.6, 17.9, (8.1, 16.4, 91.9, 87.1))]),
            ('Ready to fetch', f'{A}screens/old-builder-chips.webp', 1440, 821, 'The old builder after adding a metric, date range, filter and grouping: one row of chips, all requirements checked, and Fetch enabled.',
             [('No sense of order', 'Every choice lands in one row, with nothing grouping related ones.', 12.6, 12.0, (12.6, 9.3, 51.9, 14.9)),
              ('Unchecked choices', 'Bad combinations pass, then fail later with vague errors.', 86.6, 12.4, (88.1, 9.3, 94.4, 15.6))])]),
            'The old builder, from a blank canvas to Fetch.', ' ms-osf')),

    section('interviews', 'Analyst interviews', 'We studied the analyst workflow to rebuild it for customers.', q='How do analysts get a pull right?', body=
        lede('We used Mensio daily and interviewed the two analysts who handled customer requests.')
        + vis(MP.finding_map(), 'What analysts told us: four findings and the figure behind each.')
        # The insight closes this section (was its own section)
        + '<h3 class="cs-h3">The process lived in analysts’ heads.</h3>'
        + lede('Accurate pulls depend on knowing which filters go together, like adding home, neutral and non-game filters with teams. None of it was written down.')
        + MP.callout('Hypothesis', 'If the product asks the questions an analyst would, in the order they’d ask them, customers can build the right chart without one.')
        + MP.thesis()),  # the thesis diagram (Serena, 2026-12-14)

    section('roadmap', 'Wishlist to roadmap', 'We merged stakeholder requests and research into one roadmap.', q='What should we build first?', body=
        lede('Stakeholders brought a wishlist. We kept what the interviews backed up: Guided Setup, options that only appear when they fit, and six presets for the most common questions.')
        + vis(MP.wizard(), 'The stakeholders’ left-to-right vision: one decision at a time.')
        + lede('With no PM, another product designer and I ran this roadmap and triaged QA by priority for 14 weeks.')),

    section('exploration', 'Navigating the mess', 'Three flow variations led to our final wizard.', q='What shape should the flow take?', body=
        lede('Feedback from analysts, engineers and stakeholders shaped each version. Engineers set the rules for valid chart combinations, so every version worked within them, and we asked for a Seasons API to fill in dates.')
        + explore_rows()
        + tradeoff('Folding the Custom path into Guided Setup took the blank canvas away from power users. The two paths overlapped so much that offering both added a decision before every chart, so we kept one path and carried power users’ shortcuts into it as Frequently Selected Options.')),  # a bento since 2026-12-14 (Serena): one long cell, two half cells, no tabs

    section('solution', 'The solution', 'Four design decisions shaped Guided Setup.', q='What makes Guided Setup work?', body=
        MP.features()
        + tradeoff('Presets answer the six most common questions, not every question. Each extra preset is one more choice to scan before starting, so we began with these and let Guided Setup cover the rest.')  # alternating screen + text rows (Serena, 2026-12-14, after bradleyziffer.com); the bento grid is retired
        + sub('Step by step', 'Building a chart, from first click to the finished table.')
        + vis(MP.guided_steps(), 'Guided Setup, step by step: watch the prototype, or explore each screen.')),  # Design × engineering split (Serena, 2026-12-14): backend rules → Navigating the mess; ownership → Wishlist to roadmap

    section('reflection', 'Impact &amp; reflection', 'Customers now build their own charts.', q='Did it work?', body=
        stats([('~10 min', 'From question to chart, down from about a day'), ('−40%', 'Custom requests to analysts'), ('3×', 'Charts built by customers')], ' pm-stats--sm')
        + '<p class="pm-meta-text cs-proj">Projected, not yet measured.</p>'
        + scorecard()
        # the analyst's quote sits with the impact it describes, not in the lesson (Serena, 2026-12-15)
        + '<figure class="cs-quote"><blockquote><p>“If clients could pull all of the relevant data they need themselves, that would free up a ton of time each week.”</p></blockquote><figcaption>Analyst B, on what self-serve would change for the team</figcaption></figure>'
        + '<div class="cs-pair">'
        + vis(MP.shot(f'{A}screens/impact-scatterplot.webp', 1440, 1024, 'A scatterplot of average equivalency against media value by network, built from a preset.'),
              'New chart types: a scatterplot preset analysts had never built for clients.')
        + vis(MP.shot(f'{A}screens/impact-exclusion-filters.webp', 1440, 1024, 'The Filters step with exclusion filters for sub-verticals checked and a line explaining why to exclude them.'),
              'Filters understood: exclusion filters now say what they remove, and why.')
        + '</div>'
        # one first-person lesson and one line on what's next (Serena, 2026-12-01: tighter than three lesson cards)
        # what I learned beside a sticky question (Serena, 2026-12-14, after bradleyziffer.com)
        + '<div class="ms-learn"><p class="ms-learn__q" aria-hidden="true">What did I learn from this work?</p><div class="ms-learn__body">'
          '<h3 class="ms-learn__h">The best guided flow is an expert’s questions, asked at the right moment.</h3>'
          '<p>Analysts didn’t need to build charts for customers. They needed to ask the right questions in the right order, and Guided Setup now asks them.</p>'
          '<h3 class="ms-learn__k">What’s next</h3>'
          '<p>A Data Explorer revamp will bring custom charts and dashboards to more customers and simplify its core workflows. Along the way, we’ll measure adoption across a renewal cycle.</p>'
          '</div></div>'),
])


# More case studies on Mensio: the landing's brand cards (landing.card: brand colour, white logo, title, tags),
# each with a real screen from its project in place of the white placeholder. Same CSS as the landing's cards.
# Every case study ends with real cards for two other projects (render picks them by the page's card id unless the page
# passes its own 'more'). Apple isn't offered as a next read yet: its card has no public screenshot.
MORE_SHOT = {'mensio': ('../mensio/index.html', '../mensio/assets/screens/new-metrics.webp', 'Mensio on a laptop: a brand partner’s request beside the finished trend line chart'),
             'procense': ('../procense/index.html', '../procense/assets/screens/landscape-qc-tests.webp', 'Procense on a tablet: the QC tests screen'),
             'omni': ('../omnisynkai/index.html', '../omnisynkai/assets/screens/03-listing-autofilled.jpg', 'OmniSynkAI on a laptop: a product listing filled in by AI autofill')}
NEXT_READS = {'mensio': ['procense', 'omni'], 'procense': ['mensio', 'omni'], 'omni': ['mensio', 'procense'], 'apple': ['mensio', 'procense']}
MORE_MENSIO = [('procense', '../procense/index.html', '../procense/assets/screens/landscape-qc-tests.webp', 'Procense on a tablet: the QC tests screen'),
               ('omni', '../omnisynkai/index.html', '../omnisynkai/assets/screens/03-listing-autofilled.jpg', 'OmniSynkAI on a laptop: a product listing filled in by AI autofill')]
def more_cards(items):
    """The landing's brand cards for the next reads (Serena, 2026-12-01): the project's device, the same as the landing carousel
    (Mensio and OmniSynkAI on the laptop, Procense on the tablet, each on its final frame), docked in the card's bottom-right
    corner and cropped by its edges; the whole device lifts with the card on hover. The logo sits above the title and a
    "View case study" link sits top right (the whole card is the link)."""
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import landing as L
    import mensio_hero as MH, procense_hero as PH, omnisynkai_hero as OH
    art = {'mensio': lambda: MH.card('../mensio/assets/screens/'), 'procense': lambda: PH.card('../procense/assets/screens'),
           'omni': lambda: OH.card('../omnisynkai/assets/hero', uid='more')}
    by = {q[0]: q for q in L.FEATURED + L.MORE}
    out = ''
    for k, href, img, alt in items:
        k_, t, sub, b, e, _ = by[k]
        shot = f'<div class="lp-shot lp-shot--dev lp-shot--{k}" role="img" aria-label="{alt}">{art[k]()}</div>'
        h = L.card((k, t, sub, b, e, href)).replace('<div class="lp-shot" aria-hidden="true"></div>', shot)
        h = h.replace('<div class="pm-card__copy">', f'<div class="pm-card__copy"><span class="cs-more__cta" aria-hidden="true">View case study{I["arrow"]}</span>', 1)
        out += f'<li>{h}</li>'
    css = L.PAGE_CSS[L.PAGE_CSS.index('/* Project cards (after Apple Music'):L.PAGE_CSS.index("/* ===== Landing composition")]
    used = {k for k, *_ in items}
    if 'mensio' in used: css += MH.CSS + MH.CARD_CSS
    if 'procense' in used: css += PH.CSS + PH.CARD_CSS
    if 'omni' in used: css += OH.CSS + OH.CARD_CSS
    css += """
/* Devices in the docked shot: no white fill or frame of their own; each device fills the shot from its top-left corner and
   runs past the card's right and bottom edges like a screenshot would. The shot, device included, is what lifts on hover. */
.lp-shot--dev { container-type: size; overflow: visible; background: none; box-shadow: none; }
.lp-shot--dev::after { display: none; }
/* The showcase card styles every image in its shot (16:10 crop, border, corner radius, an 8px lift on hover). Inside a device
   those images are the screen's own layers, so none of that applies: the screen stays put and only the device lifts. */
.pm-card--showcase .lp-shot--dev img { aspect-ratio: auto; max-width: none; box-shadow: none; border-radius: inherit; transform: none !important; transition: none; }
.lp-shot--dev .mh.mh--card .md, .lp-shot--dev .oh.oh--card .od { --u: 1.74cqw; left: 0; top: 0; transform: none; }
.lp-shot--dev .md-base, .lp-shot--dev .od-base { display: none; }
.lp-shot--dev .mh--card .mh-q { left: calc(1.5 * var(--u)); top: calc(19 * var(--u)); }
.lp-shot--dev .ph--card .ph-stage { --u: 1.92cqw; left: calc(-24 * var(--u)); top: calc(-1.65 * var(--u)); transform: none; }
/* Copy: the logo above the title (not top right), and "View case study" top right */
.cs-more .lp-tint .pm-card__copy > .lp-card-logo { position: static !important; margin: 0 0 var(--space-4) !important; }
.cs-more .lp-tint .pm-card__copy { padding-right: var(--space-8) !important; }
.cs-more .lp-tint .pm-card__meta { margin-right: 0 !important; }
.cs-more__cta { position: absolute; z-index: 1; top: var(--space-8); right: var(--space-8); display: inline-flex; align-items: center; gap: var(--space-2);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-on-image); }
.cs-more__cta .pm-icon { width: 16px; height: 16px; }
@media (hover: hover) { .cs-more .pm-card:hover .cs-more__cta { text-decoration: underline; text-underline-offset: .2em; } }
@media (prefers-reduced-motion: no-preference) { .cs-more__cta .pm-icon { transition: transform var(--motion-duration-base) var(--motion-ease); }
  @media (hover: hover) { .cs-more .pm-card:hover .cs-more__cta .pm-icon { transform: translateX(2px); } } }
@container pm-showcase (max-width: 479px) { .cs-more__cta { top: var(--space-6); right: var(--space-6); } }
"""
    return out, css

# The landing page the case study links back to (2026-11-16: the carousel is the landing)
LANDING = '../index.html'  # the landing is the site root
# Each case study's card on the landing carousel (its #work-<id> opens on that card)
CARD_ID = {'mensio': 'mensio', 'procense': 'procense', 'apple': 'apple', 'omnisynkai': 'omni'}
# Link previews (Slack, LinkedIn, email): title, one-line description, 1200 x 630 image in assets/og/ (made from each
# landing card's art). Absolute URLs, because preview crawlers need them. The descriptions are the landing cards' own lines.
SITE = 'https://serenadaswani.github.io/portfolio/'
META = {'mensio': ('Mensio: redesigning a custom chart builder for self-serve data analysis', 'Empowered customers to explore and visualize data without analyst support.'),
        'procense': ('Procense: digitizing manufacturing QA forms', 'Unified batch records and SOPs into a traceable digital workflow, helping a customer run batches 10% faster.'),
        'apple': ('Redesigning QA report creation for internal teams', 'Simplified report creation, organization, and review across internal QA teams.'),
        'omni': ('OmniSynkAI: AI autofill for e-commerce listings', 'Helped sellers generate, refine, and customize product listings with AI.')}
def meta_tags(cid, folder):
    if cid not in META: return ''
    t, d = META[cid]; url = f'{SITE}{folder}/'
    return (f'<meta name="description" content="{d}">\n<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="article">\n<meta property="og:site_name" content="Serena Daswani">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{SITE}assets/og/{cid}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n')
# The theme choice is shared by every page (localStorage), applied before the page draws so there's no flash
THEME_HEAD = '<script>try{var t=localStorage.getItem("pm-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>'

MORE = [('chart', 'Placeholder project', 'Your second strongest project.', ['Product design'], 'Placeholder'),
        ('queue', 'Placeholder project', 'A supporting project.', ['Product design'], 'Placeholder')]

PAGE_CSS = r"""
/* Page background: white in light (the system's canvas token stays paper); dark is unchanged */
@media (prefers-color-scheme: light) { :root:not([data-theme="dark"]) { --color-bg-canvas: var(--white); } }
[data-theme="light"] { --color-bg-canvas: var(--white); }
body { background: var(--color-bg-canvas); }
/* ===== Case-study composition (v1.8) =====
   Header (back link, eyebrow, title, badges, summary panel, StatRow) -> 220px sticky InPageNavigation + reading column
   (>=1024px container; a horizontal strip above the content below that) -> more case studies (Card --showcase, two-up). */
html { scroll-padding-top: var(--space-16); }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
body { margin: 0; font-family: var(--font-sans); background: var(--color-bg-canvas); color: var(--color-text-primary); }
.cs { container-type: inline-size; padding-left: env(safe-area-inset-left, 0px); padding-right: env(safe-area-inset-right, 0px); }
.cs-wrap { max-width: var(--content-max-width); margin: 0 auto; padding: var(--space-6) var(--space-4) var(--space-16); }
@container (min-width: 768px) { .cs-wrap { padding: var(--space-10) var(--space-10) var(--space-24); } }

.cs-top { position: fixed; z-index: 30; right: max(var(--space-6), env(safe-area-inset-right)); bottom: max(var(--space-6), env(safe-area-inset-bottom));
  box-shadow: var(--shadow-md); opacity: 0; transform: translateY(var(--space-2)); pointer-events: none; }
.cs-top.is-on { opacity: 1; transform: none; pointer-events: auto; }
@media (prefers-reduced-motion: no-preference) { .cs-top { transition: opacity var(--motion-duration-base) var(--motion-ease), transform var(--motion-duration-base) var(--motion-ease); } }
@media (max-width: 599px) { .cs-top { right: var(--space-4); bottom: var(--space-4); padding-inline: 0; width: var(--control-min-target, 44px); min-height: var(--control-min-target, 44px); border-radius: 50%; } .cs-top__t { display: none; } }
.cs-bar { display: flex; align-items: center; justify-content: space-between; gap: var(--space-4); margin-bottom: var(--space-6); }
.cs-back { display: inline-flex; align-items: center; gap: var(--space-1); }
.cs-back .pm-icon { flex: none; width: 16px; height: 16px; }

.cs-head { display: grid; gap: var(--space-5); }
.cs-head .pm-card__eyebrow { margin: 0; }
.cs-title { margin: 0; font-size: var(--type-display-lg); line-height: var(--line-display-lg); font-weight: var(--weight-display-lg); letter-spacing: var(--tracking-display-lg); font-stretch: var(--font-width-display); text-wrap: pretty; }
.cs-badges { display: flex; flex-wrap: wrap; gap: var(--space-2); list-style: none; margin: 0; padding: 0; }
/* TL;DR panel, after leahkim.design's table-redesign case: the heading on the left like the landing's "About me"
   (h3 size, 500), the background / problem / approach / outcome rows on the right with a hairline between them,
   and the numbers underneath in the same container, divided by vertical rules. Side by side from 768px, the heading 48px from the rows. */
/* Project facts: their own row above the TL;DR, four across from 768px (two across on phones), label over text; each list item is its own dd, one per line */
.cs-facts { margin-top: var(--space-10); }
.cs-facts__list { margin: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-6) var(--space-6); }
@container (min-width: 768px) { .cs-facts__list { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--space-8); } }
.cs-facts__list dt { margin-bottom: var(--space-1); font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-tertiary); }
.cs-facts__list dd { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-primary); text-wrap: pretty; }
.cs-tldr { margin-top: var(--space-10); padding: var(--panel-p); display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-8); }
.cs-tldr__head { display: grid; gap: var(--space-6); align-content: start; }
.cs-tldr__h { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); color: var(--color-text-primary); }
.cs-tldr__body { container: cs-tldr / inline-size; min-width: 0; display: grid; gap: var(--space-8); }
.cs-tldr__rows { margin: 0; display: grid; }
.cs-tldr__row { display: grid; gap: var(--space-1); padding: var(--space-5) 0; border-top: 1px solid var(--color-border-subtle); }
.cs-tldr__row:first-child { border-top: 0; padding-top: 0; }
.cs-tldr__row:last-child { padding-bottom: 0; }
.cs-tldr__row dt { font-size: var(--type-body-sm); line-height: var(--line-body-md); color: var(--color-text-tertiary); }
.cs-tldr__row dd { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-primary); text-wrap: pretty; }
@container cs-tldr (min-width: 560px) { .cs-tldr__row { grid-template-columns: 9rem minmax(0, 1fr); column-gap: var(--space-6); } }
/* Numbers: one column with rules between on narrow bodies; three across with vertical rules from 420px; StatRow --sm (h2-size values), like the stats in the case-study body */
.pm-stats.cs-tldr__stats { grid-template-columns: minmax(0, 1fr); gap: 0; padding-top: 0; }
.cs-tldr__stats .pm-stats__item { justify-content: flex-end; padding: var(--space-5) 0; border-top: 1px solid var(--color-border-subtle); } /* values share a top line even when labels wrap */
.cs-tldr__stats .pm-stats__item:last-child { padding-bottom: 0; }
@container cs-tldr (min-width: 420px) {
  .pm-stats.cs-tldr__stats { grid-template-columns: repeat(3, minmax(0, 1fr)); padding-top: var(--space-8); border-top: 1px solid var(--color-border-subtle); }
  .cs-tldr__stats .pm-stats__item { padding: 0 var(--space-6); border-top: 0; border-left: 1px solid var(--color-border-subtle); }
  .cs-tldr__stats .pm-stats__item:first-child { padding-left: 0; border-left: 0; }
}
@container (min-width: 768px) {
  /* The heading takes only its own width; the rows get the rest, 48px from it */
  .cs-tldr { grid-template-columns: max-content minmax(0, 1fr); column-gap: var(--space-12); }
}

.cs-body { display: grid; gap: var(--space-8); margin-top: var(--space-16); grid-template-columns: minmax(0, 1fr); }
.cs-toc { position: sticky; top: 0; z-index: 1; background: var(--color-bg-canvas); padding-block: var(--space-2); margin-inline: calc(var(--space-4) * -1); padding-inline: var(--space-4); }
@container (min-width: 1024px) {
  .cs-body { grid-template-columns: 220px minmax(0, 1fr); gap: var(--space-16); }
  .cs-toc { top: var(--space-10); align-self: start; margin: 0; padding: 0; background: none; }
}
.cs-main { min-width: 0; display: grid; gap: var(--space-24); max-width: 760px; }

.cs-section { display: grid; gap: var(--space-6); }
.cs-section > .pm-frame, .cs-section > .cs-pair, .cs-section > .cs-table-wrap { margin-block: var(--space-2); }
.cs-eyebrow { margin: 0 0 calc(var(--space-4) * -1); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-h2 { margin: 0; font-size: var(--type-h2); line-height: var(--line-h2); font-weight: var(--weight-h2); letter-spacing: var(--tracking-h2); text-wrap: balance; }
.cs-h3 { margin: var(--space-6) 0 calc(var(--space-2) * -1); font-size: var(--type-h4); line-height: var(--line-h4); font-weight: var(--weight-h4); letter-spacing: var(--tracking-h4); text-wrap: balance; }
.cs-h4 { margin: 0 0 var(--space-1); font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); }
.cs-prose { display: grid; gap: var(--space-4); max-width: var(--reading-max-width); }
.cs-prose p, .cs-iter p { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }
.cs-section .pm-panel__body p { margin: 0; }
.cs-goal { font-size: var(--type-h4) !important; line-height: var(--line-h4) !important; color: var(--color-text-primary); }

.cs-pair { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
@container (min-width: 768px) { .cs-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

.cs-steps { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-2); grid-template-columns: repeat(2, minmax(0, 1fr)); }
@container (min-width: 768px) { .cs-steps { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.cs-steps li { display: grid; gap: var(--space-2); align-content: start; padding: var(--space-3); border-radius: var(--radius-sm); background: var(--color-bg-elevated); box-shadow: 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); font-size: var(--type-body-sm); line-height: var(--line-body-sm); }

.cs-points { list-style: none; margin: 0; padding: 0; display: grid; }
.cs-points li { display: grid; grid-template-columns: var(--space-8) minmax(0, 1fr); gap: var(--space-2); padding: var(--space-4) 0; border-top: 1px solid var(--color-border-subtle); }
.cs-points li > .pm-meta-text { line-height: var(--line-body-md); }
.cs-points h4 { margin: 0 0 var(--space-1); font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); }
.cs-points p { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
@container (min-width: 768px) { .cs-points--grid { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-8); } }

.cs-quote { margin: var(--space-4) 0; padding-left: var(--space-6); border-left: 2px solid var(--color-border-strong); display: grid; gap: var(--space-3); }
.cs-quote blockquote { margin: 0; }
.cs-quote blockquote p { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); text-wrap: balance; }
.cs-quote figcaption { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }

.cs-table-wrap { overflow-x: auto; border-radius: var(--radius-md); box-shadow: 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); background: var(--color-bg-elevated); }
.cs-table { width: 100%; min-width: 600px; border-collapse: collapse; font-size: var(--type-body-sm); line-height: var(--line-body-sm); }
.cs-table th { text-align: left; padding: var(--space-3) var(--space-4); font-size: var(--type-label); line-height: var(--line-label); font-weight: var(--weight-regular); color: var(--color-text-tertiary); background: var(--color-bg-surface); }
.cs-table td { vertical-align: top; padding: var(--space-4); border-top: 1px solid var(--color-border-subtle); color: var(--color-text-secondary); }
.cs-table td b { display: block; margin-bottom: var(--space-1); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.cs-table td:last-child { background: var(--color-action-selected-bg); }
.cs-table td:last-child b { color: var(--color-action-selected-text); }

.cs-iter { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); align-items: center; }
@container (min-width: 768px) { .cs-iter { grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: var(--space-8); } }

.cs-more { margin-top: var(--space-24); padding-top: var(--space-10); border-top: 1px solid var(--color-border-subtle); display: grid; gap: var(--space-6); }
.cs-more .cs-h2 { font-size: var(--type-h3); line-height: var(--line-h3); }
.cs-colophon { margin: var(--space-16) 0 0; }
/* Hero: an empty ImageContainer well (21:9, 16:9 under 768px) until the hero art is ready; hero() above is kept for later */
.cs-hero-well { margin-bottom: var(--space-10); }
.cs-nowrap { white-space: nowrap; }


/* View toggle: Tabs --segmented as a full-width block; panels hold page content, so they keep the page's own type */
.cs-views { margin-top: var(--space-10); }
.cs-views > .pm-tabs__list { display: flex; width: 100%; box-sizing: border-box; }
.cs-views > .pm-tabs__list > .pm-tabs__tab { flex: 1 1 0; justify-content: center; }
/* Selected tab: elevated fill and shadow-xs, no ring (Serena, 2026-11-16) */
.cs-views > .pm-tabs__list > .pm-tabs__tab[aria-selected="true"] { box-shadow: var(--shadow-xs); }
.cs-views > .pm-tabs__panel { padding-top: var(--space-8); font-size: inherit; line-height: inherit; color: inherit; }
.cs-views > .pm-tabs__panel:focus-visible { outline-offset: var(--space-2); }
.cs-views .cs-tldr { margin-top: 0; }
.cs-views .cs-body { margin-top: 0; }
"""

HERO_WELL = f'''  <div class="pm-media pm-media--21x9 cs-hero-well" role="img" aria-label="Hero image to come">
    <div class="pm-media__fallback">{I["image"]}<span>Hero image to come</span></div>
  </div>'''

def render(p):
    """Write one case study. p: page_title, header (badges, title, facts), tldr (rows + stats), sections [(id, label)], body, out;
    optional hero (markup replacing the empty hero well), head_extra (extra <head> tags, e.g. a font) and tldr_after
    (content after the TL;DR panel, inside the TL;DR view)."""
    one = bool(p.get('detailed_only'))  # Serena, 2026-12-14: the TL;DR tab is hidden on Mensio; At a glance opens Detailed instead
    cur = ' aria-current="location"'
    cid = CARD_ID.get(p['out'].split('/')[0], '')
    more_html, more_css = p.get('more'), ''
    if not more_html and cid in NEXT_READS:
        more_html, more_css = more_cards([(k,) + MORE_SHOT[k] for k in NEXT_READS[cid]])
    if not more_html:
        more_html = ''.join(f'<li>{showcase(k, t, s, b, e, href=LANDING, more="")}</li>' for k, t, s, b, e in MORE)
    toc = ''.join(f'<li><a class="pm-toc__item" href="#{sid}"{cur if i == 0 else ""} data-spy>{label}</a></li>' for i, (sid, label) in enumerate(p['sections']))
    page = f'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{META[CARD_ID.get(p['out'].split('/')[0], '')][0] + ' · Serena Daswani' if CARD_ID.get(p['out'].split('/')[0]) in META else p["page_title"]}</title>
{meta_tags(CARD_ID.get(p['out'].split('/')[0], ''), p['out'].split('/')[0])}{THEME_HEAD}
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&display=swap">
{p.get("head_extra", "")}<style>
/* ===== Paper × Midnight {VER} · tokens.css (verbatim) ===== */
{tokens}
/* ===== Paper × Midnight {VER} · components.css (verbatim) ===== */
{comps}
{PAGE_CSS}{p.get("css", "")}{more_css}
</style>

<div class="cs" id="top">
<div class="cs-wrap">
  <div class="cs-bar">
    <a class="pm-link cs-back" href="{LANDING}#work-{CARD_ID.get(p['out'].split('/')[0], '')}">{I["prev"]}All work</a>
    <span class="pm-tooltip-anchor">
      <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon pm-btn--xs" id="cs-theme" aria-labelledby="cs-theme-tip"><span class="cs-theme__moon">{I["moon"]}</span><svg class="cs-theme__sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg></button>
      <span role="tooltip" id="cs-theme-tip" class="pm-tooltip pm-tooltip--bottom" style="left:auto;right:0;transform:none">Switch to dark mode</span>
    </span>
  </div>

{p.get("hero") or HERO_WELL}

{p["header"]}

  <div class="pm-tabs pm-tabs--segmented cs-views" data-views>
  <div role="tablist" aria-label="Case study view" class="pm-tabs__list"{" hidden" if one else ""}>
    <button type="button" role="tab" class="pm-tabs__tab" id="tab-tldr" aria-controls="view-tldr" aria-selected="{"false" if one else "true"}" tabindex="{-1 if one else 0}">TL;DR</button>
    <button type="button" role="tab" class="pm-tabs__tab" id="tab-detailed" aria-controls="view-detailed" aria-selected="{"true" if one else "false"}" tabindex="{0 if one else -1}">Detailed</button>
  </div>
  <div role="tabpanel" class="pm-tabs__panel cs-view" id="view-tldr" aria-labelledby="tab-tldr" tabindex="0"{" hidden" if one else ""}>
  <section class="pm-panel pm-panel--lg cs-tldr" aria-labelledby="cs-tldr-h">
    <div class="cs-tldr__head">
      <h2 class="cs-tldr__h" id="cs-tldr-h">TL;DR</h2>
    </div>
    <div class="cs-tldr__body">
{p["tldr"]}
    </div>
  </section>
{p.get("tldr_after", "")}
  </div>

  <div role="tabpanel" class="pm-tabs__panel cs-view" id="view-detailed" aria-labelledby="tab-detailed" tabindex="0"{"" if one else " hidden"}>
  <div class="cs-body">
    <nav class="pm-toc cs-toc" aria-labelledby="cs-toc-h"><p class="pm-toc__heading" id="cs-toc-h">On this page</p><ol class="pm-toc__list">{toc}</ol></nav>
    <main class="cs-main">{p["body"]}</main>
  </div>
  </div>
  </div>

  <section class="cs-more{'' if 'lp-tint' in more_html else ' cs-more--ph'}" aria-labelledby="cs-more-h">
    <h2 class="cs-h2" id="cs-more-h">More case studies</h2>
    <ul class="pm-showcase-grid">{more_html}</ul>
  </section>

  <p class="pm-meta-text cs-colophon">© 2026 {NAME} · Built on Paper × Midnight {VER}</p>
</div>
</div>
<button type="button" class="pm-btn pm-btn--secondary pm-btn--sm cs-top" data-top aria-label="Back to top: TL;DR and Detailed" tabindex="-1" aria-hidden="true">{_l("arrow-up")}<span class="cs-top__t">Back to top</span></button>

<script>
(function () {{
  var root = document.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var themeBtn = document.getElementById('cs-theme');
  function isDark() {{ var t = root.getAttribute('data-theme'); return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }}
  // the button shows the mode it switches to (sun in dark, moon in light); its label is the tooltip's text (Serena, 2026-12-23)
  var themeTip = document.getElementById('cs-theme-tip'), themeWrap = themeBtn.parentNode;
  function sync() {{ var d = isDark(); themeBtn.classList.toggle('is-dark', d); themeTip.textContent = d ? 'Switch to light mode' : 'Switch to dark mode'; }}
  themeWrap.addEventListener('mouseleave', function () {{ themeWrap.classList.remove('is-dismissed'); }});
  themeBtn.addEventListener('blur', function () {{ themeWrap.classList.remove('is-dismissed'); }});
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', sync);
  themeBtn.addEventListener('click', function () {{ var t = isDark() ? 'light' : 'dark'; root.setAttribute('data-theme', t); try {{ localStorage.setItem('pm-theme', t); }} catch (e) {{}} sync(); themeWrap.classList.add('is-dismissed'); }});
  sync();

  // View toggle (WAI-ARIA tabs, automatic activation)
  var tabs = [].slice.call(document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]'));
  function select(t, focus) {{
    tabs.forEach(function (x) {{ var on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }});
    if (focus) t.focus();
    try {{ sessionStorage.setItem('cs-view:' + location.pathname, t.id); }} catch (e) {{}}
    if (links) spy();
  }}
  tabs.forEach(function (t, i) {{
    t.addEventListener('click', function () {{ select(t); }});
    t.addEventListener('keydown', function (e) {{
      var k = {{ ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }}[e.key];
      if (k === undefined) return; e.preventDefault(); select(tabs[(k + tabs.length) % tabs.length], true);
    }});
  }});
  function openFromHash() {{ var h = location.hash && document.querySelector(location.hash); if (h && h.closest('#view-detailed')) {{ select(document.getElementById('tab-detailed')); h.scrollIntoView(); return true; }} return false; }}
  window.addEventListener('hashchange', openFromHash);
  // A reload keeps the view you were reading (unless the link points into Detailed)
  if (!openFromHash() && !{'true' if one else 'false'}) {{ try {{ var saved = sessionStorage.getItem('cs-view:' + location.pathname); if (saved && document.getElementById(saved)) select(document.getElementById(saved)); }} catch (e) {{}} }}
  // TL;DR links jump into Detailed; the browser's Back button brings you back to TL;DR where you were
  document.querySelectorAll('#view-tldr a[href^="#"]').forEach(function (a) {{ a.addEventListener('click', function () {{ history.replaceState({{ csView: 'tab-tldr', y: window.scrollY }}, ''); }}); }});
  window.addEventListener('popstate', function (e) {{ var st = e.state; if (st && st.csView) {{ select(document.getElementById(st.csView)); requestAnimationFrame(function () {{ window.scrollTo(0, st.y); }}); }} }});

  // Back to top: appears once the view switch is well out of sight; it returns to the switch (TL;DR | Detailed), not the hero
  var topBtn = document.querySelector('[data-top]'), views = document.querySelector('[data-views]');
  function topSync() {{ var on = views.getBoundingClientRect().top < -window.innerHeight * 0.6;
    topBtn.classList.toggle('is-on', on); topBtn.tabIndex = on ? 0 : -1; if (on) topBtn.removeAttribute('aria-hidden'); else topBtn.setAttribute('aria-hidden', 'true'); }}
  window.addEventListener('scroll', topSync, {{ passive: true }}); window.addEventListener('resize', topSync); topSync();
  topBtn.addEventListener('click', function () {{
    var y = views.getBoundingClientRect().top + window.scrollY - 24;
    window.scrollTo({{ top: Math.max(0, y), behavior: reduce ? 'auto' : 'smooth' }});
    var cur = views.querySelector('[role="tab"][aria-selected="true"]'); if (cur) cur.focus({{ preventScroll: true }});
  }});

  // Scroll-spy on the "On this page" index; the current item scrolls into view in the narrow strip
  var links = [].slice.call(document.querySelectorAll('[data-spy]')), last = null;
  function spy() {{
    var cur = links[0], line = window.innerHeight * 0.3;
    links.forEach(function (a) {{ var s = document.querySelector(a.getAttribute('href')); if (s && s.getBoundingClientRect().top < line) cur = a; }});
    if ((window.innerHeight + window.scrollY) >= document.documentElement.scrollHeight - 2) cur = links[links.length - 1];
    links.forEach(function (a) {{ if (a === cur) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); }});
    if (cur !== last) {{ last = cur; var list = cur.closest('ol'); if (list.scrollWidth > list.clientWidth) list.scrollTo({{ left: cur.offsetLeft - 16, behavior: reduce ? 'auto' : 'smooth' }}); }}
  }}
  window.addEventListener('scroll', spy, {{ passive: true }}); window.addEventListener('resize', spy); spy();
  // Focus moves to the section after a jump
  links.forEach(function (a) {{ a.addEventListener('click', function () {{ var s = document.querySelector(a.getAttribute('href')); if (s) {{ s.setAttribute('tabindex', '-1'); setTimeout(function () {{ s.focus({{ preventScroll: true }}); }}, 0); }} }}); }});
{p.get("js", "")}
  // Other pages aren't in this prototype yet
  document.querySelectorAll(".cs-more--ph .pm-card__title a").forEach(function (a) {{ a.addEventListener('click', function (e) {{ e.preventDefault(); }}); }});
}})();
</script>
'''
    open(os.path.join(REPO, p['out']), 'w').write(page)
    return page

MENSIO = dict(page_title='Mensio Case Study', out='mensio/base.html', sections=SECTIONS, body=BODY,
    header=f'''  <header class="cs-head">
    <p class="pm-card__eyebrow"><span class="pm-meta-text">2026</span> · Mensio</p>
    <h1 class="cs-title">Redesigning Mensio’s custom chart builder for <span class="cs-nowrap">self-serve</span> data analysis</h1>
    <p class="cs-subtitle">A guided chart builder that lets brand partners build their own sponsorship reports.</p>  <!-- DRAFT -->
    <div class="cs-head__rule" aria-hidden="true"></div>
    <p class="cs-dek">Mensio measures what brand sponsorships are worth on TV and social media. Another product designer and I redesigned its custom chart builder alongside two engineers, from analyst interviews through design QA.</p>
    <ul class="cs-badges" aria-label="Status and disciplines"><li class="pm-badge pm-badge--success">{S["success"]}Shipped</li><li class="pm-badge">Product design</li><li class="pm-badge">Redesign</li><li class="pm-badge">Web</li></ul>
  </header>

  <section class="cs-facts" aria-label="Project details"><dl class="cs-facts__list">
    <div><dt>Role</dt><dd>Product designer</dd></div>
    <div><dt>Timeline</dt><dd>June – September 2026</dd></div>
    <div><dt>Skills</dt><dd>User research<br>Product design<br>Design QA</dd></div>
  </dl></section>''',
    tldr=f'''      <dl class="cs-tldr__rows">
        <div class="cs-tldr__row"><dt>Background</dt><dd>Mensio tracks brand exposure across 185 TV networks and 2,000+ social handles.</dd></div>
        <div class="cs-tldr__row"><dt>Problem</dt><dd>Customers couldn’t build charts on their own, so every custom request went through an analyst.</dd></div>
        <div class="cs-tldr__row"><dt>Approach</dt><dd>We studied the analysts’ workflow and built their follow-up questions into a guided chart builder.</dd></div>
        <div class="cs-tldr__row"><dt>Outcome</dt><dd>Guided Setup shipped in 14 weeks. Customers now build their own charts.</dd></div>
      </dl>
      {stats([('~10 min', 'From question to chart, down from about a day'), ('−40%', 'Custom requests to analysts'), ('3×', 'Charts built by customers')], ' pm-stats--sm cs-tldr__stats')}
      <p class="pm-meta-text cs-proj">Projected impact, not yet measured.</p>''')

# ---------- At a glance (2026-12-14, Serena: trial to replace the TL;DR tab): the whole project in three short rows and the
# projected numbers, at the top of Detailed, after byclaireli.com/uber-ai's Overview / Outcome. Copy from the TL;DR rows. ----------
GLANCE = f'''<section class="cs-glance" aria-labelledby="cs-glance-h"><h2 class="cs-glance__h" id="cs-glance-h">At a glance</h2>
  <dl class="cs-glance__rows">
    <div><dt>The problem</dt><dd>Customers couldn’t build their own charts, so every request went through an analyst.</dd></div>
    <div><dt>What we built</dt><dd>Guided Setup, a step-by-step chart builder that asks the questions an analyst would.</dd></div>
    <div><dt>The outcome</dt><dd>Shipped in 14 weeks. Customers now build their own charts.</dd></div>
  </dl>
  {stats([('~10 min', 'From question to chart, down from about a day'), ('−40%', 'Custom requests to analysts'), ('3×', 'Charts built by customers')], ' pm-stats--sm cs-glance__stats')}
  <p class="pm-meta-text cs-proj">Projected, not yet measured.</p></section>'''  # three headline figures, one per card column (Serena, 2026-12-15: a summary should carry the numbers; the one-stat cut of 2026-12-14 read orphaned)

# ---------- TL;DR view: the story in five quick blocks, as on Procense and OmniSynkAI ----------
# Text left, visual right on a surface stage from a 900px column; each block links to its Detailed section.
# Built from Procense's parts (block, PT_CSS, annotation badges and cards, before/after slider). Imported lazily,
# because casestudy_procense imports this module.
# Solution screens, one per row: file, alt, note title, note text, badge x %, badge y % (of the 1440 x 1024 export)
MS_SHOTS = [
    ('new-choose-path', 'Create New Chart: choose Guided Setup (recommended) or Preset Templates, then a chart style.',
     'Two paths', 'Presets answer the common questions. Guided Setup walks through everything else.', 26.1, 43.3),
    ('new-metrics', 'Guided Setup’s Metrics step: five steps down the left, each metric group phrased as a question.',
     'One question at a time', 'Metrics, date range, grouping, filters, review. Each step shows only the options that fit.', 15.5, 33.0),
    ('new-review', 'Guided Setup’s Review step: every choice as a chip and in a summary, with Edit on each step.',
     'Check before you fetch', 'Every choice shows up for review, so a missing filter is caught before the data is pulled.', 30.6, 13.5)]
# What analysts asked over email, and the Guided Setup step that now asks it
MS_ASKS = [('Which metrics?', 'Metrics'), ('Over what dates?', 'Date range'), ('Broken out by asset or network?', 'Data grouping'),
           ('Live or replay? Which competitors?', 'Filters')]

def tldr_story():
    """Returns (html, css, js) for the TL;DR view's story."""
    import casestudy_procense as CP
    from cs_parts import STEPS8, LANES, before_after
    blk = CP._tl_block
    # Problem: Fig. 2 itself, Before stacked over After (no toggle), full width under the text
    problem = CS.timeline(stacked=True, uid='-tldr')
    # Research: a typical one-line request, the analyst's follow-ups as reply bubbles, each pointing to the step that asks it now
    link = f'<span class="ms-chat__line" aria-hidden="true">{_l("arrow-right")}</span>'
    step = lambda t: f'<p class="ms-chat__s">{_l("corner-down-right", "pm-icon ms-chat__sic")}{t}</p>'
    asks = ('<div class="ms-chat"><div class="ms-chat__in"><p class="ms-chat__who">Customer · a typical request</p>'
            '<p class="ms-chat__b">“Can you send me a chart of how Brand A did on Monday Night Football?”</p></div>'
            '<p class="ms-chat__k"><span>Analyst follow-ups</span><span>Guided Setup step</span></p><ol class="ms-chat__ol">'
            + ''.join(f'<li><p class="ms-chat__b ms-chat__b--re">{_l("reply")}<span>{q}</span></p>{link}{step(s_)}</li>' for q, s_ in MS_ASKS)
            + '</ol></div>')
    research_after = MP.callout('Design goal', 'Have the product ask the questions an analyst would.')
    # Roadmap: just wish -> what we built (the evidence lives in the Detailed view)
    # Roadmap: the stakeholders' wishes as a wishlist card; each wish points to what we built (evidence lives in Detailed).
    # One grid: the card is drawn behind column 1, so every wish lines up with its arrow and result.
    WISH = [('A left-to-right flow', 'Guided Setup'), ('Only what’s relevant', 'Options per step'), ('Pre-set views', 'Six presets')]
    road = ('<div class="ms-wish"><span class="ms-wish__card" aria-hidden="true"></span>'
            f'<p class="ms-wish__h">{_l("star")}Stakeholder wishlist</p><p class="ms-wish__bh">We built</p>'
            + ''.join(f'<p class="ms-wish__i{" ms-wish__i--last" if i == len(WISH) - 1 else ""}" style="--r:{i + 2};--rn:{2 * i + 2}"><span class="ms-wish__box" aria-hidden="true"></span>{w}</p>'
                      f'<span class="ms-chat__line ms-wish__l" style="--r:{i + 2}" aria-hidden="true">{_l("arrow-right")}</span>'
                      f'<p class="ms-chat__s ms-wish__s" style="--r:{i + 2};--rn:{2 * i + 3}">{_l("corner-down-right", "pm-icon ms-chat__sic")}{b_}</p>'
                      for i, (w, b_) in enumerate(WISH))
            + '</div>')
    rows = ''.join(
        f'<li><div class="pr-tlsc__img ms-pinwrap"><img class="ms-shot" src="{A}screens/{f}.webp" width="1440" height="1024" loading="lazy" alt="{alt}">'
        f'<button type="button" class="pr-mk pr-mk--btn" data-ann="{i}" style="left:{x}%;top:{y}%" aria-label="Annotation {i + 1}: {t}" aria-describedby="tl-ann-{i}">{i + 1}</button></div>'
        f'<div class="pm-card pm-card--outlined pr-card pr-note-card" data-ann-card="{i}"><span class="pr-mk pr-mk--key" aria-hidden="true">{i + 1}</span>'
        f'<div><h4 class="pm-card__title"><button type="button" class="pr-note-card__btn" data-ann-jump="{i}" aria-describedby="tl-ann-{i}">{t}</button></h4>'
        f'<p class="pm-card__summary" id="tl-ann-{i}">{d}</p></div></div></li>'
        for i, (f, alt, t, d, x, y) in enumerate(MS_SHOTS))
    screens = f'<div class="pr-sfig ms-tlsfig" data-ann-fig><ol class="pr-tlsc">{rows}</ol></div>'
    compare = before_after(f'{A}screens/old-builder-add-metric.webp', 'The old Add Metric dialog: every metric in every category, all at once, as checkboxes.',
                           f'{A}screens/new-metrics.webp', MS_SHOTS[1][1],
                           'Before: every metric, all at once.', 'After: one question at a time.', w=1440, h=821)
    html = ('<div class="pr-tls ms-tls">'
            + blk('problem', 'The problem', 'Every custom chart went through an analyst.',
                  'Customers emailed a one-line request, and it became eight steps across three roles and three tools. Now the customer does it alone, in six.',
                  problem, '#problem', 'See the request, before and after')
            + blk('research', 'Research', 'The process lived in analysts’ heads.',
                  'We expected customer pain points and found analysts doing the work. They asked every customer the same follow-ups, and none of it was written down.',
                  asks, '#interviews', 'See the research', after=research_after)
            + blk('roadmap', 'Roadmap', 'We built the wishes the interviews backed up.',
                  'We kept the three wishlist items the interviews backed up.',
                  road, '#roadmap', 'See the roadmap')
            + blk('solution', 'The solution', 'One entry point, two paths.',
                  'Guided Setup asks what an analyst would, one step at a time. Presets cover the common questions.',
                  screens, '#solution', 'See every decision')
            + blk('impact', 'Impact', 'Customers now build their own charts.',
                  'Shipped in 14 weeks. Customers now build their own charts, including chart types analysts never built for them.',
                  compare, '#reflection', 'Read the reflection')
            + '<p class="pr-tls__cta"><a class="pm-btn pm-btn--secondary" href="#overview">Read the full case study</a></p></div>')
    mk_css = (CS.BADGE_CSS
              + CP._between(CP.CSS, '/* Feature cards: Card --outlined', '/* Thumbnail:'))
    ann_js = CS.BADGE_JS.replace(
        'window.TabletScreen.reveal(btns[i]);', "btns[i].scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });")
    return html, mk_css + CP.PT_CSS + MS_TL_CSS, ann_js

MS_TL_CSS = """
.pm-stats.cs-reach { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@container (min-width: 600px) { .pm-stats.cs-reach { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.cs-proj { margin: calc(var(--space-2) * -1) 0 0; }
.cs-tldr__body .cs-proj { margin: calc(var(--space-6) * -1) 0 0; }
/* Starting assumption: two panels of equal height, each holding its evidence in a 16:10 well at the bottom */
.cs-pair--ev > .pm-panel { display: flex; flex-direction: column; }
.cs-pair--ev .pm-panel__body { flex: 1; display: flex; flex-direction: column; gap: var(--space-4); }
.cs-pair--ev .pm-panel__body > .pm-media { margin-top: auto; border-radius: var(--radius-sm); }
/* Mensio body: subsections, stat values on one top line */
.cs-section > .pm-stats { align-items: start; } .cs-section > .pm-stats .pm-stats__item { justify-content: flex-end; }  /* values share a top line when labels wrap */
.cs-sub { margin-top: var(--space-6); display: grid; gap: var(--space-1); }
.cs-sub__k { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-sub .cs-h3 { margin: 0; }
/* ===== Mensio TL;DR story (Procense's blocks, PT_CSS) ===== */
/* The request: eight steps, number + who + a two-line title; four across from a 480px stage, two below */
/* Research and roadmap rows (TL;DR): left item, a connector arrow, then the Guided Setup step / what we built */
.ms-chat { display: grid; gap: var(--space-4); }
.ms-chat__in { justify-self: start; max-width: 30rem; display: grid; gap: var(--space-1); }
.ms-chat__who { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-chat__in .ms-chat__b { padding: var(--space-3) var(--space-4); border-radius: var(--radius-md) var(--radius-md) var(--radius-md) var(--radius-xs, 4px);
  background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle); font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-primary); }
.ms-chat__b { margin: 0; }
.ms-chat__k { margin: var(--space-2) 0 0; display: flex; justify-content: space-between; gap: var(--space-3); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-chat__k span:last-child { width: 9rem; }
.ms-chat__ol { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-2); }
.ms-chat__ol li { display: grid; grid-template-columns: auto minmax(var(--space-6), 1fr) 9rem; gap: var(--space-2); align-items: center; }
.ms-chat__b--re { display: inline-flex; align-items: center; gap: var(--space-2); padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-xs, 4px) var(--radius-md) var(--radius-md) var(--radius-md); background: color-mix(in srgb, var(--color-action-primary) 12%, var(--color-bg-elevated)); box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--color-action-primary) 18%, transparent);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.ms-chat__b--re .pm-icon { flex: none; width: 14px; height: 14px; color: var(--color-action-selected-text); }
.ms-chat__w { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-chat__line { position: relative; display: flex; align-items: center; justify-content: flex-end; height: 16px; color: var(--color-text-tertiary); }
.ms-chat__line::before { content: ""; position: absolute; left: 0; right: 2px; top: 50%; border-top: 1px dashed var(--color-border-strong); }
.ms-chat__line .pm-icon { position: relative; width: 16px; height: 16px; margin-right: -4px; background: var(--color-bg-surface); }
.ms-chat__s { margin: 0; display: flex; align-items: center; gap: var(--space-2); padding: var(--space-2) var(--space-3); border-radius: var(--radius-sm);
  background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-sm);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-action-selected-text); }
.ms-chat__sic { display: none; flex: none; width: 14px; height: 14px; color: var(--color-text-tertiary); }
/* Roadmap wishlist: a paper-white card listing the wishes (empty checkboxes), drawn behind grid column 1 */
.ms-wish { display: grid; grid-template-columns: auto minmax(var(--space-6), 1fr) 9rem; column-gap: var(--space-2); row-gap: var(--space-2); align-items: center; }
.ms-wish__card { grid-column: 1; grid-row: 1 / span 4; align-self: stretch; border-radius: var(--radius-md); background: var(--color-bg-elevated);
  box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-sm); }
.ms-wish__h { grid-column: 1; grid-row: 1; margin: 0; padding: var(--space-4) var(--space-5) var(--space-1); display: flex; align-items: center; gap: var(--space-2);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary);
  border-bottom: 1px solid var(--color-border-subtle); margin-inline: 0; padding-bottom: var(--space-3); }
.ms-wish__h .pm-icon { width: 16px; height: 16px; color: var(--color-action-selected-text); }
.ms-wish__bh { grid-column: 3; grid-row: 1; align-self: end; margin: 0 0 var(--space-3); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-wish__i { grid-column: 1; grid-row: var(--r); margin: 0; padding: var(--space-2) var(--space-5); display: flex; align-items: center; gap: var(--space-3);
  font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.ms-wish__box { flex: none; width: 14px; height: 14px; border-radius: 3px; box-shadow: inset 0 0 0 1.5px var(--color-border-strong); }
.ms-wish__i--last { padding-bottom: var(--space-4); }
.ms-wish__l { grid-column: 2; grid-row: var(--r); }
.ms-wish__s { grid-column: 3; grid-row: var(--r); }
@container pr-tlv (max-width: 439px) {
  .ms-wish { grid-template-columns: minmax(0, 1fr); row-gap: 0; }
  .ms-wish > * { grid-column: 1; }
  .ms-wish__card { grid-row: 1 / span 7; }
  .ms-wish__bh, .ms-wish__l { display: none; }
  .ms-wish__i, .ms-wish__i--last { grid-row: var(--rn); padding-bottom: 0; }
  .ms-wish__s { grid-row: var(--rn); margin: var(--space-1) var(--space-5) var(--space-3) calc(var(--space-5) + 14px + var(--space-3)); background: none; box-shadow: none; padding: 0; }
  .ms-wish .ms-chat__sic { display: block; }
}
/* Narrow stage: each row stacks, and the step hangs under its item with a corner arrow */
@container pr-tlv (max-width: 439px) {
  .ms-chat__k span:last-child, .ms-chat__line { display: none; }
  .ms-chat__ol { gap: var(--space-3); }
  .ms-chat__ol li { grid-template-columns: minmax(0, 1fr); justify-items: start; gap: var(--space-1); }
  .ms-chat__s { margin-left: var(--space-4); background: none; box-shadow: none; padding: 0; } .ms-chat__sic { display: block; }
}
/* Solution screens with coral badges */
.ms-tlsfig { margin: 0; }
.ms-pinwrap { position: relative; isolation: isolate; }
.ms-pinwrap .pr-mk--btn { z-index: 1; }
.ms-shot { display: block; width: 100%; height: auto; border-radius: var(--radius-sm); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-sm); }
"""

if __name__ == '__main__':
    _h, _c, _j = tldr_story()
    import casestudy_procense as CP
    LB_CSS = CP._between(CP.CSS, '/* Expand control (ImageFrame)', '/* Fig. 3 sketches')
    LB_JS = (CP._between(CP.JS, '  // Lightbox:', '  // Solution card animations')
             .replace("} else if (img) {", "} else if (it.querySelector('video')) { var sv = it.querySelector('video'), lv = document.createElement('video'); lv.src = sv.currentSrc; lv.poster = sv.poster; lv.muted = lv.loop = lv.controls = lv.playsInline = true; lv.setAttribute('aria-label', sv.getAttribute('aria-label')); lv.currentTime = sv.currentTime; sv.pause(); if (!reduce) lv.play().catch(function () {}); node = document.createElement('div'); node.className = 'cs-cliplb'; node.appendChild(lv); if (sv.dataset.caps) { lv.dataset.caps = sv.dataset.caps; var lc = document.createElement('p'); lc.className = 'cs-clip__cap'; lc.setAttribute('aria-hidden', 'true'); node.appendChild(lc); window.csCaps(lv, lc); }\n      } else if (it.querySelector('[data-fit]')) { var src = it.querySelector('[data-fit]'), cs = getComputedStyle(src); node = src.cloneNode(true); node.removeAttribute('style'); /* the lightbox is dark; an HTML illustration keeps the page's own colours (light or dark), not the lightbox's */ for (var ci = 0; ci < cs.length; ci++) { if (cs[ci].indexOf('--') === 0) node.style.setProperty(cs[ci], cs.getPropertyValue(cs[ci])); } node.style.colorScheme = cs.colorScheme; node.style.color = cs.color;\n      } else if (img) {")
             .replace("dlg.querySelector('[data-lb-total]').textContent = items.length;",
                      "dlg.querySelector('[data-lb-total]').textContent = items.length;\n    if (items.length < 2) dlg.querySelectorAll('[data-lb-prev], [data-lb-next], .pm-lightbox__count').forEach(function (e) { e.hidden = true; });"))
    _mh, _mc = more_cards(MORE_MENSIO)
    import mensio_hero as MH
    MENSIO.update(detailed_only=True, hero=MH.html(I), more=_mh, body=GLANCE + BODY + CP.lightbox(), tldr_after=_h, css=CS.PARTS_CSS + MP.MP_CSS + LB_CSS + _c + _mc + MH.CSS, js=CS.PARTS_JS + MP.MP_JS + LB_JS + _j + MH.JS)
    print(len(render(MENSIO)))

