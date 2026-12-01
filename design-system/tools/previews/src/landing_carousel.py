"""Landing, carousel idea (after the Philz app): top nav, then a full-width project carousel whose background takes
each project's brand colour; the heading sits centred on top, the screenshot floats in the centre underneath, and the
neighbouring screenshots peek in from the edges. Then About + Experience.

The landing page, written to the site root (index.html; it was landing/index.html until 2026-11-17). Takes its content, brand art, logos and the timeline
with landing.py, which is kept as the content source.
Run: python3 design-system/tools/previews/src/landing_carousel.py  ->  index.html (site root)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import landing as L
import procense_hero as PH
import omnisynkai_hero as OH
import apple_public_hero as AH
import mensio_hero as MH
from lib import I, _l

PROJECTS = L.FEATURED + L.MORE
# Solid brand base under the centred text (white text: Mensio 5.24:1, Procense 16.4:1, Apple 21:1, OmniSynkAI 6.15:1)
# and a lighter brand glow behind the screenshot only. Literal hex is project art, as on landing.html.
# Page background (one step darker) and card fill (the brand colour) per project, after the Philz app's tinted card on a
# tinted page. White text on the card: Mensio 5.24:1, Procense 14.5:1, Apple 17:1, OmniSynkAI 6.15:1; the card is
# 1.2-1.5x lighter than the page, so it lifts without leaving the palette. Literal hex is project art.
HERO = {
    'mensio':   {'page': '#0F47D1', 'card': '#175CFF', 'glow': '#3693F9'},
    'procense': {'page': '#12161B', 'card': '#232A33', 'glow': '#2483FF'},
    'apple':    {'page': '#000000', 'card': '#1C1C1E', 'glow': '#3A3A3C'},
    'omni':     {'page': '#3F3A9E', 'card': '#5B43E8', 'glow': '#9B94E0'},
}

def card(i, p, clone=False):
    """One project card: logo, title, description, tags, an empty slot for the screenshot, then 'View case study'.
    Clones (for the infinite loop) are hidden from assistive tech and out of the tab order."""
    k, title, sub, badges, _, href = p
    c = HERO[k]
    tags = ''.join(f'<li class="pm-badge">{b}</li>' for b in badges)
    subp = f'<p class="cx-sub">{sub}</p>' if L.SHOW_SUMMARY else ''
    a11y = ' aria-hidden="true" inert' if clone else f' role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(PROJECTS)}: {title}"'
    return (f'<article class="cx-card cx-card--{k}" data-i="{i}"{a11y} style="--card:{c["card"]};--glow:{c["glow"]}">'
            f'<div class="cx-copy">{L.white_logo(k)}<h3 class="cx-title">{title}</h3>{subp}'
            f'<ul class="cx-tags" aria-label="Disciplines">{tags}</ul>'
            f'<a class="cx-cta" href="{href}">View case study{I["arrow"]}</a></div>'
            '<div class="cx-slot"></div></article>')

def shot(j):
    """A screenshot on the image layer, one per card in the track (j = track position). Placed by the script.
    Procense holds the case-study hero animation (procense_hero.card): it rests on the final frame (the level tablet
    with the shipped QC tests screen) and plays whenever its card becomes the active one."""
    pid = PROJECTS[j % len(PROJECTS)][0]
    # Every card has the same media: a device-sized item centred in the slot (the tablet for Procense, a white
    # placeholder of the same size and shape for the others until their art exists)
    art = (PH.card("procense/assets/screens") if pid == 'procense'
           else OH.card("omnisynkai/assets/hero", uid=str(j)) if pid == 'omni'
           else AH.card(uid=str(j)) if pid == 'apple' else MH.card() if pid == 'mensio' else '<span class="cx-shot__ph"></span>')
    inner = f'<span class="cx-shot__img cx-shot__img--device">{art}</span>'
    return f'<div class="cx-img cx-img--{pid}" data-j="{j}"><span class="cx-img__float">{inner}</span></div>'

CSS = r"""
/* How I work: three icon tiles, a short phrase each (tonal surface, cobalt icon chip); a list of rows when narrow */
.lp-how-wrap { display: grid; gap: var(--space-3); margin-top: var(--space-6); }
.lp-how__k { margin: 0; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); font-weight: var(--weight-regular, 400); color: var(--color-text-tertiary); }
.lp-how { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); }
@container lp-body (min-width: 480px) { .lp-how { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.lp-how li { display: grid; gap: var(--space-4); align-content: start; padding: var(--space-5); border-radius: var(--radius-lg); box-shadow: inset 0 0 0 1px var(--color-border-subtle); }
@container lp-body (max-width: 479px) { .lp-how li { grid-template-columns: auto minmax(0, 1fr); align-items: center; gap: var(--space-3); padding: var(--space-4); } }
/* Icons sit plain on the tile (no tinted chip), in the text colour */
.lp-how__ic { display: block; width: 22px; height: 22px; color: var(--color-text-primary); }
.lp-how__ic .pm-icon { width: 22px; height: 22px; }
.lp-how__t { font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); text-wrap: balance; }
/* Card holder (Serena, 2026-12-01: after Every Other Thursday's): cobalt pebbled leather (an SVG noise grain over the blue),
   gold stitching, her name in gold script; a horizontal ID card peeks out of the top slot. Illustration: literal leather and
   gold tones. Everything is sized in cqw of the holder, so it scales as one piece. */
.lp-wallet { position: relative; container-type: inline-size; width: min(100%, 25rem); aspect-ratio: 1 / .9; margin-top: var(--space-10); }
.lp-wallet__back, .lp-wallet__front { position: absolute; left: 0; right: 0; bottom: 0; border-radius: 4.5cqw; overflow: hidden;
  background-color: #1E4CB3; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='l'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='7'/%3E%3CfeDiffuseLighting surfaceScale='1.3' lighting-color='%23858585'%3E%3CfeDistantLight azimuth='235' elevation='48'/%3E%3C/feDiffuseLighting%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23l)'/%3E%3C/svg%3E"), radial-gradient(130% 90% at 22% 0%, rgb(255 255 255 / 16%) 0%, rgb(255 255 255 / 0) 55%), radial-gradient(140% 120% at 50% 50%, rgb(0 0 0 / 0) 55%, rgb(3 12 45 / 38%) 100%), linear-gradient(160deg, #2B5DCA 0%, #1A419C 100%);
  background-size: 120px 120px, auto, auto, auto; background-blend-mode: soft-light, normal, normal, normal; }
/* Bevelled edges (light along the top, shade along the bottom), thickness (stacked edge lines) and a two-layer shadow */
.lp-wallet__back { top: 10cqw; box-shadow: inset 0 1px 0 rgb(255 255 255 / 22%), inset 0 -2px 3px rgb(2 10 40 / 45%), inset 0 0 0 1px rgb(2 10 40 / 30%),
  0 1px 0 #163a8e, 0 2px 0 #112f75, 0 3px 0 #0d265f, 0 4cqw 6cqw -1cqw rgb(6 16 50 / 45%), 0 10cqw 14cqw -4cqw rgb(6 16 50 / 30%); }
.lp-wallet__front { top: 34cqw; z-index: 2; border-radius: 1.2cqw 1.2cqw 4.5cqw 4.5cqw; box-shadow: inset 0 1.5px 0 rgb(255 255 255 / 26%), inset 0 -2px 3px rgb(2 10 40 / 40%), inset 0 0 0 1px rgb(2 10 40 / 25%), 0 -1px 2px rgb(2 10 40 / 30%); }
/* The pocket lip casts a soft shadow onto the card tucked behind it */
.lp-wallet__lip { position: absolute; left: 2cqw; right: 2cqw; top: calc(34cqw - 5cqw); height: 5cqw; z-index: 2; pointer-events: none;
  background: linear-gradient(to top, rgb(4 14 48 / 38%) 0%, rgb(4 14 48 / 0) 100%); border-radius: 50% 50% 0 0 / 30% 30% 0 0; }
.lp-wallet.is-out .lp-wallet__lip { opacity: 0; }
@media (prefers-reduced-motion: no-preference) { .lp-wallet__lip { transition: opacity .3s ease; } }
.lp-wallet__back::after, .lp-wallet__front::after { content: ""; position: absolute; inset: 2.4cqw; border-radius: 3cqw; border: max(1.5px, .5cqw) dashed #DDBE72; pointer-events: none;
  filter: drop-shadow(0 1px 0 rgb(2 10 40 / 70%)) drop-shadow(0 -0.5px 0 rgb(255 240 200 / 25%)); }
.lp-wallet__front::after { top: 0; border-top: 0; border-radius: 0 0 3cqw 3cqw; }
/* A second card slot line on the pocket, like the reference holder */
.lp-wallet__slot { position: absolute; left: 0; right: 0; top: 7cqw; height: 0; border-top: 1px solid rgb(2 10 40 / 55%); box-shadow: 0 1px 0 rgb(255 255 255 / 16%), 0 -2px 3px rgb(2 10 40 / 25%); }
.lp-wallet__slot::after { content: ""; position: absolute; left: 2.4cqw; right: 2.4cqw; top: 2cqw; border-top: max(1.5px, .5cqw) dashed #DDBE72; filter: drop-shadow(0 1px 0 rgb(2 10 40 / 70%)); }
/* Her name, embroidered: gold satin-stitch thread (a diagonal sheen pattern over a gold fill), raised with a shadow below and a
   highlight above, and a fine stitched edge. SVG, so the thread texture scales with the holder. */
.lp-wallet__name { position: absolute; left: 50%; bottom: 5cqw; width: 74cqw; height: auto; transform: translateX(-50%); overflow: visible; }
.lp-wallet__hit { position: absolute; inset: 0; z-index: 5; margin: 0; padding: 0; border: 0; background: none; cursor: pointer; border-radius: 4.5cqw; }
.lp-wallet__hit:focus-visible { outline: var(--focus-ring-width) solid var(--color-focus-ring); outline-offset: 4px; }
.lp-wallet__hint { position: absolute; left: 0; right: 0; bottom: calc(-1 * var(--space-6)); margin: 0; text-align: center; font-family: var(--font-meta); font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-tertiary); }
.lp-wallet.is-out .lp-wallet__hint { visibility: hidden; }
/* The ID card: horizontal (ID-1 proportions): portrait left; name, role and logo marks right */
.lp-id { position: absolute; left: 50%; top: 0; z-index: 1; width: 88cqw; aspect-ratio: 85.6 / 54; margin: 0; padding: 3.5cqw; box-sizing: border-box;
  display: grid; grid-template-columns: 30cqw minmax(0, 1fr); gap: 3.5cqw; border-radius: 3.5cqw; background: var(--color-bg-elevated);
  box-shadow: inset 0 0 0 1px var(--color-border-subtle), inset 0 1px 0 rgb(255 255 255 / 35%), 0 1px 0 rgb(0 0 0 / 10%), 0 3px 8px rgb(0 0 0 / 18%); transform: translate(-50%, 0);
  background-image: linear-gradient(155deg, rgb(255 255 255 / 10%) 0%, rgb(255 255 255 / 0) 45%); }
.lp-id__photo { display: block; width: 100%; height: 100%; object-fit: cover; object-position: 50% 20%; border-radius: 2.2cqw; box-shadow: inset 0 0 0 1px rgb(0 0 0 / 8%); }
.lp-id__info { display: grid; align-content: start; gap: .6cqw; min-width: 0; }
.lp-id__info b { font-size: 5.6cqw; line-height: 1.25; font-weight: var(--weight-medium); color: var(--color-text-primary); }
.lp-id__info > span:not(.lp-id__marks) { font-size: 3.8cqw; line-height: 1.3; color: var(--color-text-secondary); }
.lp-id__runs { margin-top: 2.4cqw; padding-top: 2.4cqw; border-top: 1px dashed var(--color-border-default); font-family: var(--font-meta); font-size: 3cqw; line-height: 1.2; color: var(--color-text-tertiary); }
.lp-id__marks { display: flex; flex-wrap: wrap; align-items: center; gap: 2.4cqw 3cqw; margin-top: 1.4cqw; }
.lp-id__logo { display: block; height: 6cqw; width: auto; color: var(--color-text-primary); }  /* every mark the same height */
.lp-id__beli { display: inline-flex; align-items: center; gap: 1.2cqw; height: 6cqw; padding: 0 2.6cqw; border-radius: 999px; background: linear-gradient(90deg, #B58E3F 0%, #6F6A4A 45%, #1E3A42 100%);
  color: #FFFFFF; font-size: 3.1cqw; line-height: 1; font-weight: 700; white-space: nowrap; }
.lp-id__beli .pm-icon { width: 3.8cqw; height: 3.8cqw; }
/* Out: the card rises from the slot, comes forward, and lies over the holder; In: the reverse. Hover lifts it a little. */
@keyframes lp-id-out { 0% { transform: translate(-50%, 0) rotate(0); z-index: 1; } 42% { transform: translate(-50%, -12cqw) rotate(-1deg); z-index: 1; } 43% { z-index: 3; } 100% { transform: translate(-50%, 26cqw) rotate(-2deg); z-index: 3; } }
@keyframes lp-id-in { 0% { transform: translate(-50%, 26cqw) rotate(-2deg); z-index: 3; } 55% { transform: translate(-50%, -12cqw) rotate(-1deg); z-index: 3; } 56% { z-index: 1; } 100% { transform: translate(-50%, 0) rotate(0); z-index: 1; } }
.lp-wallet.is-out .lp-id { transform: translate(-50%, 26cqw) rotate(-2deg); z-index: 3; box-shadow: inset 0 0 0 1px var(--color-border-subtle), var(--shadow-lg); }
@media (prefers-reduced-motion: no-preference) {
  .lp-wallet.is-out .lp-id { animation: lp-id-out .75s cubic-bezier(.45, 0, .25, 1) both; }
  .lp-wallet.is-in .lp-id { animation: lp-id-in .7s cubic-bezier(.45, 0, .25, 1); }
  .lp-id { transition: transform var(--motion-duration-base) var(--motion-ease); }
  @media (hover: hover) { .lp-wallet:not(.is-out):hover .lp-id { transform: translate(-50%, -3cqw); } }
}
/* Education: one line */
.lp-edu { margin: 0; display: grid; gap: var(--space-1); }
.lp-edu b { font-size: var(--type-body-md); line-height: var(--line-body-md); font-weight: var(--weight-medium); color: var(--color-text-primary); }
.lp-edu span { font-size: var(--type-body-sm); line-height: var(--line-body-sm); color: var(--color-text-secondary); }

/* About: open to roles (Serena, 2026-12-01): a success Badge with a status dot, then LinkedIn and the résumé */
.lp-open { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3) var(--space-4); margin-top: var(--space-2); }
.lp-open__badge { margin: 0; gap: var(--space-2); padding: var(--space-1) var(--space-3); font-size: var(--type-body-sm); line-height: var(--line-body-sm); font-weight: var(--weight-medium); }
.lp-open__dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; box-shadow: 0 0 0 3px color-mix(in srgb, currentColor 22%, transparent); }
.lp-open__links { display: flex; flex-wrap: wrap; gap: var(--space-2); }

/* ===== Landing, carousel idea (after the Philz app) ===== */
body { margin: 0; font-family: var(--font-sans); background: var(--color-bg-canvas); color: var(--color-text-primary); }
.cxp { container-type: inline-size; }
.cx-nav .pm-topnav__brand { font-weight: var(--weight-medium); }
.cx-nav .pm-topnav__item .pm-icon { width: 14px; height: 14px; margin-left: var(--space-1); }

/* Hero: full width; the page background cross-fades to the active project's darker shade */
.cx { position: relative; isolation: isolate; overflow: hidden; color: var(--color-text-on-image); padding-top: var(--space-8); }
.cx-bg, .cx-bg > span { position: absolute; inset: 0; z-index: -1; }
.cx-bg > span { opacity: 0; background: var(--page); }
.cx-bg > span.is-active { opacity: 1; }

/* Track: infinite (three copies; the script recentres onto the middle copy), active card centred, a neighbour peeking
   on each side. Sized from the page width (cqw on .cxp). */
/* Wider card, bigger screenshot, more of each neighbour. The width is also capped by the window height so the whole
   centre card stays in view (below the 56px nav) on shorter screens. */
/* Geometry (after the Philz app recording). Cards scroll and snap like pages; only the centre card's surface shows.
   Screenshots sit on a separate layer above the cards: the active one large and in front, its neighbours smaller (42%)
   and behind it, centred just past the main screenshot's edge so they reach only slightly into the card. As you scroll,
   the script interpolates every screenshot's position, size and stacking from the scroll position, so an incoming one
   grows and comes forward while the outgoing one shrinks back. --cx-img is sized from the window height so the top of
   About shows below the hero. */
/* Sizes live on the section so the track and the image layer share them */
/* The centre card spans the section with a 60px margin each side; the screenshot keeps its own size and the rest is padding */
.cx { --cx-margin: 60px; --cx-w: calc(100cqw - 2 * var(--cx-margin)); --cx-img: min(960px, calc(var(--cx-w) - 2 * var(--space-16)), calc((100svh - 520px) * 1.92)); --cx-pad: calc((var(--cx-w) - var(--cx-img)) / 2); }
.cx-track {
  /* neighbouring cards sit just off-screen at rest and slide in fully opaque, like pages (only their screenshots show) */
  display: flex; align-items: center; gap: calc((100cqw - var(--cx-w)) / 2 + var(--space-4)); overflow-x: auto; overscroll-behavior-x: contain; scroll-snap-type: x mandatory; scrollbar-width: none;
  padding: 0 calc((100cqw - var(--cx-w)) / 2) var(--space-2); }
.cx-track::-webkit-scrollbar { display: none; }
.cx-track:focus-visible { outline: 2px solid var(--color-text-on-image); outline-offset: -4px; border-radius: var(--radius-lg); }
@container (max-width: 767px) { .cx { --cx-margin: var(--space-3); --cx-img: calc(var(--cx-w) - 2 * var(--space-5)); } }

/* Card: the brand colour with a soft glow behind the screenshot */
.cx-card { --vis: 1; flex: 0 0 var(--cx-w); scroll-snap-align: center; position: relative; isolation: isolate; display: grid; justify-items: center; text-align: center; gap: var(--space-2);
  padding: var(--space-10) var(--cx-pad) var(--space-8); border-radius: var(--radius-lg); }
.cx-card::before { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; opacity: var(--vis);
  background: radial-gradient(70% 45% at 50% 62%, color-mix(in srgb, var(--glow) 55%, transparent) 0%, transparent 70%), var(--card);
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--color-text-on-image) 10%, transparent); } /* no drop shadow: the card rests on the page colour */
.cx-card > * { opacity: var(--vis); }
.cx-card .lp-card-logo { margin: 0 0 var(--space-2); color: var(--color-text-on-image); }
/* Heading and summary share one fixed width on every card: 30rem stacked; the full copy column side by side */
.cx-title, .cx-sub { width: min(100%, 30rem); }
.cx-title { margin: 0; font-size: var(--type-h3); line-height: var(--line-h3); font-weight: var(--weight-medium); letter-spacing: var(--tracking-h3); text-wrap: balance; }
.cx-sub { margin: 0; font-size: var(--type-body-md); line-height: var(--line-body-md); text-wrap: pretty; }
.cx-tags { display: flex; flex-wrap: wrap; justify-content: center; gap: var(--space-2); list-style: none; margin: var(--space-2) 0 0; padding: 0; }
.cx .pm-badge { background: color-mix(in srgb, var(--color-text-on-image) 16%, transparent); box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--color-text-on-image) 30%, transparent); color: var(--color-text-on-image); }
.cx-slot { width: var(--cx-img); aspect-ratio: 16 / 10; margin: var(--space-4) 0 var(--space-1); }
/* Stacked (narrow or tall windows): copy, screenshot, then the link */
.cx-copy { display: contents; }
.cx-slot { order: 1; } .cx-cta { order: 2; }

/* Wide, landscape windows (1024px+ and at least 1.3x wider than tall): the media carries the slide. Copy moves to a left column and the screenshot takes the
   rest, sized to nearly the full card height, so a wide-but-short window no longer leaves the card mostly empty.
   Neighbours peek in only slightly from the screen edges so they never cover the copy. */
@media (min-width: 1024px) and (min-aspect-ratio: 13/10) {
  /* Every card: the media (77% of the slot, centred) leaves 11.52% of the slot clear on its right; the same space is
     added on the left, so the copy sits as far from the card's left edge as the media sits from its right edge. The
     slot shrinks to pay for it, keeping the row's width. */
  .cx { --cx-text: clamp(300px, 24cqw, 400px); --cx-col-gap: var(--space-12); --cx-inset: 0.1152;
    --cx-img: min(calc((var(--cx-w) - 2 * var(--space-12) - var(--cx-text) - var(--cx-col-gap)) / (1 + var(--cx-inset))), calc((100svh - 240px) * 1.6)); }
  .cx-card { grid-template-columns: var(--cx-text) var(--cx-img); justify-content: center; align-items: center; column-gap: var(--cx-col-gap);
    padding: var(--space-10) var(--space-12) var(--space-10) calc(var(--space-12) + var(--cx-img) * var(--cx-inset)); text-align: left; }
  .cx-copy { display: grid; justify-items: start; align-content: center; gap: var(--space-2); }
  .cx-copy .cx-title, .cx-copy .cx-sub { width: 100%; }
  .cx-slot, .cx-cta { order: 0; }
  .cx-slot { margin: 0; }
  .cx-copy .cx-cta { margin-top: var(--space-4); padding-left: 0; }
  .cx-title { font-size: var(--type-h2); line-height: var(--line-h2); letter-spacing: var(--tracking-h2); }  /* one step up from h3 from 1280px wide (Serena, 2026-11-17) */
  .cx-tags { justify-content: flex-start; }
}
/* Narrow laptop windows (1024–1279px): the original h3, so the longest title still fits beside the media and every card keeps the same height */
@media (min-width: 1024px) and (max-width: 1279px) and (min-aspect-ratio: 13/10) {
  .cx-title { font-size: var(--type-h3); line-height: var(--line-h3); letter-spacing: var(--tracking-h3); }
}


/* Image layer: above the cards; each screenshot placed by transform from the scroll position. Clicking a side
   screenshot lands on the neighbouring card underneath, which brings it to the centre. */
.cx-imgs { position: absolute; inset: 0; z-index: 3; pointer-events: none; }
/* Desktop patterns (after Apple's product galleries and the carousel guidance cited in the commit): mouse drag to move,
   click a side screenshot to bring it to the centre, one eased slide for every control, and card text that trails the
   card slightly while it moves. Touch keeps native swiping. (No hover arrows: the labelled Previous/Next buttons,
   dots and arrow keys below are the accessible controls.) */
@media (pointer: fine) { .cx-track { cursor: grab; } .cx-track.is-dragging { cursor: grabbing; } .cx-track.is-dragging * { user-select: none; } }
.cx-copy > * { transform: translateX(var(--shift, 0px)); }
.cx-img { position: absolute; left: 0; top: 0; width: var(--cx-img); transform-origin: 50% 50%; will-change: transform; visibility: hidden; } /* shown by the script once placed, so unplaced screenshots never stack in the corner */ /* taps and swipes pass through to the track */
.cx-img__float { position: relative; display: block; }
/* Side screenshots are solid (nothing shows through them, so no card edge or border runs across them) and dimmed with
   a tint of the active card's colour instead of transparency. --dim is set per screenshot by the script. */
/* (The side-screenshot tint is drawn on the media itself: the tablet or the placeholder, never the whole slot) */
.cx-shot__img { position: relative; display: block; aspect-ratio: 16 / 10; border-radius: var(--radius-md); background: var(--color-text-on-image);
  box-shadow: 0 1px 2px rgb(0 0 0 / 6%), 0 var(--space-5) var(--space-10) calc(-1 * var(--space-2)) rgb(0 0 0 / 30%); }
/* The slot is only a container on every card: no fill, frame or shadow. The media sits centred and carries the
   side-screenshot tint itself, so no tinted box shows around it. */
.cx-shot__img--device { container-type: size; display: grid; place-items: center; background: none; box-shadow: none; }
.cx-shot__img--device::after { display: none; }
/* Placeholder media: the tablet's size and shape (52 x 39.55 stage units at 1.48% of the slot per unit) */
.cx-shot__ph { position: relative; display: block; width: calc(52 * 1.48cqw); aspect-ratio: 52 / 39.55; border-radius: calc(2.4 * 1.48cqw); background: var(--color-text-on-image);
  box-shadow: 0 1px 2px rgb(0 0 0 / 6%), 0 var(--space-5) var(--space-10) calc(-1 * var(--space-2)) rgb(0 0 0 / 30%), inset 0 0 0 1px rgb(255 255 255 / 12%); }
.cx-shot__ph::after, .cx-shot__img--device .ph-obj::after { content: ""; position: absolute; inset: 0; border-radius: inherit; background: var(--cx-tint); opacity: var(--dim, 0); pointer-events: none; }
.cx-shot__img::after { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; box-shadow: inset 0 0 0 1px rgb(255 255 255 / 12%), inset 0 0 var(--space-6) rgb(0 0 0 / 7%); }
/* "View case study": a white text link with an arrow on every card (44px target) */
.cx-cta { display: inline-flex; align-items: center; justify-content: center; gap: var(--space-2); min-height: var(--control-min-target, 44px); padding: 0 var(--space-3); border-radius: var(--radius-sm); color: var(--color-text-on-image); font-weight: var(--weight-medium); text-decoration: none; }
.cx-cta .pm-icon { width: 16px; height: 16px; }
.cx-cta:focus-visible { outline: 2px solid var(--color-text-on-image); outline-offset: 3px; }
@media (hover: hover) { .cx-cta:hover { text-decoration: underline; text-underline-offset: 0.2em; } .cx-cta:hover .pm-icon { transform: translateX(2px); } }
.cx-cta .pm-icon { transition: transform var(--motion-duration-base) var(--motion-ease); }
.cx-card:not(.is-active) .cx-cta { pointer-events: none; }

/* Controls: previous / dots / next (always enabled: the loop never ends) */
.cx-controls { display: flex; justify-content: center; align-items: center; gap: var(--space-3); padding-bottom: var(--space-8); }
.cx-controls .pm-btn { color: var(--color-text-on-image); background: transparent; }

@media (hover: hover) { .cx-controls .pm-btn:hover { background: color-mix(in srgb, var(--color-text-on-image) 16%, transparent); } }
.cx-controls .pm-btn:focus-visible { outline: 2px solid var(--color-text-on-image); outline-offset: 2px; }
.cx-dots { display: flex; gap: var(--space-2); list-style: none; margin: 0; padding: 0; }
.cx-dot { width: 24px; height: 24px; display: grid; place-items: center; padding: 0; border: 0; background: none; cursor: pointer; border-radius: var(--radius-sm); }
.cx-dot::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: color-mix(in srgb, var(--color-text-on-image) 45%, transparent); }
.cx-dot[aria-current="true"]::before { background: var(--color-text-on-image); }
.cx-dot:focus-visible { outline: 2px solid var(--color-text-on-image); outline-offset: 0; }
@media (pointer: coarse) { .cx-dot { width: 44px; height: 44px; } }

/* Motion: background cross-fade. The front screenshot is static. Scroll-linked placement is not an animation, so it
   stays with reduced motion; smooth scrolling does not. */
@media (prefers-reduced-motion: no-preference) {
  .cx-bg > span { transition: opacity calc(var(--motion-duration-base) * 2.5) var(--motion-ease); }
}

/* Below the hero: About + Experience, reusing the section and timeline styles from landing.html */
/* 60px between the work section and About */
.cx-main { max-width: var(--content-max-width); margin: 0 auto; padding: 60px var(--space-4) var(--space-16); container-type: inline-size; }
@container (min-width: 768px) { .cx-main { padding-inline: var(--space-10); } }
.cx-foot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: var(--space-3); margin-top: var(--space-16); padding-top: var(--space-4); border-top: 1px solid var(--color-border-subtle); }
.cx-foot ul { display: flex; gap: var(--space-4); list-style: none; margin: 0; padding: 0; }
"""

SCRIPT = r"""
  // ID card holder: a click takes the card out and lays it over the holder; another click tucks it back
  document.querySelectorAll('[data-wallet]').forEach(function (w) {
    var b = w.querySelector('[data-wallet-hit]');
    b.addEventListener('click', function () {
      var out = !w.classList.contains('is-out');
      w.classList.toggle('is-out', out); w.classList.toggle('is-in', !out);
      b.setAttribute('aria-expanded', String(out)); b.setAttribute('aria-label', out ? 'Put Serena’s ID card back' : 'Take out Serena’s ID card');
    });
  });

(function () {
  var root = document.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Theme toggle
  var themeBtn = document.getElementById('cx-theme');
  function isDark() { var t = root.getAttribute('data-theme'); return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }
  function sync() { themeBtn.setAttribute('aria-pressed', String(isDark())); }
  themeBtn.addEventListener('click', function () { var t = isDark() ? 'light' : 'dark'; root.setAttribute('data-theme', t); try { localStorage.setItem('pm-theme', t); } catch (e) {} sync(); }); sync();
  // Mobile menu
  var nav = document.querySelector('.cx-nav'), menu = nav.querySelector('.pm-topnav__menu');
  menu.addEventListener('click', function () { var open = nav.getAttribute('data-open') !== 'true'; nav.setAttribute('data-open', String(open)); menu.setAttribute('aria-expanded', String(open)); });

  // Carousel, infinite: three copies of the cards; the track always settles on the middle copy, so there is always a
  // neighbour on each side. Every frame, each screenshot is placed from the exact scroll position.
  var hero = document.getElementById('work'), track = hero.querySelector('.cx-track');
  var cards = [].slice.call(track.querySelectorAll('.cx-card')), n = cards.length / 3;
  var imgs = [].slice.call(hero.querySelectorAll('.cx-img'));
  var bgs = [].slice.call(hero.querySelectorAll('.cx-bg > span')), dots = [].slice.call(hero.querySelectorAll('.cx-dot'));
  var live = document.getElementById('cx-live'), pos = -1, settle, sideRects = null;
  var SIDE = 0.48;            // neighbour scale (48% of the main screenshot)
  function centre(k) { var c = cards[k]; return c.offsetLeft - (track.clientWidth - c.offsetWidth) / 2; }
  function stride() { return cards[1].offsetLeft - cards[0].offsetLeft; }
  function progress() { return (track.scrollLeft - centre(0)) / stride(); } // fractional index of the card at the centre
  function mark(k) {
    if (k === pos) return; pos = k; var i = k % n;
    cards.forEach(function (c, j) { c.classList.toggle('is-active', j === k); });
    // Only the centre card's link is in the tab order; off-screen cards' links are skipped
    cards.forEach(function (c, j) { var l = c.querySelector('.cx-cta'); if (j % n === k % n && j >= n && j < 2 * n) l.removeAttribute('tabindex'); else l.setAttribute('tabindex', '-1'); });
    imgs.forEach(function (m, j) { m.setAttribute('data-active', String(j === k)); });
    bgs.forEach(function (b, j) { b.classList.toggle('is-active', j === i); });
    hero.style.setProperty('--cx-tint', getComputedStyle(cards[n + i]).getPropertyValue('--card'));
    dots.forEach(function (d, j) { d.setAttribute('aria-current', String(j === i)); });
    var label = cards[n + i].getAttribute('aria-label'); if (live.textContent !== label) live.textContent = label;
    if (typeof IDS !== 'undefined' && (location.hash === '' || /^#work-/.test(location.hash)) && location.hash !== '#work-' + IDS[i]) history.replaceState(history.state, '', '#work-' + IDS[i]);
  }
  function layout() {
    var p = progress(), hr = hero.getBoundingClientRect(), slot = cards[Math.max(0, Math.min(cards.length - 1, Math.round(p)))].querySelector('.cx-slot').getBoundingClientRect();
    // Each card's own slot (Procense's is narrower and sits further right): blend the two nearest cards' slot centre and
    // size by the scroll position, so the screenshot always lands in its own card's slot with no jump mid-swipe.
    function geo(k) { var sl = cards[Math.max(0, Math.min(cards.length - 1, k))].querySelector('.cx-slot'); return { x: sl.offsetLeft + sl.offsetWidth / 2, w: sl.offsetWidth, h: sl.offsetHeight }; }
    var k0 = Math.floor(p), f = p - k0, g0 = geo(k0), g1 = geo(k0 + 1);
    var w = g0.w + (g1.w - g0.w) * f, h = g0.h + (g1.h - g0.h) * f, cy = slot.top - hr.top + slot.height / 2, sw = w * SIDE, sh = h * SIDE;
    // Resting geometry: where the active screenshot sits (centre of its slot with the card at rest) and where each
    // neighbour rests. Stacked: flush with the screen edges. Wide: peeking in from the edges (24px into the card's margin).
    var cardW = cards[0].offsetWidth, margin = (hr.width - cardW) / 2;
    var cx = margin + g0.x + (g1.x - g0.x) * f, wide = matchMedia('(min-width: 1024px) and (min-aspect-ratio: 13/10)').matches;
    var leftC = wide ? margin + 24 - sw / 2 : sw / 2, rightC = wide ? hr.width - margin - 24 + sw / 2 : hr.width - sw / 2;
    imgs.forEach(function (m, j) {
      var d = j - p, ad = Math.abs(d);
      if (ad > 2.5) { m.style.visibility = 'hidden'; return; }
      var t = Math.min(ad, 1), sc = 1 - (1 - SIDE) * t;
      // neighbours rest at half opacity and fade up as they come to the centre; further ones fade out
      // neighbours rest dimmed (a 50% tint of the card colour) and brighten as they come to the centre; further ones fade out
      var x = d < 0 ? cx + d * (cx - leftC) : cx + d * (rightC - cx), dim = Math.min(ad, 1) * 0.5, op = ad <= 1 ? 1 : Math.max(0, 1 - (ad - 1) * 3);
      m.style.setProperty('--dim', dim.toFixed(3));
      m.style.visibility = op > 0 ? 'visible' : 'hidden';
      m.style.opacity = op; m.style.zIndex = String(100 - Math.round(ad * 10));
      m.style.width = w + 'px';  // the blended slot width (cards' slots can differ: Procense's is narrower)
      m.style.transform = 'translate(' + (x - w / 2) + 'px,' + (cy - h / 2) + 'px) scale(' + sc + ')';
    });
    // Card text trails the card a little while it moves (parallax), and is still at rest
    cards.forEach(function (c, j) { var d = j - p; c.style.setProperty('--shift', (Math.abs(d) < 1.5 ? (-d * 56).toFixed(1) : 0) + 'px'); });
    // Remember where the resting neighbours are, so a click on one can bring it to the centre
    sideRects = [[Math.max(0, leftC - sw / 2), cy - sh / 2, leftC + sw / 2, cy + sh / 2], [rightC - sw / 2, cy - sh / 2, Math.min(hr.width, rightC + sw / 2), cy + sh / 2]];
    mark(Math.round(p));
  }
  function recentre() { // jump, without animation, from a copy at either end to the same card in the middle copy
    var k = Math.round(progress()); if (k < n || k >= 2 * n) { track.style.scrollSnapType = 'none'; track.scrollLeft = centre(n + (k % n)); track.style.scrollSnapType = ''; layout(); }
  }
  var ticking = false;
  track.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; layout(); }); }
    clearTimeout(settle); if (!anim && !drag) settle = setTimeout(recentre, 160);
  }, { passive: true });
  if ('onscrollend' in window) track.addEventListener('scrollend', function () { if (anim || drag) return; clearTimeout(settle); recentre(); });
  // One eased slide for every control (arrows, dots, keys, side-screenshot clicks, drag release): easeOutQuint over 650ms, the same in
  // every browser, instead of the browser's own smooth scrolling. Instant with reduced motion.
  var anim = null;
  function animateTo(left) {
    if (anim) cancelAnimationFrame(anim.raf);
    if (reduce) { track.scrollLeft = left; layout(); recentre(); return; }
    var from = track.scrollLeft, dist = left - from, t0 = performance.now(), dur = 650;
    track.style.scrollSnapType = 'none';
    anim = { raf: 0 };
    (function step(now) {
      var t = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - t, 5);
      track.scrollLeft = from + dist * e;
      if (t < 1) anim.raf = requestAnimationFrame(step);
      else { anim = null; track.style.scrollSnapType = ''; recentre(); }
    })(t0);
  }
  function go(k) { animateTo(centre(k)); }
  hero.querySelectorAll('[data-cx="prev"]').forEach(function (b) { b.addEventListener('click', function () { go(pos - 1); }); });
  hero.querySelectorAll('[data-cx="next"]').forEach(function (b) { b.addEventListener('click', function () { go(pos + 1); }); });
  dots.forEach(function (d, i) { d.addEventListener('click', function () { go(n + i); }); });
  track.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); go(pos + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(pos - 1); } });
  cards.forEach(function (c, j) { c.addEventListener('click', function (e) { if (dragged) { e.preventDefault(); return; } if (j !== pos && !e.target.closest('.cx-cta')) go(j); }); });
  // Mouse drag: the card follows the pointer; on release it settles on the nearest card, or moves one card if the drag
  // was a quick flick or went past 15% of a card. Touch and trackpads keep native scrolling.
  var drag = null, dragged = false;
  track.addEventListener('pointerdown', function (e) {
    if (e.pointerType !== 'mouse' || e.button !== 0 || e.target.closest('a, button')) return;
    if (anim) { cancelAnimationFrame(anim.raf); anim = null; }
    drag = { x: e.clientX, left: track.scrollLeft, t: performance.now(), v: 0, lx: e.clientX, lt: performance.now() }; dragged = false;
    track.style.scrollSnapType = 'none'; track.setPointerCapture(e.pointerId);
  });
  track.addEventListener('pointermove', function (e) {
    if (!drag) return;
    var dx = e.clientX - drag.x, now = performance.now();
    if (Math.abs(dx) > 4) { dragged = true; track.classList.add('is-dragging'); }
    drag.v = (e.clientX - drag.lx) / Math.max(1, now - drag.lt); drag.lx = e.clientX; drag.lt = now;
    track.scrollLeft = drag.left - dx;
  });
  function endDrag(e) {
    if (!drag) return;
    var start = Math.round((drag.left - centre(0)) / stride()), p = progress(), k = Math.round(p);
    if (dragged && k === start) { if (drag.v < -0.5 || p - start > 0.15) k = start + 1; else if (drag.v > 0.5 || start - p > 0.15) k = start - 1; }
    drag = null; track.classList.remove('is-dragging'); go(k);
    setTimeout(function () { dragged = false; }, 0);
  }
  track.addEventListener('pointerup', endDrag); track.addEventListener('pointercancel', endDrag);
  track.addEventListener('lostpointercapture', endDrag);  // never leave a drag (and its click-blocking) stuck on
  // Mouse shortcut: clicking a side screenshot brings that project to the centre (keyboard users have the buttons and keys)
  hero.addEventListener('click', function (e) {
    if (dragged || !sideRects || e.target.closest('a, button')) return;
    var hr = hero.getBoundingClientRect(), x = e.clientX - hr.left, y = e.clientY - hr.top;
    sideRects.forEach(function (r, i) { if (x >= r[0] && x <= r[2] && y >= r[1] && y <= r[3]) go(pos + (i ? 1 : -1)); });
  });
  // Start on the first project in the middle copy
  // A case study's "All work" link (and Back) return to its own card: the address names the card (#work-<id>)
  var IDS = __IDS__;
  var m0 = /^#work-([a-z]+)$/.exec(location.hash), first = m0 ? Math.max(0, IDS.indexOf(m0[1])) : 0;
  track.style.scrollSnapType = 'none'; track.scrollLeft = centre(n + first); track.style.scrollSnapType = ''; layout();
  if (m0) window.scrollTo(0, 0);
  addEventListener('resize', function () { track.scrollLeft = centre(pos); layout(); });
  if (document.fonts) document.fonts.ready.then(layout);

  // Timeline: same reveal as landing.html, replayed each time it comes into view
  var tl = document.querySelector('.lp-tl');
  if (tl && 'IntersectionObserver' in window && !reduce) {
    root.classList.add('lp-anim');
    new IntersectionObserver(function (es) { es.forEach(function (e) {
      if (e.intersectionRatio >= 0.35) tl.classList.add('is-in'); else if (!e.isIntersecting) tl.classList.remove('is-in');
    }); }, { threshold: [0, 0.35] }).observe(tl);
  }
  // Links to pages that aren't built yet stay put
  document.querySelectorAll('[data-soon]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); }); });
})();
"""
import json
SCRIPT = SCRIPT.replace('__IDS__', json.dumps([q[0] for q in PROJECTS]))

n = len(PROJECTS)
bgs = ''.join(f'<span class="{"is-active" if i == 0 else ""}" style="--page:{HERO[p[0]]["page"]}"></span>' for i, p in enumerate(PROJECTS))
dots = ''.join(f'<li><button type="button" class="cx-dot" aria-label="Show {p[1]}" aria-current="{"true" if i == 0 else "false"}"></button></li>' for i, p in enumerate(PROJECTS))
shots = ''.join(shot(j) for j in range(3 * n))
cards = (''.join(card(i, p, clone=True) for i, p in enumerate(PROJECTS)) + ''.join(card(i, p) for i, p in enumerate(PROJECTS))
         + ''.join(card(i, p, clone=True) for i, p in enumerate(PROJECTS)))
roles = ''.join(L.tl_item(len(L.ROLES) - 1 - j, len(L.ROLES), *r) for j, r in enumerate(L.ROLES))
# ID card in a leather card holder (Serena, 2026-12-01): a horizontal ID peeks out of the holder's pocket; a click takes it
# out and lays it over the holder, another click tucks it back. The card shows her portrait, name and role, and a row of
# marks (logos; text badges until a logo file exists). The leather is illustration (literal colours); the card is the system's.
def _mark(m):
    kind = m[0]
    if kind == 'inline':
        svg = open(os.path.join(L.REPO, 'landing', 'logos', m[1] + '.svg')).read().strip()
        return svg.replace('<svg ', f'<svg class="lp-id__logo" role="img" aria-label="{m[2]}" focusable="false" ', 1)
    if kind == 'img':
        return f'<img class="lp-id__logo" src="{m[1]}" alt="{m[2]}" loading="lazy" decoding="async">'
    return f'<span class="lp-id__beli">{_l("croissant")}<span><span class="pm-sr">Beli: </span>{m[1]}</span></span>'
# Her name, embroidered (gold satin thread): see the CSS note
EMB_NAME = ('<svg class="lp-wallet__name" viewBox="0 0 320 72" aria-hidden="true" focusable="false"><defs>'
            '<linearGradient id="emb-gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7E4A8"/><stop offset=".45" stop-color="#D8B465"/><stop offset="1" stop-color="#9C762F"/></linearGradient>'
            '<pattern id="emb-satin" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(58)"><rect width="1" height="2.6" fill="#FFF6D6" fill-opacity=".55"/><rect x="1.3" width=".6" height="2.6" fill="#6E5220" fill-opacity=".35"/></pattern>'
            '<filter id="emb-raise" x="-10%" y="-30%" width="120%" height="160%"><feDropShadow dx="0" dy="1.4" stdDeviation=".7" flood-color="#06123A" flood-opacity=".75"/><feDropShadow dx="0" dy="-.5" stdDeviation=".3" flood-color="#FFF3C8" flood-opacity=".35"/></filter>'
            '</defs><g font-family="Pinyon Script, Snell Roundhand, cursive" font-size="48" text-anchor="middle">'
            '<text x="160" y="50" fill="url(#emb-gold)" stroke="url(#emb-gold)" stroke-width="1.6" stroke-linejoin="round" filter="url(#emb-raise)">Serena Daswani</text>'
            '<text x="160" y="50" fill="url(#emb-satin)">Serena Daswani</text>'
            '<text x="160" y="50" fill="none" stroke="#5E4416" stroke-opacity=".45" stroke-width=".5" stroke-dasharray="1.4 1">Serena Daswani</text>'
            '</g></svg>')
IDCARD = ('<div class="lp-wallet" data-wallet>'
          '<span class="lp-wallet__back" aria-hidden="true"></span>'
          '<figure class="lp-id" aria-label="Serena’s ID card">'
          '<img class="lp-id__photo" src="assets/about/serena.jpg" width="480" height="600" loading="lazy" decoding="async" '
          'alt="Serena smiling in sunglasses and a black jacket, with the Brooklyn Bridge and the Manhattan skyline behind her">'
          '<figcaption class="lp-id__info"><b>Serena Daswani</b><span>Product designer</span>'
          f'<span class="lp-id__runs">Runs on</span><span class="lp-id__marks">{"".join(_mark(m) for m in L.ID_MARKS)}</span></figcaption></figure>'
          '<span class="lp-wallet__lip" aria-hidden="true"></span><span class="lp-wallet__front" aria-hidden="true"><span class="lp-wallet__slot"></span>' + EMB_NAME + '</span>'
          '<button type="button" class="lp-wallet__hit" data-wallet-hit aria-expanded="false" aria-label="Take out Serena’s ID card"></button>'
          '<p class="lp-wallet__hint" aria-hidden="true">Tap the card</p></div>')
HOW = ''.join(f'<li><span class="lp-how__ic" aria-hidden="true">{_l(ic)}</span><span class="lp-how__t">{t}</span></li>' for ic, t in L.WORK)
OPEN = ('<div class="lp-open"><span class="pm-badge pm-badge--success lp-open__badge"><span class="lp-open__dot" aria-hidden="true"></span>Open to product design roles</span>'
        '<div class="lp-open__links">'
        f'<a class="pm-btn pm-btn--secondary pm-btn--sm" href="https://www.linkedin.com/in/serena-daswani" target="_blank" rel="noopener">LinkedIn{I["ext"]}<span class="pm-sr"> (opens in a new tab)</span></a>'
        f'<a class="pm-btn pm-btn--secondary pm-btn--sm" href="resume/Serena-Daswani-Resume.pdf" target="_blank" rel="noopener">Résumé{I["ext"]}<span class="pm-sr"> (PDF, opens in a new tab)</span></a>'
        '</div></div>')
socials = ''.join(f'<li><a class="pm-link pm-link--subtle" href="{h}" target="_blank" rel="noopener">{l}<span class="pm-sr"> (opens in a new tab)</span></a></li>' for l, h in L.SOCIAL)

page = f'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>try{{var t=localStorage.getItem("pm-theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<title>Serena Daswani · Product designer</title>
<meta name="description" content="Product designer in San Francisco who turns complexity into clarity: enterprise tools for testing, QA and engineering. Case studies from Deploy (Mensio), Apple, Procense and OmniSynkAI.">
<link rel="canonical" href="https://serenadaswani.github.io/portfolio/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Serena Daswani">
<meta property="og:title" content="Serena Daswani · Product designer">
<meta property="og:description" content="Product designer in San Francisco who turns complexity into clarity: enterprise tools for testing, QA and engineering. Case studies from Deploy (Mensio), Apple, Procense and OmniSynkAI.">
<meta property="og:url" content="https://serenadaswani.github.io/portfolio/">
<meta property="og:image" content="https://serenadaswani.github.io/portfolio/assets/og/home.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&display=swap">
{PH.HEAD}<style>
/* ===== Paper × Midnight {L.VER} · tokens.css (verbatim) ===== */
{L.tokens}
/* ===== Paper × Midnight {L.VER} · components.css (verbatim) ===== */
{L.comps}
/* ===== Shared with landing.html (sections, timeline, card art) ===== */
{L.PAGE_CSS}
{CSS}
{PH.CSS}
{PH.CARD_CSS}
{OH.CSS}
{OH.CARD_CSS}
{AH.CSS}
{AH.CARD_CSS}
{MH.CSS}
{MH.CARD_CSS}
</style>

<div class="cxp lp">
<header class="pm-topnav pm-topnav--sticky cx-nav" data-open="false">
  <div class="pm-topnav__bar">
    <a class="pm-topnav__brand" href="#top">{L.NAME}</a>
    <nav class="pm-topnav__nav" id="cx-nav" aria-label="Primary"><ul class="pm-topnav__list">
      <li><a class="pm-topnav__item" href="#top">Work</a></li>
      <li><a class="pm-topnav__item" href="#about">About</a></li>
      <li><a class="pm-topnav__item" href="resume/Serena-Daswani-Resume.pdf" target="_blank" rel="noopener">Resume{I["ext"]}<span class="pm-sr"> (PDF, opens in a new tab)</span></a></li>
    </ul></nav>
    <div class="pm-topnav__actions">
      <span class="pm-tooltip-anchor">
        <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon" id="cx-theme" aria-pressed="false" aria-labelledby="cx-theme-tip">{I["moon"]}</button>
        <span role="tooltip" id="cx-theme-tip" class="pm-tooltip pm-tooltip--bottom" style="left:auto;right:0;transform:none">Dark theme</span>
      </span>
    </div>
    <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon pm-topnav__menu" aria-expanded="false" aria-controls="cx-nav" aria-label="Menu">{I["menu"]}</button>
  </div>
</header>

<section class="cx" id="work" aria-roledescription="carousel" aria-labelledby="cx-h">
  <h2 class="pm-sr" id="cx-h">Featured work</h2>
  <div class="cx-bg" aria-hidden="true">{bgs}</div>
  <div class="cx-track" tabindex="0" aria-label="Projects. Use the left and right arrow keys to move between them.">{cards}</div>
  <div class="cx-imgs" aria-hidden="true">{shots}</div>
  <div class="cx-controls">
    <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon" data-cx="prev" aria-label="Previous project">{I["prev"]}</button>
    <ul class="cx-dots">{dots}</ul>
    <button type="button" class="pm-btn pm-btn--ghost pm-btn--icon" data-cx="next" aria-label="Next project">{I["next"]}</button>
  </div>
  <p class="pm-sr" aria-live="polite" id="cx-live"></p>
</section>

<main class="cx-main">
  <section class="pm-split__section lp-sec" id="about" aria-labelledby="lp-about-h">
    <div class="lp-sec__head"><h2 class="lp-sec__h" id="lp-about-h">Hi, I’m Serena<span>Designing in San Francisco</span></h2>{IDCARD}</div>
    <div class="lp-sec__body"><div class="lp-about" style="gap:var(--space-4)">{''.join(f'<p>{x}</p>' for x in L.BIO)}{OPEN}<div class="lp-how-wrap"><h3 class="lp-how__k" id="lp-work-h">How I work</h3><ul class="lp-how" aria-labelledby="lp-work-h">{HOW}</ul></div></div></div>
    <div class="lp-sec__head lp-sec__head--sub"><h3 class="lp-sec__h lp-sec__h--sub" id="lp-exp-h">Experience<span>2022 – 2026</span></h3></div>
    <div class="lp-sec__body lp-sec__body--sub"><ol class="lp-tl" aria-labelledby="lp-exp-h">{roles}</ol></div>
    <div class="lp-sec__head lp-sec__head--sub"><h3 class="lp-sec__h lp-sec__h--sub" id="lp-edu-h">Education<span>{L.EDUCATION[2]}</span></h3></div>
    <div class="lp-sec__body lp-sec__body--sub"><p class="lp-edu"><b>{L.EDUCATION[0]}</b><span>{L.EDUCATION[1]}</span></p></div>
  </section>
  <footer class="cx-foot"><p class="pm-meta-text" style="margin:0">© 2026 {L.NAME} · Built on Paper × Midnight {L.VER}</p><ul aria-label="Elsewhere">{socials}</ul></footer>
</main>
</div>

<script>{SCRIPT}{PH.CARD_JS}{OH.CARD_JS}{AH.CARD_JS}{MH.RIG_JS}{MH.CARD_JS}</script>
'''
out = os.path.join(L.REPO, 'index.html')  # the landing is the site's root page
open(out, 'w').write(page)
print(len(page))
