"""Lookbook III (prototype): the Procense tablet as a Microsoft Surface Pro (13", 11th Edition, 2024), front view, with
CSS 3D depth for the tilt.

Writes the CSS between the /*sp*/ and /*/sp*/ markers in index.html. Sizes are millimetres from Microsoft's published
specs (body 287 x 208.7 x 9.3 mm; 13" 3:2 display, 2880 x 1920 at 267 ppi = 274.0 x 182.7 mm), scaled from the screen:
the hero's screen is 49.8u wide, so 1 mm = 0.18175u. The hero's screen art is 4:3; on the 3:2 display it fills the width
and its bottom 4.15u is cropped (the action bar, which sits below the cut), and the crop only arrives with the bezel, so
the paper form keeps its full sheet while it plays. The device is moved down by half the crop so it stays centred.
The page script adds the depth layers (.sp-slice, .d3-shadow) only where the tilt runs. Rerun after changing anything:

    python3 design-system/tools/lookbook/make_surface.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', '..', '..', 'index.html')  # the lookbook landing at the site root

SCR_MM = (274.0, 182.7)            # display, active area
BODY_MM = (287.0, 208.7, 9.3)      # width, height, thickness
R_BODY_MM, R_SCR_MM = 8.5, 3.0     # corner radii (body; display glass cut-out)
SLICES = 9                         # layers that build the aluminium edge (rounded corners included)

# the hero's geometry, in u (procense_hero.py): .ph-obj = 52 x 39.55, screen inset 1.1u -> 49.8 x 37.35 (4:3)
OBJ_H, INSET, SCR_W, SCR_H = 39.55, 1.1, 49.8, 37.35
K = SCR_W / SCR_MM[0]              # u per mm
VIS_H = SCR_W * 2 / 3              # the 3:2 display's height
CROP = SCR_H - VIS_H               # cut from the bottom of the 4:3 art
BW, BH, T = BODY_MM[0] * K, BODY_MM[1] * K, BODY_MM[2] * K
SIDE = (BW - SCR_W) / 2            # bezel, short edges
LONG = (BH - VIS_H) / 2            # bezel, long edges (camera side)
LEFT, TOP = INSET - SIDE, INSET - LONG
SHIFT = (OBJ_H / 2) - (TOP + BH / 2)   # re-centre the device in its slot


def u(v):
    return 'calc(%.3f * var(--u))' % v


def css():
    body = 'left: %s; top: %s; width: %s; height: %s; border-radius: %s;' % (u(LEFT), u(TOP), u(BW), u(BH), u(R_BODY_MM * K))
    out = ['/* ---- Surface Pro (Procense), from make_surface.py: %.2f x %.2fu body, %.2fu bezels at the sides, %.2fu along the '
           'long edges, %.2fu thick ---- */' % (BW, BH, SIDE, LONG, T)]
    out.append('.look .dev .ph-obj { translate: 0 %s; }' % u(SHIFT))
    # front: black glass edge to edge, a hairline of Platinum aluminium around it
    out.append('.look .dev .ph-bezel { inset: auto; %s border: %s solid transparent;\n'
               '  background: linear-gradient(#08080A, #08080A) padding-box, linear-gradient(160deg, #F4F5F6 0%%, #C3C6CB 30%%, #E2E4E7 55%%, #A2A6AC 85%%, #C9CCD0 100%%) border-box;\n'
               '  box-shadow: inset 0 0 0 %s #26282C, inset 0 %s %s rgb(255 255 255 / 6%%), 0 0 0 %s rgb(0 0 0 / 30%%); }'
               % (body, u(.13), u(.06), u(.1), u(.1), u(.04)))
    # front camera centred in the top bezel, with the IR camera and light sensor beside it
    cam_top = INSET - TOP - LONG / 2 - .17
    out.append('.look .dev .ph-bezel::after { top: %s; width: %s; background: radial-gradient(circle at 35%% 35%%, #33405A 0 18%%, #0E1118 42%%, #040506 70%%);\n'
               '  box-shadow: 0 0 0 %s #17191D, %s 0 0 %s #121317, %s 0 0 %s #121317, %s 0 0 %s #101114; }'
               % (u(cam_top), u(.34), u(.04), u(-1.05), u(-.07), u(1.05), u(-.07), u(1.7), u(-.1)))
    # the 3:2 display: the 4:3 art fills its width, cropped at the bottom once the bezel is there
    r = u(R_SCR_MM * K)
    out.append('.look .dev .ph-screen { border-radius: %s; clip-path: inset(0 0 %s 0 round %s); }' % (r, u(CROP), r))
    out.append('.look .dev .ph--anim .ph-screen { animation: sp-crop .9s cubic-bezier(.2,0,0,1) 3.2s both; }')
    out.append('@keyframes sp-crop { from { clip-path: inset(0 0 0 0 round %s); } }' % r)
    # depth: the aluminium edge as stacked body-shaped slices (they draw the rounded corners too), lightest at the
    # glass's chamfer, darkest at the back; the back panel closes it; a shadow falls back onto the panel
    out.append('.ph-obj .sp-slice { position: absolute; %s pointer-events: none; }' % body)
    cols = ['#EEEFF1', '#DDDFE2', '#D3D5D9', '#CDD0D4', '#C7CACE', '#C0C3C8', '#B6BABF', '#A8ACB2', '#979BA1']
    for i in range(1, SLICES + 1):
        out.append('.ph-obj .sp-slice--%d { transform: translateZ(%s); background: %s; }' % (i, u(-T * i / SLICES), cols[(i - 1) * len(cols) // SLICES]))
    out.append('.ph-obj .d3-shadow { position: absolute; %s transform: translateZ(%s) translate(calc(var(--tx, 0) * -18%%), calc(var(--ty, 0) * -14%% + 6%%));\n'
               '  background: rgb(0 0 0 / 50%%); filter: blur(%s); pointer-events: none; }' % (body, u(-12), u(3)))
    out.append('/* while the paper form plays, the edge and shadow wait for the bezel (same timing as ph-bezel) */')
    out.append('.ph--anim .ph-obj .sp-slice, .ph--anim .ph-obj .d3-shadow { animation: d3-in 1s cubic-bezier(.2,0,0,1) 3.2s both; }')
    out.append('@keyframes d3-in { from { opacity: 0; } }')
    return '\n'.join(out)


def main():
    s = open(PAGE, encoding='utf-8').read()
    a, b = s.index('/*sp*/'), s.index('/*/sp*/')
    s = s[:a] + '/*sp*/\n' + css() + '\n' + s[b:]
    open(PAGE, 'w', encoding='utf-8').write(s)
    print('ok: Surface Pro CSS (%.3fu per mm, crop %.2fu, shift %.2fu)' % (K, CROP, SHIFT))


main()
