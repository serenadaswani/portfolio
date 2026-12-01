import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import I, S, IMG, showcase
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
tokens = open(os.path.join(REPO, 'design-system', 'css', 'tokens.css')).read()
comps = open(os.path.join(REPO, 'design-system', 'css', 'components.css')).read()
NAME = 'Serena Daswani'
VER = 'v1.9'
# Real content comes from site.js (see CLAUDE.md). Anything marked Placeholder or TBC is still to replace.
FEATURED = [  # strongest first: full width. Heading + a one-line summary, written by Serena; details live on the case study.
    ('mensio', 'Redesigning Mensio’s custom chart builder for self-serve data analysis', 'Empowered customers to explore and visualize data without analyst support.', ['Product design', 'Redesign', 'Web'], '', 'mensio/index.html'),
    ('procense', 'Digitizing manufacturing QA forms to increase batch execution speed by 10%', 'Unified batch records and SOPs into a traceable digital workflow.', ['Product design', 'End-to-end', 'Tablet'], '', 'procense/index.html')]
MORE = [  # two-up below
    ('apple', 'Redesigning QA report creation for a projected 30% lift in adoption', 'Simplified report creation, organization, and review across internal QA teams.', ['Product design', 'Redesign', 'Internal'], '', 'apple/index.html'),
    ('omni', 'Introducing AI autofill to cut e-commerce listing time by 60%', 'Helped sellers generate, refine, and customize product listings with AI.', ['Product design', 'AI', 'Web'], '', 'omnisynkai/index.html')]
# Titles match the résumé (Serena, 2026-12-01); the last field is the one-line scope shown under each role
ROLES = [('D', 'Deploy', 'UX/UI designer', 'Jan 2026 – Present', True, 'Mensio’s chart builder, and a design system used across 4 products.'),
         ('A', 'Apple', 'UX/UI designer, contract', 'Aug 2024 – Dec 2025', False, 'Sole designer on an internal QA reporting tool.'),
         ('O', 'OmniSynkAI', 'Product design intern', 'Jul – Sep 2024', False, 'Designed AI autofill for e-commerce product listings.'),
         ('P', 'Procense', 'Product designer, contract', 'Jan 2022 – Aug 2024', False, 'Sole designer on a tablet app that digitized manufacturing QA forms.')]
# How I work: three strengths as icon tiles, a phrase each (Serena, 2026-12-01: less text)
WORK = [('chart-column', 'Complex data, made simple'), ('layers', 'Design systems and accessibility'), ('code-xml', 'Prototyping in code')]
# Quick facts under the photo (after ericsin.com's small labelled facts). A value of None stays hidden until Serena fills it in.
FACTS = [('Usual spot', 'Philz Coffee'),
         ('Cheering for', 'Bay Area teams'),
         ('Ecosystem', 'All in on Apple'),
         ('Off the clock', 'Streetwear, Lego, Beli, new cities'),
         ('Lego sets built', None), ('Beli rankings', None), ('Cities explored', None), ('Playlists curated', None)]
# Camera roll under the bio (Serena, 2026-12-01): (photo path or None, caption, alt). None shows a labelled placeholder
# tile until she sends the photo; swap every None before the site goes live.
ROLL = [(None, 'Puppet', 'Puppet, the dog we rescued'),
        (None, 'Lego builds', 'A finished Lego build'),
        (None, 'Streetwear', 'An outfit'),
        (None, 'Matcha & coffee', 'A matcha'),
        (None, 'New cities', 'A trip'),
        (None, 'Bay Area sports', 'At a game')]
EDUCATION = ('University of California, Davis', 'B.A. Design, minor in Psychology', '2020 – 2023')
SOCIAL = [('LinkedIn', 'https://www.linkedin.com/in/serena-daswani'), ('GitHub', 'https://github.com/serenadaswani')]  # Framer removed (Serena, 2026-12-01)
SECTIONS = ['Work', 'About']
BIO = ['I’m a product designer in San Francisco who turns complexity into clarity. I’m designing at Deploy; before that I designed at Apple and Procense, and interned at OmniSynkAI.',
       'My background is enterprise design: data-heavy tools for testing, QA and engineering. I’m hands-on from research and prototyping through to UI polish.']

# Project art, after Apple Music's banners: a bright brand-colour background, a soft glow behind the screenshot,
# and the screenshot fading into the background at its cropped bottom edge. The darkest tone sits top-left, where the
# white logo and text are, so white text keeps >= 4.5:1 there (Mensio #175CFF 5.2:1, Procense #1B2026 16.4:1,
# Apple #000 21:1, OmniSynkAI #4745B0 7.7:1). Literal hex is project art (each brand's own colours), not UI chrome.
BRAND = {
    'mensio':   {'bg': 'linear-gradient(160deg, #175CFF 0%, #175CFF 40%, #206CFD 62%, #3693F9 100%)', 'glow': 'rgb(255 255 255 / 45%)'},
    'procense': {'bg': 'radial-gradient(120% 90% at 90% 100%, #2483FF 0%, rgb(36 131 255 / 0%) 60%), #1B2026', 'glow': 'rgb(36 131 255 / 55%)'},
    'apple':    {'bg': 'radial-gradient(110% 80% at 85% 100%, #2C2C2E 0%, #000000 60%), #000000', 'glow': 'rgb(255 255 255 / 14%)'},
    'omni':     {'bg': 'linear-gradient(160deg, #4745B0 0%, #5B43E8 40%, #755CFB 75%, #9B94E0 100%)', 'glow': 'rgb(255 255 255 / 40%)'},
}
# White logos for the card (official artwork in landing/logos/, every fill forced to currentColor = white here)
CARD_LOGO = {'mensio': ('mensio', 22, 'Mensio'), 'procense': ('procense', 15, 'Procense'), 'apple': ('apple', 26, 'Apple'), 'omni': ('omnisynkai', 20, 'OmniSynkAI')}
def white_logo(k):
    f, hgt, name = CARD_LOGO[k]
    svg = open(os.path.join(REPO, 'landing', 'logos', f + '.svg')).read().strip()
    svg = re.sub(r'<defs>.*?</defs>', '', svg, flags=re.S)
    svg = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', svg)
    svg = re.sub(r'\s(width|height)="[^"]*"', '', svg, count=2)
    vb = re.search(r'viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"', svg)
    wid = round(hgt * float(vb.group(1)) / float(vb.group(2))) if vb else hgt * 4
    svg = svg.replace('<svg ', f'<svg class="lp-card-logo" style="height:{hgt}px;--lp-logo-h:{hgt}px;--lp-logo-w:{wid}px" role="img" aria-label="{name}" focusable="false" ', 1)
    return svg

# Card summaries are kept in FEATURED/MORE but not shown (2026-11-16: heading + tags carry the card; details live on the case study)
SHOW_SUMMARY = False

def card(p):
    k, t, sub, badges, eyebrow, href = p
    html = showcase('white', t, sub if SHOW_SUMMARY else '', badges, eyebrow, href=href or '#work', more='')
    html = html.replace('class="pm-card pm-card--showcase"', f'class="pm-card pm-card--showcase lp-tint" style="--lp-bg:{BRAND[k]["bg"]};--lp-glow:{BRAND[k]["glow"]}"', 1)
    html = html.replace('<div class="pm-card__copy">', f'<div class="pm-card__copy">{white_logo(k)}', 1)
    # Placeholder asset: a white 8px-rounded rectangle until the real (white) screenshot exists
    i = html.index('<div class="pm-card__shot">'); j = html.index('</div></div></article>')
    return html[:i] + '<div class="pm-card__shot"><div class="lp-shot" aria-hidden="true"></div>' + html[j:]

# Company logos (official artwork, saved in landing/logos/). Text parts use currentColor so they flip with the theme;
# brand accents keep their colour. Heights are optically balanced: all-caps and wide wordmarks sit smaller.
LOGO_H = {'Deploy': 22, 'Apple': 24, 'OmniSynkAI': 17, 'Procense': 13}
def logo(org):
    svg = open(os.path.join(REPO, 'landing', 'logos', org.lower() + '.svg')).read().strip()
    return svg.replace('<svg ', f'<svg class="lp-logo" style="height:{LOGO_H[org]}px" aria-hidden="true" focusable="false" ', 1)

def role(m, org, r, yrs, now, scope=''):
    dot = '<span class="pm-hero__dot" aria-hidden="true"></span>' if now else ''
    return (f'<li class="pm-experience__item">'
            f'<div class="pm-experience__head"><h3 class="pm-experience__org">{logo(org)}' + f'<span class="pm-sr">{org}</span>' + f'</h3><span class="pm-experience__role">{r}</span></div>'
            f'<span class="pm-experience__years">{dot}{yrs}</span>' + '</li>')  # no scope line: logo, role and dates only

def sec_head(n, label, hid, title, sub):
    """Section header (after ericsin.com): microcopy, then the heading with a quiet second line."""
    # No numbered microcopy: it repeated the sidebar nav and the heading. n and label are kept for the call sites.
    return (f'<div class="lp-sec__head">'
            f'<h2 class="lp-sec__h" id="{hid}">{title}<span>{sub}</span></h2></div>')

def date_nb(yrs):
    """Keep each date whole and the dash with the start date, so a narrow column breaks as 'Jan 2026 –' / 'Present'."""
    a, _, b = yrs.partition(' – ')
    nb = lambda t: t.replace(' ', '\u00a0')
    return f'{nb(a)}\u00a0– {nb(b)}' if b else nb(a)

def tl_item(i, n, m, org, r, yrs, now, scope=''):
    """Timeline row: dates · dot on the rail · logo with the role underneath, centred on the row."""
    p = i / (n - 1) if n > 1 else 1
    return (f'<li class="lp-tl__item{" is-current" if now else ""}" style="--p:{p:.4f}">'
            f'<span class="lp-tl__date pm-meta-text">{date_nb(yrs)}</span>'
            '<span class="lp-tl__dot" aria-hidden="true"></span>'
            f'<div class="lp-tl__body"><h4 class="lp-tl__org">{logo(org)}<span class="pm-sr">{org}</span></h4>'
            f'<span class="lp-tl__role">{r}</span></div></li>')  # scope lines removed (Serena, 2026-12-01: the résumé has them)

def ext(label, href):
    return f'<a class="pm-link pm-link--subtle" href="{href}" target="_blank" rel="noopener">{label}<span class="pm-sr"> (opens in a new tab)</span></a>'

PAGE_CSS = r"""
/* Page background: white in light (the system's canvas token stays paper); dark is unchanged */
@media (prefers-color-scheme: light) { :root:not([data-theme="dark"]) { --color-bg-canvas: var(--white); } }
[data-theme="light"] { --color-bg-canvas: var(--white); }
body { background: var(--color-bg-canvas); }
/* Side column on paper where it is a sidebar (>=1024px); dark keeps the surface step */
.lp { --lp-aside-bg: var(--paper); }
[data-theme="dark"] .lp { --lp-aside-bg: var(--color-bg-surface); }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .lp { --lp-aside-bg: var(--color-bg-surface); } }
@container (min-width: 1024px) { .pm-split__aside { background: var(--lp-aside-bg); } }

/* Dividers between sections carry the spacing (Divider default strength, lg size) */
.pm-split__main > .pm-divider + .pm-split__section { margin-top: 0; }

/* About + Experience share one section: bio, then an "Experience" sub-heading and the timeline */
/* Sub-section heading (Experience): the same left-column pattern, one step smaller (h4 size). At that size the second
   line is not WCAG large text, so it stays tertiary (4.5:1+) rather than the lighter large-text grey. */
.lp-sec__h.lp-sec__h--sub { font-size: var(--type-h4); line-height: var(--line-h4); letter-spacing: var(--tracking-h4); }
.lp-sec__h.lp-sec__h--sub span { color: var(--color-text-tertiary); }
.lp-sec__head--sub { margin-top: var(--space-6); }
@container (min-width: 768px) { .lp-sec__head--sub, .lp-sec__body--sub { margin-top: var(--space-8); } }
/* Resume in the side nav: a link out, marked with the external icon (14px, centred) */
.pm-sidenav__item.lp-nav-ext { justify-content: flex-start; align-items: center; gap: var(--space-1); }
.lp-nav-ext .pm-icon { width: 14px; height: 14px; flex: none; }

/* Sections (after ericsin.com): microcopy + heading on the left, content on the right (>=768px main column).
   Work keeps its grid full width under the header row. */
.lp-sec { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-6); }
@container (min-width: 768px) {
  .lp-sec { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); column-gap: var(--space-10); row-gap: var(--space-10); align-items: start; }
  .lp-sec__full { grid-column: 1 / -1; }
}
.lp-sec__head { display: grid; gap: var(--space-3); align-content: start; }
/* Heading pair (after ericsin.com): same size and weight, primary vs a lighter grey.
   h3 is 24px from 768px up, which is WCAG large text, so there the sub-line may use the 3:1 grey
   (color-border-strong: 3.77:1 light, 3.67:1 dark). Below 768px h3 is 23px, so it stays tertiary (4.5:1+).
   prefers-contrast: more keeps tertiary everywhere. */
.lp-sec__h { margin: 0; display: grid; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); color: var(--color-text-primary); text-wrap: balance; }
.lp-sec__h span { color: var(--color-text-tertiary); }
@media (min-width: 768px) and (prefers-contrast: no-preference) { .lp-sec__h span { color: var(--color-border-strong); } }
.lp-sec__body { container: lp-body / inline-size; min-width: 0; }
.lp-sec__intro { margin: 0; max-width: 48ch; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }


/* Timeline: dates · rail with one dot per role · logo with the role underneath, each row centred.
   The rail and soft dots use color-border-default (decorative); the current role's dot is the selection colour.
   Animation (once, when the section comes into view): the line grows from the oldest role up to the present one,
   each row and dot appearing as the line reaches it, and lands on the current role with a small pulse.
   Static with reduced motion or without JS. */
.lp-tl { --lp-row: 76px; --lp-date: 9.5rem; --lp-gap: var(--space-5); --lp-dur: calc(var(--motion-duration-base) * 7);
  position: relative; list-style: none; margin: 0; padding: 0; }
.lp-tl::before { content: ""; position: absolute; left: calc(var(--lp-date) + var(--lp-gap) + 5px); top: calc(var(--lp-row) / 2); bottom: calc(var(--lp-row) / 2); width: 2px; border-radius: 1px; background: var(--color-border-default); transform-origin: 50% 100%; }
.lp-tl__item { display: grid; grid-template-columns: var(--lp-date) 12px minmax(0, 1fr); column-gap: var(--lp-gap); align-items: center; height: var(--lp-row); }
.lp-tl__date { text-align: right; text-wrap: balance; }
.lp-tl__item.is-current .lp-tl__date { color: var(--color-text-primary); }
.lp-tl__dot { position: relative; width: 12px; height: 12px; border-radius: 50%; background: var(--color-bg-canvas); box-shadow: inset 0 0 0 2px var(--color-border-default); }
.lp-tl__item.is-current .lp-tl__dot { background: var(--color-selected-indicator); box-shadow: 0 0 0 3px var(--color-action-selected-bg); }
.lp-tl__body { display: grid; gap: var(--space-1); justify-items: start; min-width: 0; }
.lp-tl__org { margin: 0; display: flex; align-items: center; min-height: 26px; }
.lp-tl .lp-logo { display: block; width: auto; color: var(--color-text-primary); }
.lp-tl__role { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-primary); }
.lp-tl__scope { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); text-wrap: pretty; }
@container lp-body (max-width: 479px) { .lp-tl { --lp-date: 6.5rem; --lp-gap: var(--space-4); } }

.lp-anim .lp-tl::before { transform: scaleY(0); }
.lp-anim .lp-tl__dot { transform: scale(0); }
.lp-anim .lp-tl__date, .lp-anim .lp-tl__body { opacity: 0; transform: translateY(var(--space-1)); }
.lp-anim .lp-tl.is-in::before { transform: scaleY(1); transition: transform var(--lp-dur) linear; }
.lp-anim .lp-tl.is-in .lp-tl__dot { transform: none; transition: transform var(--motion-duration-base) var(--motion-ease) calc(var(--p) * var(--lp-dur)); }
.lp-anim .lp-tl.is-in .lp-tl__date, .lp-anim .lp-tl.is-in .lp-tl__body { opacity: 1; transform: none; transition: opacity calc(var(--motion-duration-base) * 2) var(--motion-ease) calc(var(--p) * var(--lp-dur)), transform calc(var(--motion-duration-base) * 2) var(--motion-ease) calc(var(--p) * var(--lp-dur)); }
.lp-anim .lp-tl.is-in .is-current .lp-tl__dot::after { content: ""; position: absolute; inset: -3px; border-radius: 50%; box-shadow: 0 0 0 2px var(--color-selected-indicator); opacity: 0; animation: lp-land calc(var(--motion-duration-base) * 4) var(--motion-ease) var(--lp-dur) 1; }
@keyframes lp-land { from { opacity: .6; transform: scale(1); } to { opacity: 0; transform: scale(2.2); } }

/* Project cards (after Apple Music's banners): brand background, white logo + text top-left, the white screenshot
   offset right with a soft glow behind it, fading into the background at its cropped bottom edge. Same in both themes. */
.pm-card--showcase.lp-tint, .pm-card--showcase.lp-tint:hover, .pm-card--showcase.lp-tint:focus-within { background: var(--lp-bg); box-shadow: none; isolation: isolate; }
/* Hover and keyboard focus on the whole card: it rises and its shadow grows (about 10% larger than before) */
.pm-card--showcase.lp-tint:focus-within { box-shadow: 0 4px 14px rgb(27 32 38 / 12%); }
@media (hover: hover) { .pm-card--showcase.lp-tint:hover { box-shadow: 0 4px 14px rgb(27 32 38 / 12%); } }
@media (prefers-reduced-motion: no-preference) {
  .pm-card--showcase.lp-tint:focus-within { transform: translateY(calc(-1 * var(--space-1))); }
  @media (hover: hover) { .pm-card--showcase.lp-tint:hover { transform: translateY(calc(-1 * var(--space-1))); } }
}
.lp-tint .pm-card__copy { min-width: 0; gap: var(--space-2); }
.lp-card-logo { display: block; width: auto; margin-bottom: var(--space-6); color: var(--color-text-on-image); }
/* Heading and summary share one fixed width on every card (16.5rem: what the half-width cards have beside their logo), so they wrap the same way everywhere */
.lp-tint .pm-card__title, .lp-tint .pm-card__sub { width: min(100%, 16.5rem); max-width: none; }
.lp-tint .pm-card__title { text-wrap: balance; }
.lp-tint .pm-card__title a, .lp-tint .pm-card__sub { color: var(--color-text-on-image); }
/* Tags on colour: frosted white, white text */
.lp-tint .pm-badge { background: color-mix(in srgb, var(--color-text-on-image) 16%, transparent); box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--color-text-on-image) 30%, transparent); color: var(--color-text-on-image); }
@container pm-showcase (min-width: 768px) {
  .lp-tint .pm-card__layout { grid-template-columns: minmax(0, 2fr) minmax(0, 3fr); }
  .lp-tint .pm-card__copy { align-self: start !important; }
}
/* The screenshot sits lower than the logo, offset right and cropped by the card's right edge */
/* Docked to the bottom-right corner: cropped by the card's right and bottom edges, 15% larger than its column */
.lp-tint .pm-card__shot { position: relative; align-self: end; padding: var(--space-10) 0 0 var(--space-12) !important; }
@container pm-showcase (min-width: 768px) { .lp-tint .pm-card__shot { padding: var(--space-24) 0 0 var(--space-4) !important; } }
/* Runs past the bottom edge too (cropped), so it sits low in the card */
.lp-tint .lp-shot { margin-bottom: calc(-1 * var(--space-10)); }
@container pm-showcase (min-width: 768px) { .lp-tint .lp-shot { margin-bottom: calc(-1 * var(--space-16)); } }
@container pm-showcase (max-width: 479px) { .lp-tint .pm-card__shot { padding: var(--space-8) 0 0 var(--space-8) !important; } }
.lp-tint .pm-card__shot::before { content: ""; position: absolute; z-index: -1; inset: 15% -10% -20% 0; background: radial-gradient(closest-side, var(--lp-glow), transparent); pointer-events: none; }
/* Lifted, not pasted on (after Apple Music's album art): a soft two-layer outer shadow plus a faint inner vignette
   drawn on top of the image (::after), so the edges blend into the background. No fade: the whole screenshot stays visible. */
.lp-shot { position: relative; width: 115%; aspect-ratio: 16 / 10; border-radius: var(--radius-md) 0 0 0; background: var(--color-text-on-image);
  box-shadow: 0 1px 2px rgb(0 0 0 / 6%), 0 var(--space-4) var(--space-10) calc(-1 * var(--space-2)) rgb(0 0 0 / 18%); }
.lp-shot::after { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
  box-shadow: inset 0 0 0 1px rgb(255 255 255 / 12%), inset 0 0 var(--space-6) rgb(0 0 0 / 7%); }
/* Logo top-right above the screenshot, vertically centred with the title on the left (from 480px card width;
   narrower cards keep the logo above the title so the title never truncates) */
@container pm-showcase (min-width: 480px) {
  .lp-tint .pm-card__copy > .lp-card-logo { position: absolute; z-index: 1; right: var(--space-8); margin: 0;
    top: calc(var(--space-8) + (var(--type-h3) * var(--line-h3) - var(--lp-logo-h)) / 2); }
  .lp-tint .pm-card__copy { padding-right: calc(var(--space-8) + var(--lp-logo-w-max, 140px) + var(--space-6)) !important; }
  /* Tags sit below the logo, so they may use the space kept free for it and stay on one row */
  .lp-tint .pm-card__meta { margin-right: calc(-1 * (var(--lp-logo-w-max, 140px) + var(--space-6))); }
}
@container pm-showcase (min-width: 768px) { .lp-tint .pm-card__copy { padding-right: var(--space-8) !important; } }
@media (prefers-reduced-motion: no-preference) {
  .pm-card--showcase.lp-tint { transition: box-shadow var(--motion-duration-base) var(--motion-ease), transform var(--motion-duration-base) var(--motion-ease); }
  .lp-shot { transition: transform var(--motion-duration-base) var(--motion-ease); }
}
@media (hover: hover) and (prefers-reduced-motion: no-preference) { .pm-card--showcase.lp-tint:hover .lp-shot { transform: translateY(calc(-1 * var(--space-1))); } }
/* ===== Landing composition (v1.8) =====
   Layout: split. Sticky 360px intro + vertical nav on the left (≥1024px); work, about, experience, contact on the right.
   Work = Card --showcase: strongest projects full width, then two-up. */
html { scroll-padding-top: var(--space-6); }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
body { font-family: var(--font-sans); }
.lp { container-type: inline-size; padding-left: env(safe-area-inset-left, 0px); padding-right: env(safe-area-inset-right, 0px); }
.lp-tools { display: flex; align-items: center; gap: var(--space-2); }
.lp-tip { left: auto; right: 0; transform: none; } /* the toggle sits at the right edge: open the tip leftwards */
.lp-about { display: grid; gap: var(--space-8); }
.lp-about p { margin: 0; max-width: 60ch; font-size: var(--type-body-md); line-height: var(--line-body-md); color: var(--color-text-secondary); text-wrap: pretty; }
.lp-about p:first-child { font-size: var(--type-body-lg); line-height: var(--line-body-lg); color: var(--color-text-primary); }
.lp-colophon { margin: var(--space-16) 0 0; padding-top: var(--space-4); border-top: 1px solid var(--color-border-subtle); }
"""

CUR = ' aria-current="location"'
NAV = (''.join(f'<li><a class="pm-sidenav__item" href="#{s.lower()}"{CUR if j == 0 else ""} data-spy>{s}</a></li>' for j, s in enumerate(SECTIONS))
       + f'<li><a class="pm-sidenav__item lp-nav-ext" href="resume/Serena-Daswani-Resume.pdf" target="_blank" rel="noopener">Resume{I["ext"]}<span class="pm-sr"> (PDF, opens in a new tab)</span></a></li>')

page = f'''<title>Serena Daswani Portfolio</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&display=swap">
<style>
/* ===== Paper × Midnight {VER} · tokens.css (verbatim) ===== */
{tokens}
/* ===== Paper × Midnight {VER} · components.css (verbatim) ===== */
{comps}
{PAGE_CSS}
</style>

<div class="lp" id="top">
<div class="pm-split">
  <aside class="pm-split__aside" aria-label="Introduction">
    <div class="pm-intro">
      <span class="pm-intro__photo pm-intro__photo--empty" aria-hidden="true">{I["user"]}</span>
      <h1 class="pm-intro__name">{NAME} <span>is a product designer who builds for fun.</span></h1>
      <p class="pm-intro__text">Currently designing at Deploy. Previously at Apple and Procense.</p>
      <span class="pm-intro__status"><span class="pm-hero__dot" aria-hidden="true"></span>Designing at Deploy</span>
    </div>
    <nav class="pm-sidenav pm-split__nav" aria-label="Sections"><ul class="pm-sidenav__list">{NAV}</ul></nav>
    <div class="pm-split__foot">
      <ul aria-label="Elsewhere">{''.join(f'<li>{ext(l, h)}</li>' for l, h in SOCIAL)}</ul>
      <div class="lp-tools">
        <span class="pm-meta-text" id="lp-time" aria-label="Local time in San Francisco">--:-- PT</span>
        <span class="pm-tooltip-anchor">
          <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon pm-btn--xs" id="lp-theme" aria-pressed="false" aria-labelledby="lp-theme-tip">{I["moon"]}</button>
          <span role="tooltip" id="lp-theme-tip" class="pm-tooltip lp-tip">Dark theme</span>
        </span>
      </div>
    </div>
  </aside>

  <main class="pm-split__main">
    <section class="pm-split__section lp-sec" id="work" aria-labelledby="lp-work-h">
      <h2 class="pm-sr" id="lp-work-h">Featured work</h2>
      <ul class="pm-showcase-grid lp-sec__full">{''.join(f'<li class="pm-showcase-grid__wide">{card(p)}</li>' for p in FEATURED)}{''.join(f'<li>{card(p)}</li>' for p in MORE)}</ul>
    </section>

    <hr class="pm-divider pm-divider--default pm-divider--lg" aria-hidden="true">

    <section class="pm-split__section lp-sec" id="about" aria-labelledby="lp-about-h">
      {sec_head(2, 'About', 'lp-about-h', 'About me', 'San Francisco')}
      <div class="lp-sec__body">
        <div class="lp-about" style="gap:var(--space-4)">
          {''.join(f'<p>{x}</p>' for x in BIO)}
        </div>
      </div>
      <div class="lp-sec__head lp-sec__head--sub"><h3 class="lp-sec__h lp-sec__h--sub" id="lp-exp-h">Experience<span>2022 – 2026</span></h3></div>
      <div class="lp-sec__body lp-sec__body--sub"><ol class="lp-tl" aria-labelledby="lp-exp-h">{''.join(tl_item(len(ROLES) - 1 - j, len(ROLES), *r) for j, r in enumerate(ROLES))}</ol></div>
    </section>

    <p class="pm-meta-text lp-colophon">© 2026 {NAME} · Built on Paper × Midnight {VER}</p>
  </main>
</div>
</div>

<script>
(function () {{
  var root = document.documentElement;
  var themeBtn = document.getElementById('lp-theme');
  function isDark() {{ var t = root.getAttribute('data-theme'); return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }}
  function sync() {{ themeBtn.setAttribute('aria-pressed', String(isDark())); }}
  themeBtn.addEventListener('click', function () {{ root.setAttribute('data-theme', isDark() ? 'light' : 'dark'); sync(); }});
  sync();

  // Timeline: play bottom to top each time it comes into view; reset once it has fully left the screen,
  // so the next visit replays it. Not tied to scroll position. Skipped with reduced motion.
  var tl = document.querySelector('.lp-tl');
  if (tl && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {{
    document.documentElement.classList.add('lp-anim');
    new IntersectionObserver(function (es) {{ es.forEach(function (e) {{
      if (e.intersectionRatio >= 0.35) tl.classList.add('is-in');
      else if (!e.isIntersecting) tl.classList.remove('is-in');
    }}); }}, {{ threshold: [0, 0.35] }}).observe(tl);
  }}

  // Scroll-spy: mark the section in view with aria-current="location"
  var links = [].slice.call(document.querySelectorAll('[data-spy]'));
  function spy() {{
    var cur = links[0], line = window.innerHeight * 0.35;
    links.forEach(function (a) {{ var s = document.querySelector(a.getAttribute('href')); if (s && s.getBoundingClientRect().top < line) cur = a; }});
    if ((window.innerHeight + window.scrollY) >= document.documentElement.scrollHeight - 2) cur = links[links.length - 1];
    links.forEach(function (a) {{ if (a === cur) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); }});
  }}
  window.addEventListener('scroll', spy, {{ passive: true }}); window.addEventListener('resize', spy); spy();

  // Live local time, San Francisco (Pacific)
  var t = document.getElementById('lp-time');
  function tick() {{ try {{ t.textContent = new Intl.DateTimeFormat('en-US', {{ hour: 'numeric', minute: '2-digit', timeZone: 'America/Los_Angeles' }}).format(new Date()) + ' PT'; }} catch (e) {{ t.textContent = ''; }} }}
  tick(); setInterval(tick, 15000);

  // Work goes to the very top of the page (no shift when already there); smooth unless reduced motion (CSS scroll-behavior)
  var work = document.querySelector('[data-spy][href="#work"]');
  if (work) work.addEventListener('click', function (e) {{ e.preventDefault(); if (window.scrollY > 0) window.scrollTo({{ top: 0 }}); }});

  // Links to pages that aren't in this prototype stay put
  document.querySelectorAll('[data-soon], a[href="#work"]:not([data-spy])').forEach(function (a) {{ a.addEventListener('click', function (e) {{ e.preventDefault(); }}); }});
}})();
</script>
'''
# Content source for landing_carousel.py; the split landing page it used to write was retired (2026-11-17)
print(len(page))
