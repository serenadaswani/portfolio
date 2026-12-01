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
from lib import I, S, showcase
import cs_parts as CS
import mensio_parts as MP
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
tokens = open(os.path.join(REPO, 'design-system', 'css', 'tokens.css')).read()
comps = open(os.path.join(REPO, 'design-system', 'css', 'components.css')).read()
VER = 'v1.9'
NAME = 'Serena Daswani'

import re
A = 'assets/'  # project media, relative to mensio/index.html

def mensio_logo(h=40):
    """Mensio's wordmark in white (fills forced to currentColor), sized by height."""
    svg = open(os.path.join(REPO, 'assets', 'logos', 'mensio.svg')).read().strip()
    svg = re.sub(r'<defs>.*?</defs>', '', svg, flags=re.S)
    svg = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', svg)
    svg = re.sub(r'\s(width|height)="[^"]*"', '', svg, count=2)
    return svg.replace('<svg ', f'<svg class="cs-hero__logo" aria-hidden="true" focusable="false" ', 1)

# Hero (after a product-launch banner): a Mensio-blue stage (project art) with the logo and the feature name in the
# middle, and real Figma screens tilted along the bottom edge, cropped by the stage. Screens are project media.
HERO_SHOTS = [  # file, class (position), rotation
    ('screens/editchart.webp', 'cs-hero__shot--1', -7), ('bento/screen-charts.webp', 'cs-hero__shot--2', 4),
    ('screens/tooltip.webp', 'cs-hero__shot--3', -4), ('screens/viewchart.webp', 'cs-hero__shot--4', 7)]
def hero():
    shots = ''.join(f'<img class="cs-hero__shot {c}" src="{A}{f}" alt="" loading="eager" width="1440" height="1024" style="--rot:{r}deg">' for f, c, r in HERO_SHOTS)
    return ('<figure class="cs-hero" role="img" aria-label="Mensio Guided Setup: screens from the redesigned chart builder">'
            f'<div class="cs-hero__copy" aria-hidden="true">{mensio_logo()}<p class="cs-hero__h">Guided Setup</p></div>{shots}</figure>')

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
    ('insight', 'The insight'), ('roadmap', 'Wishlist to roadmap'), ('exploration', 'Navigating the mess'),
    ('solution', 'The solution'), ('engineering', 'Design × engineering'), ('reflection', 'Impact &amp; reflection')]

def section(sid, eyebrow, title, body):
    return (f'<section class="cs-section" id="{sid}" aria-labelledby="h-{sid}">'
            f'<p class="cs-eyebrow">{eyebrow}</p><h2 class="cs-h2" id="h-{sid}">{title}</h2>{body}</section>')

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

def bullets(items):
    return '<ul class="cs-bullets">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'

def explore_rows():
    n0 = _fig[0] + 1
    _fig[0] += len(MP.TURNS)
    return MP.explore(n0)

QA_COLS = [('To fix', [('P0', 'Save &amp; Fetch stays enabled with no date range', 'Guided Setup'), ('P1', 'Tooltip covers the Next button on small screens', 'Metrics')]),
           ('In review', [('P1', 'Seasons dates don’t fill in after picking a year', 'Date range'), ('P2', 'Selection pills overflow without Show less', 'Edit chart')]),
           ('Done', [('P2', 'Stepper spacing differs between steps', 'Guided Setup'), ('P3', 'Preset tags use the wrong text style', 'Presets'), ('P4', 'Icon size in the chart bar', 'Chart bar')])]

BODY = ''.join([  # copy matches Serena's latest Mensio build (landing preview artifact C1XbodJG, mensio.html), 2026-11-30
    section('overview', 'Overview', 'Mensio is a powerful tool that tracks brand exposure across TV and social…',
        lede('Brands, teams and networks use it for sponsorship and ad intelligence.')
        + stats([('185', 'TV networks, every second'), ('2,000+', 'Social handles'), ('13,000+', 'Brand logos'), ('99%+', 'Detection accuracy')], ' pm-stats--sm cs-reach')
        + '<h3 class="cs-h3">…but customers couldn’t get the data out on their own.</h3>'
        + lede('Data Explorer showed every option at once, so customers asked Mensio’s analysts to pull data for them.',
               'Another product designer and I co-led the redesign: Guided Setup, a step-by-step wizard with presets, shipped in 14 weeks.')
        + vis(CS.before_after(f'{A}screens/old-builder-add-metric.webp', 'Before: the Add Metric dialog listing every metric at once',
                              f'{A}screens/new-metrics.webp', 'After: Guided Setup on the Metrics step, with a metric group chosen and its usual metrics pre-selected',
                              'Every metric in one dialog, with no order and no guidance.', 'Five steps in a fixed order, with the usual metrics pre-selected.', w=1440, h=821))),

    section('assumption', 'Starting assumption', 'We assumed customers were our primary users. We were wrong.',
        # customer groups came first (Serena): the first analytics-team conversations sorted customers into groups
        lede('Our stakeholder interviews with the analytics team came first. What we heard led us to sort customers into four buckets by how they use Mensio.')
        + vis(MP.customer_map(), 'How often they use Mensio vs. how much they trust themselves. Circle size shows each group’s share of users.')
        + lede('We planned to start with customer pain points. Those conversations changed that.')
        # Each panel holds its evidence (Serena, 2026-11-30): the emails customers sent analysts in What we assumed,
        # a customer's session in What we found; both wells 16:10, aligned to the panels' bottoms
        + '<div class="cs-pair cs-pair--ev">'
        + panel('What we assumed', '<p>Customers built their own charts, and their pain points would show us what to fix.</p>'
                + CS.email_well('Customers asked analysts to check their own pulls'), ' pm-panel--tonal', 'p-assumed')
        + panel('What we found', '<p>There were no documented customer pain points. Analysts were doing the work, so their workflow was what we needed to study.</p>'
                + CS.clip(f'{A}analyst-session.mp4', f'{A}screens/analyst-session-poster.webp', 'Screen recording: an analyst picks creatives and asset types in the old builder, then hits a vague “Invalid selection combinations” error', 1908, 932, 'An analyst’s session in the old builder'), '', 'p-found')
        + '</div>'),

    section('problem', 'The problem', 'Every custom chart went through an analyst.',
        lede('A one-line customer email became an eight-step process across two people and three tools.')
        + vis(CS.timeline(), 'A custom request, before and after')
        + sub('Impact on analysts', 'Analysts spent most of their day fulfilling requests.')
        + stats([('~1 day', 'End to end, per request'), ('85%', 'Of an analyst’s day on requests, exports and cleanup'), ('1 in 3', 'Requests came back for rework')], ' pm-stats--sm')
        + sub('Impact on the business', 'Customers couldn’t see Mensio’s value or potential unless they used it themselves.')
        + CS.icon_cards([('trending-down', 'Low adoption', 'Customers stopped using Mensio or relied on analysts.'),
                         ('calendar-x', 'Weak renewals', 'Buyers rarely used the product after the demo, so they couldn’t speak to its value at renewal.'),
                         ('lock', 'Capped value', 'Mensio’s full value was only reachable through the analytics team.')])),

    # Draft callouts on the only old screen we have (Serena will name 3–5 issues and send exports)
    section('oldbuilder', 'The old builder', 'The old builder showed every option and explained none.',
        # the old builder, start to finish, with the UX issues on each screen (Serena: add the issues to the old screens)
        vis(MP.annotated_tabs([
            ('Start', f'{A}screens/old-builder-blank.webp', 1440, 821, 'The old chart builder on a new chart: an empty canvas, one Add button and three requirements to meet.',
             [('Blank start', 'One Add button for everything, and no hint where to begin.', 12.4, 12.6)]),
            ('Add a metric', f'{A}screens/old-builder-add-metric.webp', 1440, 821, 'The old Add Metric dialog: nine categories of metrics as checkboxes, a selection count, and Done and Cancel buttons.',
             [('No guidance', 'It says how many to pick, not which ones.', 6.6, 13.6),
              ('Too many options', 'Every metric in one long list.', 28.6, 17.9)]),
            ('Ready to fetch', f'{A}screens/old-builder-chips.webp', 1440, 821, 'The old builder after adding a metric, date range, filter and grouping: one row of chips, all requirements checked, and Fetch enabled.',
             [('No sense of order', 'Every choice lands in one row, with nothing grouping related ones.', 12.6, 12.0),
              ('Unchecked choices', 'Bad combinations pass, then fail later with vague errors.', 86.6, 12.4)])]),
            'The old builder, from a blank canvas to Fetch')),

    section('interviews', 'Analyst interviews', 'We studied the analyst workflow to rebuild it for customers.',
        lede('We used Mensio daily and interviewed the two analysts who handled customer requests.')
        + vis(MP.stickies(), 'What analysts told us')
        # the checklist quote lives in finding 3 on the board; the insight stands alone (Serena, 2026-11-30)
        + MP.callout('Insight', 'The analysts’ follow-up questions became the structure of the wizard.')),

    section('insight', 'The insight', 'The process lived in analysts’ heads.',
        lede('Accurate pulls depend on knowing which filters go together, like adding home, neutral and non-game filters with teams. None of it was written down.')
        + MP.callout('Design goal', 'Have the product ask the questions an analyst would.')),

    section('roadmap', 'Wishlist to roadmap', 'We merged stakeholder requests and research findings into one roadmap.',
        lede('Stakeholders brought a wishlist. We kept what the interviews backed up.')
        + vis(MP.wizard(), 'The stakeholders’ left-to-right vision: one decision at a time')
        + CS.roadmap([('Streamlined left-to-right flow', 'Build a chart in sequence, not all at once', 'Same questions, every request', 'Analysts asked the same follow-ups, in the same order', 'Guided Setup', 'Five sequential steps, from metrics to review'),
                      ('Show only what’s relevant', 'Guide customers through filter choices', 'Hidden nuances in data', 'Filters confused customers; 1 in 3 requests needed rework', 'Progressive options', 'Each step shows only what fits, with tooltips and guardrails'),
                      ('Offer pre-set views', 'Answers to the questions customers ask most', 'Repeated requests', 'Most were a metric plus a brand or program', 'Six presets', 'Based on the most common use cases')])
        + lede('A wizard matched the stakeholders’ vision and how analysts already worked. Presets serve recurring questions; Guided Setup handles the rest.')),

    section('exploration', 'Navigating the mess', 'Three flow variations led to our final wizard.',
        lede('Feedback from analysts, engineers and stakeholders shaped each version.')
        + explore_rows()),

    section('solution', 'The solution', 'Six design decisions shaped Guided Setup.',
        vis(MP.bento())
        + sub('Step by step', 'Building a chart, from first click to the finished table.')
        + vis(MP.guided_steps(), 'Guided Setup, step by step: watch the prototype, or explore each screen')),

    section('engineering', 'Design × engineering', 'We designed within the backend’s rules.',
        lede('We worked within the backend’s rules for valid chart combinations, asked for a Seasons API, and surfaced features nobody knew existed, like multiple date ranges. With no PM, we ran the roadmap and triaged QA by priority across 14 weeks.')
        + CS.qa_board(QA_COLS, compact=True)),

    section('reflection', 'Impact &amp; reflection', 'Customers now build their own charts.',
        stats([('−40%', 'Custom requests to analysts'), ('3×', 'Charts built by customers'), ('~60%', 'Less analyst time per custom request')], ' pm-stats--sm')
        + '<p class="pm-meta-text cs-proj">Projected, not yet measured. We’ll track requests to the analytics team, analyst hours, and the charts customers build.</p>'
        + '<div class="cs-pair">'
        + vis(MP.shot(f'{A}screens/impact-scatterplot.webp', 1440, 1024, 'A scatterplot of average equivalency against media value by network, built from a preset.'),
              'New chart types: a scatterplot preset analysts had never built for clients.')
        + vis(MP.shot(f'{A}screens/impact-exclusion-filters.webp', 1440, 1024, 'The Filters step with exclusion filters for sub-verticals checked and a line explaining why to exclude them.'),
              'Filters understood: exclusion filters now say what they remove, and why.')
        + '</div>'
        # one first-person lesson and one line on what's next (Serena, 2026-12-01: tighter than three lesson cards)
        + MP.callout('What I learned', 'The best guided flow is an expert’s questions, asked at the right moment.')
        + lede('<strong>What’s next:</strong> measure adoption across a renewal cycle, and save charts as people build them.')
        + '<figure class="cs-quote"><blockquote><p>“If clients could pull all of the relevant data they need themselves, that would free up a ton of time each week.”</p></blockquote>'
          '<figcaption>Analyst B, on what self-serve would change for the team</figcaption></figure>'),
])


# More case studies on Mensio: the landing's brand cards (landing.card: brand colour, white logo, title, tags),
# each with a real screen from its project in place of the white placeholder. Same CSS as the landing's cards.
MORE_MENSIO = [('procense', '../procense/index.html', '../procense/assets/screens/landscape-qc-tests.webp', 'Procense’s QC tests screen on a tablet'),
               ('omni', '../omnisynkai/index.html', '../omnisynkai/assets/screens/03-listing-autofilled.jpg', 'OmniSynkAI’s product listing, filled in by AI autofill')]
def more_cards(items):
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import landing as L
    by = {q[0]: q for q in L.FEATURED + L.MORE}
    out = ''
    for k, href, img, alt in items:
        k_, t, sub, b, e, _ = by[k]
        h = L.card((k, t, sub, b, e, href)).replace('<div class="lp-shot" aria-hidden="true"></div>',
            f'<div class="lp-shot"><img src="{img}" alt="{alt}" loading="lazy"></div>')
        out += f'<li>{h}</li>'
    css = L.PAGE_CSS[L.PAGE_CSS.index('/* Project cards (after Apple Music'):L.PAGE_CSS.index("/* ===== Landing composition")]
    css += ('.lp-shot { overflow: hidden; }\n.lp-shot img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: top left; border-radius: inherit; }\n')
    return out, css

# The landing page the case study links back to (2026-11-16: the carousel is the landing)
LANDING = '../index.html'  # the landing is the site root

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

/* Hero banner: project art. The blue is Mensio's (as on the landing card); the screens are real Figma exports */
.cs-hero { position: relative; overflow: hidden; margin: 0 0 var(--space-10); aspect-ratio: 16 / 7; border-radius: var(--radius-lg);
  background: radial-gradient(70% 90% at 50% 120%, #3693F9 0%, rgb(54 147 249 / 0) 70%), linear-gradient(180deg, #175CFF 0%, #206CFD 100%); color: var(--white);
  container-type: inline-size; isolation: isolate; }
.cs-hero__copy { position: absolute; z-index: 2; left: 50%; top: 38%; transform: translate(-50%, -50%); display: grid; justify-items: center; gap: 3cqw; width: max-content; text-align: center; }
.cs-hero__logo { height: clamp(22px, 4.2cqw, 48px); width: auto; }
.cs-hero__h { margin: 0; font-size: clamp(36px, 9cqw, 112px); line-height: 0.95; font-weight: var(--weight-medium); letter-spacing: -0.035em; font-stretch: var(--font-width-display); }
.cs-hero__shot { position: absolute; z-index: 1; width: 30cqw; height: auto; aspect-ratio: 1440 / 1024; object-fit: cover; object-position: left top;
  border-radius: var(--radius-md); background: var(--white); transform: rotate(var(--rot)); box-shadow: 0 1px 2px rgb(0 0 0 / 12%), 0 18px 40px rgb(0 20 80 / 28%); }
.cs-hero__shot--1 { left: -4cqw; bottom: -10cqw; }
.cs-hero__shot--2 { left: 21cqw; bottom: -16cqw; z-index: 0; }
.cs-hero__shot--3 { right: 19cqw; bottom: -17cqw; z-index: 0; }
.cs-hero__shot--4 { right: -5cqw; bottom: -8cqw; }
@container (max-width: 560px) { .cs-hero { aspect-ratio: 4 / 3; } }
@container (max-width: 560px) { .cs-hero__shot { width: 52cqw; } .cs-hero__shot--2, .cs-hero__shot--3 { display: none; } .cs-hero__shot--1 { bottom: -14cqw; } .cs-hero__shot--4 { bottom: -12cqw; } .cs-hero__copy { top: 36%; } }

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
    cur = ' aria-current="location"'
    toc = ''.join(f'<li><a class="pm-toc__item" href="#{sid}"{cur if i == 0 else ""} data-spy>{label}</a></li>' for i, (sid, label) in enumerate(p['sections']))
    page = f'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p["page_title"]}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&display=swap">
{p.get("head_extra", "")}<style>
/* ===== Paper × Midnight {VER} · tokens.css (verbatim) ===== */
{tokens}
/* ===== Paper × Midnight {VER} · components.css (verbatim) ===== */
{comps}
{PAGE_CSS}{p.get("css", "")}
</style>

<div class="cs" id="top">
<div class="cs-wrap">
  <div class="cs-bar">
    <a class="pm-link cs-back" href="{LANDING}">{I["prev"]}All work</a>
    <span class="pm-tooltip-anchor">
      <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon pm-btn--xs" id="cs-theme" aria-pressed="false" aria-labelledby="cs-theme-tip">{I["moon"]}</button>
      <span role="tooltip" id="cs-theme-tip" class="pm-tooltip" style="left:auto;right:0;transform:none">Dark theme</span>
    </span>
  </div>

{p.get("hero") or HERO_WELL}

{p["header"]}

  <div class="pm-tabs pm-tabs--segmented cs-views" data-views>
  <div role="tablist" aria-label="Case study view" class="pm-tabs__list">
    <button type="button" role="tab" class="pm-tabs__tab" id="tab-tldr" aria-controls="view-tldr" aria-selected="true" tabindex="0">TL;DR</button>
    <button type="button" role="tab" class="pm-tabs__tab" id="tab-detailed" aria-controls="view-detailed" aria-selected="false" tabindex="-1">Detailed</button>
  </div>
  <div role="tabpanel" class="pm-tabs__panel cs-view" id="view-tldr" aria-labelledby="tab-tldr" tabindex="0">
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

  <div role="tabpanel" class="pm-tabs__panel cs-view" id="view-detailed" aria-labelledby="tab-detailed" tabindex="0" hidden>
  <div class="cs-body">
    <nav class="pm-toc cs-toc" aria-labelledby="cs-toc-h"><p class="pm-toc__heading" id="cs-toc-h">On this page</p><ol class="pm-toc__list">{toc}</ol></nav>
    <main class="cs-main">{p["body"]}</main>
  </div>
  </div>
  </div>

  <section class="cs-more{'' if p.get('more') else ' cs-more--ph'}" aria-labelledby="cs-more-h">
    <h2 class="cs-h2" id="cs-more-h">More case studies</h2>
    <ul class="pm-showcase-grid">{p.get('more') or ''.join(f'<li>{showcase(k, t, s, b, e, href=LANDING, more="")}</li>' for k, t, s, b, e in MORE)}</ul>
  </section>

  <p class="pm-meta-text cs-colophon">© 2026 {NAME} · Built on Paper × Midnight {VER}</p>
</div>
</div>

<script>
(function () {{
  var root = document.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var themeBtn = document.getElementById('cs-theme');
  function isDark() {{ var t = root.getAttribute('data-theme'); return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }}
  function sync() {{ themeBtn.setAttribute('aria-pressed', String(isDark())); }}
  themeBtn.addEventListener('click', function () {{ root.setAttribute('data-theme', isDark() ? 'light' : 'dark'); sync(); }});
  sync();

  // View toggle (WAI-ARIA tabs, automatic activation)
  var tabs = [].slice.call(document.querySelectorAll('[data-views] > [role="tablist"] > [role="tab"]'));
  function select(t, focus) {{
    tabs.forEach(function (x) {{ var on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }});
    if (focus) t.focus();
    if (links) spy();
  }}
  tabs.forEach(function (t, i) {{
    t.addEventListener('click', function () {{ select(t); }});
    t.addEventListener('keydown', function (e) {{
      var k = {{ ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }}[e.key];
      if (k === undefined) return; e.preventDefault(); select(tabs[(k + tabs.length) % tabs.length], true);
    }});
  }});
  function openFromHash() {{ var h = location.hash && document.querySelector(location.hash); if (h && h.closest('#view-detailed')) {{ select(document.getElementById('tab-detailed')); h.scrollIntoView(); }} }}
  window.addEventListener('hashchange', openFromHash); openFromHash();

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

MENSIO = dict(page_title='Mensio Case Study', out='mensio/index.html', sections=SECTIONS, body=BODY,
    header=f'''  <header class="cs-head">
    <p class="pm-card__eyebrow"><span class="pm-meta-text">2026</span> · Mensio</p>
    <h1 class="cs-title">Redesigning Mensio’s custom chart builder for <span class="cs-nowrap">self-serve</span> data analysis</h1>
    <ul class="cs-badges" aria-label="Status and disciplines"><li class="pm-badge pm-badge--success">{S["success"]}Shipped</li><li class="pm-badge">Product design</li><li class="pm-badge">Redesign</li><li class="pm-badge">Web</li></ul>
  </header>

  <section class="cs-facts" aria-label="Project details"><dl class="cs-facts__list">
    <div><dt>Role</dt><dd>Product designer</dd><dd>Co-led every design decision</dd><dd>Acting PM</dd></div>
    <div><dt>Team</dt><dd>2 designers</dd><dd>2 engineers</dd></div>
    <div><dt>Timeline</dt><dd>June – September 2026</dd></div>
    <div><dt>Skills</dt><dd>User research</dd><dd>Product design</dd><dd>Design QA</dd></div>
  </dl></section>''',
    tldr=f'''      <dl class="cs-tldr__rows">
        <div class="cs-tldr__row"><dt>Background</dt><dd>Mensio tracks brand exposure across 185 TV networks and 2,000+ social handles.</dd></div>
        <div class="cs-tldr__row"><dt>Problem</dt><dd>Customers couldn’t build charts on their own, so every custom request went through an analyst.</dd></div>
        <div class="cs-tldr__row"><dt>Approach</dt><dd>We studied the analysts’ workflow and built their follow-up questions into a guided chart builder.</dd></div>
        <div class="cs-tldr__row"><dt>Outcome</dt><dd>Guided Setup shipped in 14 weeks. Customers now build their own charts.</dd></div>
      </dl>
      {stats([('~10 min', 'From question to chart, down from about a day'), ('−40%', 'Custom requests to analysts'), ('3×', 'Charts built by customers')], ' pm-stats--sm cs-tldr__stats')}
      <p class="pm-meta-text cs-proj">Projected impact, not yet measured.</p>''')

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
    steps = ('<ol class="ms-tlr">' + ''.join(
        f'<li><span class="ms-tlr__n">{i + 1}</span><p class="ms-tlr__who">{LANES[lane]}</p>'
        f'<p class="ms-tlr__t"><span>{t[0]}</span> <span>{t[1]}</span></p></li>' for i, (lane, t, _, _) in enumerate(STEPS8)) + '</ol>')
    from cs_parts import AFTER6
    after = ('<p class="ms-tlr__k">Before: 8 steps, 2 people, 3 tools</p>' + steps
             + '<p class="ms-tlr__k ms-tlr__k--after">After: 6 steps, the customer alone, in Mensio</p><ol class="ms-tlr ms-tlr--after">'
             + ''.join(f'<li><span class="ms-tlr__n">{i + 1}</span><p class="ms-tlr__t">{t}</p></li>' for i, t in enumerate(AFTER6)) + '</ol>')
    problem = after + stats([('~1 day', 'per request, end to end'), ('85%', 'of an analyst’s day on requests'),
                             ('1 in 3', 'requests came back for rework')], ' pm-stats--sm ms-tls__stats')
    asks = ('<p class="ms-tla__head"><span>What analysts asked</span><span>Guided Setup step</span></p><ol class="ms-tla">'
            + ''.join(f'<li><p class="ms-tla__q">“{q}”</p>{I["arrow"]}<p class="ms-tla__s">{s}</p></li>' for q, s in MS_ASKS) + '</ol>')
    research_after = MP.callout('Design goal', 'Have the product ask the questions an analyst would.')
    road = ('<ol class="ms-tlm">' + ''.join(
        f'<li><div><p class="ms-tlm__k">Stakeholders wanted</p><h4>{w}</h4></div><div><p class="ms-tlm__k">Interviews showed</p><p>{e}</p></div>'
        f'<div class="ms-tlm__b"><p class="ms-tlm__k">We built</p><h4>{b}</h4></div></li>' for w, e, b in [
            ('A left-to-right flow', 'Analysts asked the same follow-ups, in the same order', 'Guided Setup'),
            ('Only what’s relevant', 'Filters confused customers; 1 in 3 requests needed rework', 'Options that fit each step'),
            ('Pre-set views', 'Most requests were a metric plus a brand or program', 'Six presets')]) + '</ol>')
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
                  'Customers emailed a one-line request, and it became eight steps across two people and three tools. Now the customer does it alone, in six.',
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
    mk_css = (CP._between(CP.CSS, '/* Annotation badges', '/* Expand control')
              + CP._between(CP.CSS, '/* Feature cards: Card --outlined', '/* Thumbnail:'))
    ann_js = CP._between(CP.JS, '  // Final-screen annotations', '  // Lightbox:').replace(
        'window.TabletScreen.reveal(btns[i]);', "btns[i].scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });")
    return html, mk_css + CP.PT_CSS + MS_TL_CSS, ann_js

MS_TL_CSS = """
/* Hero: the prototype video (cs_parts.hero); undo the old banner draft's .cs-hero rules in PAGE_CSS */
.cs-hero { aspect-ratio: auto; overflow: visible; background: none; border-radius: 0; color: inherit; margin: 0 0 var(--space-10); }
.cs-hero__video { aspect-ratio: 1440 / 1024; }
.pm-stats.cs-reach { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@container (min-width: 600px) { .pm-stats.cs-reach { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.cs-trio { display: grid; gap: var(--space-4); grid-template-columns: minmax(0, 1fr); }
@container (min-width: 768px) { .cs-trio { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.cs-trio > .pm-panel { height: 100%; }
.cs-proj { margin: calc(var(--space-2) * -1) 0 0; }
.cs-tldr__body .cs-proj { margin: calc(var(--space-6) * -1) 0 0; }
/* Starting assumption: two panels of equal height, each holding its evidence in a 16:10 well at the bottom */
.cs-pair--ev > .pm-panel { display: flex; flex-direction: column; }
.cs-pair--ev .pm-panel__body { flex: 1; display: flex; flex-direction: column; gap: var(--space-4); }
.cs-pair--ev .pm-panel__body > .pm-media { margin-top: auto; border-radius: var(--radius-sm); }
/* Mensio body: subsections, bullets, stat values on one top line */
.cs-section > .pm-stats { align-items: start; } .cs-section > .pm-stats .pm-stats__item { justify-content: flex-end; }  /* values share a top line when labels wrap */
.cs-sub { margin-top: var(--space-6); display: grid; gap: var(--space-1); }
.cs-sub__k { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.cs-sub .cs-h3 { margin: 0; }
.cs-bullets { margin: 0; padding-left: 1.25em; display: grid; gap: var(--space-2); max-width: var(--reading-max-width); font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); }
.cs-bullets li::marker { color: var(--color-text-tertiary); }
/* ===== Mensio TL;DR story (Procense's blocks, PT_CSS) ===== */
/* The request: eight steps, number + who + a two-line title; four across from a 480px stage, two below */
.ms-tlr { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-5) var(--space-4); grid-template-columns: repeat(2, minmax(0, 1fr)); }
@container pr-tlv (min-width: 480px) { .ms-tlr { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.ms-tlr li { display: grid; gap: var(--space-1); align-content: start; }
.ms-tlr__n { display: grid; place-items: center; width: 28px; height: 28px; margin-bottom: var(--space-2); border-radius: 50%; background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-default); font-family: var(--font-meta); font-size: var(--type-label); font-variant-numeric: tabular-nums; color: var(--color-text-primary); }
.ms-tlr__who { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-tlr__t { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-tlr__t > span { display: block; }
.ms-tlr__k { margin: 0 0 var(--space-4); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-tlr__k--after { margin-top: var(--space-6); padding-top: var(--space-5); border-top: 1px solid var(--color-border-subtle); }
@container pr-tlv (min-width: 480px) { .ms-tlr--after { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
.ms-tlr--after .ms-tlr__n { background: var(--color-action-primary); color: var(--color-text-on-accent); box-shadow: none; }
.pm-stats.ms-tls__stats { margin: var(--space-6) 0 0; padding-top: var(--space-6); border-top: 1px solid var(--color-border-subtle); align-items: start; }
.ms-tls__stats .pm-stats__item { justify-content: flex-end; }
/* What analysts asked -> the step that asks it now */
.ms-tla__head { margin: 0 0 var(--space-3); display: grid; grid-template-columns: minmax(0, 1fr) 16px 8.5rem; gap: var(--space-3); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-tla__head span:last-child { grid-column: 3; }
.ms-tla { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-2); }
.ms-tla li { display: grid; grid-template-columns: minmax(0, 1fr) 16px 8.5rem; gap: var(--space-3); align-items: center; }
.ms-tla li > .pm-icon { width: 16px; height: 16px; color: var(--color-text-tertiary); }
.ms-tla__q { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.ms-tla__s { margin: 0; padding: var(--space-2) var(--space-3); border-radius: var(--radius-sm); background: var(--color-bg-elevated); box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-xs); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-tl-goal { display: grid; gap: var(--space-2); padding: var(--panel-p); }
.ms-tl-goal__t { margin: 0; font-size: var(--type-h4); line-height: var(--line-h4); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
/* Roadmap: wish -> evidence -> built; three columns from a 560px stage, stacked below */
.ms-tlm { list-style: none; margin: 0; padding: 0; display: grid; }
.ms-tlm li { display: grid; gap: var(--space-3); padding: var(--space-4) 0; border-top: 1px solid var(--color-border-subtle); }
.ms-tlm li:first-child { border-top: 0; padding-top: 0; } .ms-tlm li:last-child { padding-bottom: 0; }
@container pr-tlv (min-width: 560px) { .ms-tlm li { grid-template-columns: minmax(0, 1fr) minmax(0, 1.3fr) minmax(0, 1fr); column-gap: var(--space-5); } }
.ms-tlm__k { margin: 0 0 var(--space-1); font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.ms-tlm h4 { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.ms-tlm p:not(.ms-tlm__k) { margin: 0; font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }
.ms-tlm__b h4 { color: var(--color-action-selected-text); }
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
             .replace("} else if (img) {", "} else if (it.querySelector('video')) { var sv = it.querySelector('video'); node = document.createElement('video'); node.src = sv.currentSrc; node.poster = sv.poster; node.muted = node.loop = node.controls = node.playsInline = true; node.setAttribute('aria-label', sv.getAttribute('aria-label')); node.currentTime = sv.currentTime; sv.pause(); if (!reduce) node.play().catch(function () {});\n      } else if (it.querySelector('[data-fit]')) { node = it.querySelector('[data-fit]').cloneNode(true); node.removeAttribute('style');\n      } else if (img) {")
             .replace("dlg.querySelector('[data-lb-total]').textContent = items.length;",
                      "dlg.querySelector('[data-lb-total]').textContent = items.length;\n    if (items.length < 2) dlg.querySelectorAll('[data-lb-prev], [data-lb-next], .pm-lightbox__count').forEach(function (e) { e.hidden = true; });"))
    _mh, _mc = more_cards(MORE_MENSIO)
    MENSIO.update(more=_mh, body=BODY + CP.lightbox(), tldr_after=_h, css=CS.PARTS_CSS + MP.MP_CSS + LB_CSS + _c + _mc, js=CS.PARTS_JS + MP.MP_JS + LB_JS + _j)
    print(len(render(MENSIO)))

