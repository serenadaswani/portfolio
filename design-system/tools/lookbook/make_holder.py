"""Lookbook III (prototype): the About spread's card holder (after Every Other Thursday's cobalt pebbled-leather holder)
and Serena's ID card, built as CSS 3D like the devices.

Writes the CSS between the /*ch*/ and /*/ch*/ markers in index.html (the markup is in the About section, the script in
the page's main script). Sizes are millimetres (--mm is set from the panel's width):
  holder 100 x 76 mm, 4.5 mm corners, three leather layers: the back panel, a pocket whose lip sits 10.6 mm down and the
  front pocket (lip 21.3 mm down) carrying the gold name; each layer is a stack of slices, so the edges have real
  thickness (painted, a shade darker than the face) and a hairline seam shows between layers.
  ID card: ISO ID-1, 85.6 x 54 mm, 3.2 mm corners, in the top slot between the back panel and the first pocket, peeking
  9 mm above the holder. Hovering the panel (or the button, by click, tap or keyboard) slides it out: up out of the slot,
  then forward and down to lie over the holder, centred on it; it goes back the same way.
Rerun after changing anything here:

    python3 design-system/tools/lookbook/make_holder.py
"""
import os
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', '..', '..', 'index.html')  # the lookbook landing at the site root

W, H, R = 100.0, 76.0, 4.5
LIP_A, LIP_B = 10.6, 21.3
# layers, back to front: (top in mm, z of the back, z of the face)
BACK, POCKET, FRONT = (0, -5.0, -3.4), (LIP_A, -3.0, -1.5), (LIP_B, -1.2, 0.0)
SLICES = 4
CW, CH, CR = 85.6, 54.0, 3.2
CARD_Z, PEEK = -3.2, 9.0
OUT_X, OUT_Y, OUT_Z, OUT_S = 15.0, 22.0, 16.0, 1.12  # once out the card lies over the holder, offset to the right and turned a touch, in front and a touch larger

def svg_uri(svg):
    return 'url("data:image/svg+xml,%s")' % quote(svg, safe=" =:/',.()")


# pebbled leather, two height maps lit from the top left: the crease network between the pebbles ("turbulence" noise is
# near zero along thin lines, so those read as valleys), with a soft specular on the pebbles' crowns; and a fine grain
# (the noise is made once on a 240px tile, then tiled three across and lit, and only the middle tile is kept: the blur and
# lighting see real neighbours at every edge, so the repeat has no seams)
CREASE = svg_uri("<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240' viewBox='240 240 240 240'>"
                 "<filter id='l' filterUnits='userSpaceOnUse' x='0' y='0' width='720' height='720'>"
                 "<feTurbulence x='0' y='0' width='240' height='240' type='turbulence' baseFrequency='.055' numOctaves='2' seed='11' stitchTiles='stitch'/><feTile/>"
                 "<feColorMatrix type='matrix' values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 7 0 0 0 -.15'/><feGaussianBlur stdDeviation='1.7' result='h'/>"
                 "<feDiffuseLighting in='h' surfaceScale='1.05' lighting-color='#8C8C8C' result='d'><feDistantLight azimuth='225' elevation='52'/></feDiffuseLighting>"
                 "<feSpecularLighting in='h' surfaceScale='1.05' specularConstant='.25' specularExponent='16' lighting-color='#FFFFFF' result='s'><feDistantLight azimuth='225' elevation='52'/></feSpecularLighting>"
                 "<feComposite in='d' in2='s' operator='arithmetic' k2='1' k3='.45'/></filter><rect width='720' height='720' filter='url(#l)'/></svg>")
FINE = svg_uri("<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'><filter id='l'>"
               "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='7' stitchTiles='stitch'/>"
               "<feDiffuseLighting surfaceScale='.7' lighting-color='#858585'><feDistantLight azimuth='225' elevation='50'/></feDiffuseLighting></filter>"
               "<rect width='120' height='120' filter='url(#l)'/></svg>")


def mm(v):
    return 'calc(%.2f * var(--mm))' % v


def layer(name, top, z0, z1):
    out = []
    for i in range(SLICES):
        z = z0 + (z1 - z0) * i / (SLICES - 1)
        cls = '.ch-%s--%d' % (name, i)
        out.append('%s { top: %s; transform: translateZ(%s); }' % (cls, mm(top), mm(z)))
    return out


def css():
    o = ['/* ---- card holder + ID card (make_holder.py) ---- */']
    # the spread: a warm studio sweep, ink type instead of white, no dim
    o.append('.about .look.ch-look { color: var(--ink); background: radial-gradient(70% 60% at 50% 42%, #EDE8E0 0%, #DCD4C8 62%, #CBC2B4 100%); }')
    o.append('.about .look.ch-look::after { display: none; }')
    pass
    o.append('.dev.dev--ch { top: 50%; width: 100%; aspect-ratio: auto; translate: 0 -54%; z-index: 0; --mm: .5cqw; }')
    o.append('.ch, .ch-card, .dev.dev--ch { transform-style: preserve-3d; }')
    # a small object: the camera sits nearer than the devices' so its depth reads
    o.append('.look.d3 .dev.dev--ch { transform: translateX(-50%) perspective(1600px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); }')
    o.append('.ch { position: relative; width: %s; height: %s; margin: 0 auto; }' % (mm(W), mm(H)))
    o.append('.ch > span, .ch-card { position: absolute; pointer-events: none; }')
    # leather: slices of each layer; the last slice of a layer is its face
    o.append('.ch-l { left: 0; width: 100%%; bottom: 0; border-radius: %s; background: #163A8C; }' % mm(R))
    o.append('.ch-l--b { border-radius: %s %s %s %s; }' % (mm(1.4), mm(1.4), mm(R), mm(R)))
    for name, (top, z0, z1) in (('back', BACK), ('pk', POCKET), ('fr', FRONT)):
        o += layer(name, top, z0, z1)
    face = ('background-color: #1F4DB4; background-image: %s, %s, linear-gradient(105deg, rgb(255 255 255 / 0) calc(var(--gx, .5) * 100%% - 30%%), '
            'rgb(255 255 255 / 8%%) calc(var(--gx, .5) * 100%%), rgb(255 255 255 / 0) calc(var(--gx, .5) * 100%% + 30%%)), '
            'radial-gradient(120%% 90%% at 25%% 0%%, rgb(255 255 255 / 10%%), rgb(255 255 255 / 0) 60%%), radial-gradient(140%% 120%% at 50%% 50%%, rgb(0 0 0 / 0) 55%%, rgb(3 12 45 / 30%%) 100%%), '
            'linear-gradient(165deg, #2152BC 0%%, #183F9A 100%%); background-size: %s %s, %s %s, auto, auto, auto, auto; '
            'background-blend-mode: overlay, soft-light, normal, normal, normal, normal;' % (CREASE, FINE, mm(28), mm(28), mm(8), mm(8)))
    o.append('.ch-face { %s }' % face)
    # lips: a rolled, lit edge along the top of each pocket, and the shadow it casts on what's behind it
    o.append('.ch-face--pk, .ch-face--fr { box-shadow: inset 0 %s 0 rgb(255 255 255 / 24%%), inset 0 %s %s rgb(2 10 40 / 28%%), 0 %s %s rgb(2 10 40 / 35%%); }'
             % (mm(.35), mm(.9), mm(.6), mm(-.4), mm(1.2)))
    o.append('.ch-face--back { box-shadow: inset 0 %s 0 rgb(255 255 255 / 20%%), inset 0 0 0 %s rgb(2 10 40 / 25%%); }' % (mm(.3), mm(.15)))
    # saddle stitching, 2.3 mm in from every edge of each face (the parts under the next pocket are hidden by it): navy thread,
    # 1.35 mm stitches on a 2.3 mm pitch, each lit along its top and sunk into the leather below
    th, dash = mm(.4), 'repeating-linear-gradient(%s, #0C2462 0 ' + mm(1.35) + ', rgb(12 36 98 / 0) ' + mm(1.35) + ' ' + mm(2.3) + ')'
    hz, vt = dash % '90deg', dash % '180deg'
    o.append('.ch-face::before { content: ""; position: absolute; inset: %s; background: %s top left / 100%% %s no-repeat, %s bottom left / 100%% %s no-repeat, '
             '%s top left / %s 100%% no-repeat, %s top right / %s 100%% no-repeat; '
             'filter: drop-shadow(0 %s 0 rgb(150 180 250 / 45%%)) drop-shadow(0 %s %s rgb(2 10 40 / 50%%)); }'
             % (mm(2.3), hz, th, hz, th, vt, th, vt, th, mm(-.12), mm(.15), mm(.1)))
    # the name, gold foil pressed into the front pocket
    # the name: gold foil pressed into the leather. The outer text is only the impression (its shadows: the dark upper wall
    # and the lit lower lip of the debossing); the foil is laid over it with a metallic gradient that turns with the tilt
    o.append('.ch-name { position: absolute; left: 0; right: 0; bottom: %s; text-align: center; font: 400 %s/1.2 "Pinyon Script", "Snell Roundhand", cursive; color: transparent; '
             'text-shadow: 0 %s %s rgb(2 10 40 / 75%%), 0 %s 0 rgb(150 180 250 / 35%%); }' % (mm(10.5), mm(6.6), mm(-.16), mm(.12), mm(.16)))
    o.append('.ch-name__foil { position: absolute; inset: 0; text-shadow: none; color: transparent; -webkit-background-clip: text; background-clip: text; '
             'background-image: %s, linear-gradient(100deg, #7E5F26 0%%, #C9A75C 16%%, #F4E3AE calc(var(--gx, .5) * 100%%), #B48D40 calc(var(--gx, .5) * 100%% + 22%%), #E6CD8A 88%%, #8A6A2D 100%%); '
             'background-size: %s %s, auto; background-blend-mode: overlay, normal; }' % (FINE, mm(4), mm(4)))
    # ground shadow, cast back onto the sweep and sliding away from the tilt
    o.append('.ch-shadow { left: 4%%; right: 4%%; top: 18%%; bottom: -6%%; border-radius: %s; background: rgb(40 28 12 / 42%%); filter: blur(%s); '
             'transform: translateZ(%s) translate(calc(var(--tx, 0) * -14%%), calc(var(--ty, 0) * -10%% + 7%%)); }' % (mm(10), mm(5), mm(-22)))
    # the ID card
    o.append('.ch-card { left: %s; top: %s; width: %s; height: %s; border-radius: %s; transform: translateZ(%s); background: #F7F4EE; color: var(--ink); overflow: hidden; '
             'box-shadow: inset 0 0 0 %s rgb(0 0 0 / 8%%), 0 %s %s rgb(0 0 0 / 18%%); font-family: var(--text); }'
             % (mm((W - CW) / 2), mm(-PEEK), mm(CW), mm(CH), mm(CR), mm(CARD_Z), mm(.15), mm(.6), mm(1.4)))
    o.append('.ch-card::after { content: ""; position: absolute; inset: 0; pointer-events: none; '
             'background: linear-gradient(115deg, rgb(255 255 255 / 0) calc(var(--gx, .5) * 100%% - 25%%), rgb(255 255 255 / 45%%) calc(var(--gx, .5) * 100%%), rgb(190 220 255 / 0) calc(var(--gx, .5) * 100%% + 25%%)); mix-blend-mode: soft-light; }')
    o.append('.ch-card__photo { position: absolute; left: %s; top: %s; width: %s; height: %s; border-radius: %s; object-fit: cover; object-position: 50%% 20%%; }'
             % (mm(5), mm(5), mm(25), mm(31.25), mm(1.2)))
    o.append('.ch-card__k { position: absolute; left: %s; top: %s; font-size: %s; letter-spacing: .16em; text-transform: uppercase; color: var(--ink-2); }' % (mm(35), mm(6), mm(2.5)))
    o.append('.ch-card__name { position: absolute; left: %s; top: %s; margin: 0; font: 400 %s/.92 var(--serif); letter-spacing: -.01em; }' % (mm(35), mm(11), mm(9.6)))
    o.append('.ch-card__meta { position: absolute; left: %s; top: %s; font-size: %s; color: var(--ink-2); line-height: 1.35; }' % (mm(35), mm(30), mm(2.7)))
    o.append('.ch-card__foot { position: absolute; left: %s; right: %s; top: %s; padding-top: %s; border-top: %s solid #D9D3C7; display: flex; align-items: center; justify-content: space-between; '
             'font-size: %s; letter-spacing: .16em; text-transform: uppercase; color: var(--ink-3); }' % (mm(5), mm(5), mm(41), mm(2.4), mm(.2), mm(2.3)))
    o.append('.ch-card__dot { width: %s; height: %s; border-radius: 50%%; background: #2FB36E; display: inline-block; margin-right: %s; vertical-align: middle; }' % (mm(1.3), mm(1.3), mm(1.2)))
    # out and back: up out of the slot, then forward over the holder (and the reverse)
    rest = 'translate3d(0, 0, %s)' % mm(CARD_Z)
    up = 'translate3d(0, %s, %s)' % (mm(-(CH - PEEK) + 4), mm(CARD_Z))
    fwd = 'translate3d(0, %s, %s)' % (mm(-(CH - PEEK) + 4), mm(OUT_Z))
    out = 'translate3d(%s, %s, %s) rotateZ(2.5deg) scale(%s)' % (mm(OUT_X), mm(OUT_Y), mm(OUT_Z), OUT_S)
    o.append('.ch.is-out .ch-card { transform: %s; box-shadow: inset 0 0 0 %s rgb(0 0 0 / 8%%), 0 %s %s rgb(2 10 40 / 30%%), 0 %s %s rgb(2 10 40 / 22%%); }' % (out, mm(.15), mm(1.5), mm(2.5), mm(6), mm(9)))
    o.append('@media (prefers-reduced-motion: no-preference) {')
    o.append('  .ch.is-out .ch-card { animation: ch-out 1.2s cubic-bezier(.45,0,.25,1) both; }')
    o.append('  .ch.is-in .ch-card { animation: ch-in 1.1s cubic-bezier(.45,0,.25,1) both; }')
    o.append('  @keyframes ch-out { 0%% { transform: %s; } 42%% { transform: %s; } 62%% { transform: %s; } 100%% { transform: %s; } }' % (rest, up, fwd, out))
    o.append('  @keyframes ch-in { 0%% { transform: %s; } 38%% { transform: %s; } 58%% { transform: %s; } 100%% { transform: %s; } }' % (out, fwd, up, rest))
    o.append('}')
    # the control: the whole holder (and the card above it) is one button
    o.append('.ch-btn { position: absolute; left: 50%%; bottom: %s; width: %s; height: %s; translate: -50%% 0; border: 0; padding: 0; background: none; cursor: pointer; border-radius: %s; }'
             % (mm(-4), mm(W + 10), mm(H + 48), mm(R)))
    o.append('.ch-btn:focus-visible { outline: 2px solid var(--ink); outline-offset: 6px; }')
    # phones: the holder sits in the flow above the words, with room for the card to come out
    o.append('@media (max-width: 860px) { .dev.dev--ch { position: relative; top: auto; translate: none; --mm: .62cqw; padding-top: calc(42 * var(--mm)); } .about .look.ch-look { padding-bottom: 56px; }'
             ' }')
    return '\n'.join(o)


def main():
    s = open(PAGE, encoding='utf-8').read()
    a, b = s.index('/*ch*/'), s.index('/*/ch*/')
    s = s[:a] + '/*ch*/\n' + css() + '\n' + s[b:]
    open(PAGE, 'w', encoding='utf-8').write(s)
    print('ok: card holder CSS')


main()
