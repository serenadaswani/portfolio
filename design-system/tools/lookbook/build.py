"""The lookbook (the site's landing, index.html at the root): put the device animations into the four project panels.

Pulls card(), CSS and JS straight from the landing's own hero builders (the same code landing_carousel.py uses),
so the landing always shows the real animations. Rerun after changing a hero builder:

    python3 design-system/tools/lookbook/build.py

It rewrites only what sits between the <!--anim:...--> / /*anim*/ markers in the root index.html (hand-authored otherwise).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
SRC = os.path.join(ROOT, 'design-system', 'tools', 'previews', 'src')
sys.path.insert(0, SRC)
import procense_hero as PH, omnisynkai_hero as OH, apple_public_hero as AH, mensio_hero as MH  # noqa: E402

R = ''  # the landing is the site root
ART = {
    'mensio': MH.card(R + 'mensio/assets/screens/'),
    'apple': AH.card(uid='lb'),
    'omni': OH.card(R + 'omnisynkai/assets/hero', uid='lb'),
    'procense': PH.card(R + 'procense/assets/screens'),
}

# The design-system tokens the hero CSS reads (values from design-system/css/tokens.css)
TOKENS = """.dev { --mist: #E2E7EE; --silver: #C5CDD8; --steel: #A4B0C0; --white: #FFFFFF; --space-3: 12px; --radius-lg: 12px;
  --weight-medium: 500; --font-sans: "Instrument Sans", sans-serif; }
/* the landing's media slot: 16:10, the device centred and sized from the slot's width (1.48cqw a unit) */
.dev .cx-img { display: block; }
.dev .cx-shot__img--device { position: relative; display: grid; place-items: center; aspect-ratio: 16 / 10; container-type: size; }"""
# Prototype only: the realistic MacBook / iPad finish laid over the landing's devices. Geometry, screens and animation are
# untouched; only the frame's surfaces change. The three laptops (od = OmniSynkAI, aq = Apple, md = Mensio) share one frame.
LAP = ['od', 'aq', 'md']
def each(tpl):
    return ', '.join(tpl.format(p=p) for p in LAP)
REAL = f"""
/* ---- MacBook: brushed-aluminium edge around black glass, notch with a lens, glare, hinge, curved silver base ---- */
{each('.dev .{p}-lid')} {{ background: #050506; box-shadow: inset 0 0 0 calc(.1 * var(--u)) #1C1D20, inset 0 calc(.14 * var(--u)) calc(.16 * var(--u)) rgb(255 255 255 / 6%); }}
{each('.dev .{p}-lid::before')} {{ content: ""; position: absolute; inset: calc(-.3 * var(--u)); z-index: -1; border-radius: calc(2.05 * var(--u)) calc(2.05 * var(--u)) calc(.5 * var(--u)) calc(.5 * var(--u));
  background: linear-gradient(180deg, #F2F3F5 0%, #C9CCD1 6%, #A9ADB3 50%, #8D9197 100%);
  box-shadow: 0 calc(2 * var(--u)) calc(4.4 * var(--u)) calc(-1.3 * var(--u)) rgb(0 0 0 / 55%), 0 calc(.5 * var(--u)) calc(1 * var(--u)) calc(-.3 * var(--u)) rgb(0 0 0 / 35%); }}
{each('.dev .{p}-lid::after')} {{ content: ""; position: absolute; inset: 0; z-index: 4; opacity: 1; border-radius: inherit; pointer-events: none;
  background: linear-gradient(116deg, rgb(255 255 255 / 12%) 0%, rgb(255 255 255 / 4%) 22%, rgb(255 255 255 / 0) 38%, rgb(255 255 255 / 0) 70%, rgb(255 255 255 / 3%) 100%);
  background-size: 220% 100%; background-position: calc(var(--gx, .5) * 100%) 0; }}
{each('.dev .{p}-cam-dot')} {{ top: 0; z-index: 3; width: calc(5.6 * var(--u)); height: calc(1.32 * var(--u)); aspect-ratio: auto; border-radius: 0 0 calc(.55 * var(--u)) calc(.55 * var(--u)); background: #050506; }}
{each('.dev .{p}-cam-dot::after')} {{ content: ""; position: absolute; left: 50%; top: 40%; width: calc(.36 * var(--u)); aspect-ratio: 1; transform: translate(-50%, -50%); border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #3B4A66 0 18%, #10131A 40%, #050608 70%); box-shadow: 0 0 0 calc(.05 * var(--u)) #17191E; }}
{each('.dev .{p}-base')} {{ left: calc(-.6 * var(--u)); width: calc(100% + 1.2 * var(--u)); height: calc(1.5 * var(--u));
  border-radius: calc(.2 * var(--u)) calc(.2 * var(--u)) calc(2.4 * var(--u)) calc(2.4 * var(--u)) / calc(.2 * var(--u)) calc(.2 * var(--u)) calc(1.35 * var(--u)) calc(1.35 * var(--u));
  background: linear-gradient(180deg, #FBFBFC 0%, #E3E5E8 9%, #CDD0D4 30%, #B5B8BD 62%, #8A8D93 100%);
  box-shadow: inset 0 calc(.06 * var(--u)) 0 #fff, inset 0 calc(-.15 * var(--u)) calc(.2 * var(--u)) rgb(0 0 0 / 22%), inset calc(.35 * var(--u)) 0 calc(.5 * var(--u)) calc(-.25 * var(--u)) rgb(0 0 0 / 18%), inset calc(-.35 * var(--u)) 0 calc(.5 * var(--u)) calc(-.25 * var(--u)) rgb(0 0 0 / 18%),
    0 calc(1.2 * var(--u)) calc(1.6 * var(--u)) calc(-.6 * var(--u)) rgb(0 0 0 / 50%); }}
{each('.dev .{p}-base::before')} {{ width: calc(8.4 * var(--u)); height: calc(.6 * var(--u)); border-radius: 0 0 50% 50% / 0 0 100% 100%;
  background: linear-gradient(180deg, #9EA2A8, #C8CBD0 70%, #DADCDF); box-shadow: inset 0 calc(.13 * var(--u)) calc(.18 * var(--u)) rgb(0 0 0 / 28%); }}
{each('.dev .{p}-base::after')} {{ content: ""; position: absolute; left: 50%; top: calc(-.4 * var(--u)); width: calc(46 * var(--u)); height: calc(.42 * var(--u)); z-index: -1; opacity: 1;
  transform: translateX(-50%); border-radius: 0 0 calc(.3 * var(--u)) calc(.3 * var(--u)); background: linear-gradient(180deg, #1A1B1E, #2E3034 45%, #0E0F11); }}

/* (the lookbook shows Procense as a Surface Pro: make_surface.py overrides these iPad rules) */
/* ---- iPad (Procense), front view: an iPad-sized black bezel (the frame layer grows outward, so the screen and the
   morph that lands on it are untouched), corners concentric with the screen, a thin chamfered aluminium rim, the
   front camera centred in the top bezel, and a faint glare on the glass ---- */
.dev .ph-bezel {{ inset: calc(-1.25 * var(--u)); border: calc(.2 * var(--u)) solid transparent; border-radius: calc(3.55 * var(--u));
  /* the rim is the frame's own border (aluminium, lit from the top left) and the glass its padding box: the frame animates
     (scale + fade), which makes it its own layer, so a layer behind it would paint over the glass */
  background: linear-gradient(#070708, #070708) padding-box, linear-gradient(150deg, #F1F2F4 0%, #A7ABB1 22%, #D9DCE0 48%, #8E9298 78%, #C4C7CC 100%) border-box;
  box-shadow: inset 0 0 0 calc(.07 * var(--u)) #2A2C30, inset 0 calc(.12 * var(--u)) calc(.1 * var(--u)) rgb(255 255 255 / 7%), 0 0 0 calc(.04 * var(--u)) rgb(0 0 0 / 35%),
    0 calc(2.2 * var(--u)) calc(4.6 * var(--u)) calc(-1.4 * var(--u)) rgb(0 0 0 / 60%), 0 calc(.6 * var(--u)) calc(1 * var(--u)) calc(-.35 * var(--u)) rgb(0 0 0 / 35%); }}
.dev .ph-bezel::after {{ content: ""; position: absolute; left: 50%; top: calc(.62 * var(--u)); width: calc(.4 * var(--u)); aspect-ratio: 1; transform: translateX(-50%); border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #3B4A66 0 18%, #10131A 40%, #050608 70%); box-shadow: 0 0 0 calc(.05 * var(--u)) #16181C; }}
.dev .ph-screen {{ border-radius: calc(1.25 * var(--u)); }}
.dev .ph-screen::after {{ content: ""; position: absolute; inset: 0; z-index: 60; pointer-events: none; border-radius: inherit;
  background: linear-gradient(116deg, rgb(255 255 255 / 9%) 0%, rgb(255 255 255 / 3%) 22%, rgb(255 255 255 / 0) 38%, rgb(255 255 255 / 0) 70%, rgb(255 255 255 / 2.5%) 100%);
  background-size: 220% 100%; background-position: calc(var(--gx, .5) * 100%) 0; }}
"""
CSS = '\n'.join([TOKENS, PH.CSS, PH.CARD_CSS, OH.CSS, OH.CARD_CSS, AH.CSS, AH.CARD_CSS, MH.CSS, MH.CARD_CSS, REAL])
JS = PH.CARD_JS + OH.CARD_JS + AH.CARD_JS + MH.RIG_JS + MH.CARD_JS

p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
for pid, art in ART.items():
    s, n = re.subn(r'(<!--anim:%s-->).*?(<!--/anim-->)' % pid,
                   lambda m: m.group(1) + '<div class="cx-img" data-active="false"><span class="cx-shot__img cx-shot__img--device">'
                   + art + '</span></div>' + m.group(2), s, flags=re.S)
    assert n == 1, pid
s, n = re.subn(r'(/\*anim-css\*/).*?(/\*/anim-css\*/)', lambda m: m.group(1) + '\n' + CSS + '\n' + m.group(2), s, flags=re.S); assert n == 1
s, n = re.subn(r'(/\*anim-js\*/).*?(/\*/anim-js\*/)', lambda m: m.group(1) + '\n' + JS + '\n' + m.group(2), s, flags=re.S); assert n == 1
s, n = re.subn(r'(<!--anim-head-->).*?(<!--/anim-head-->)', lambda m: m.group(1) + PH.HEAD + m.group(2), s, flags=re.S); assert n == 1
open(p, 'w', encoding='utf-8').write(s)
print('ok: index.html (lookbook animations)')
