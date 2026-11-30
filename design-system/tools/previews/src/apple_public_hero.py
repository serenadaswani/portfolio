"""Public hero and landing card for the Apple case study (confidential, Serena 2026-11-30).

The same laptop as the QA platform hero (58 x 35.85 units, 16:10 screen, silver rim) on the Apple card's black stage, but
the screen shows only the Apple mark: it fades in, large and centred, then eases up as a small lock and "Confidential" fade
in under it. No product screens. The rules are the final frame (reduced motion, no JS, and the card's rest); the case-study
hero loops (7s) with Pause/Play (WCAG 2.2.2); the landing card plays once whenever it becomes the active card.
Once the page is unlocked, the encrypted page replaces this one, real hero included.
"""

MARK = ('<svg class="aq-mark" viewBox="0 0 300 365" aria-hidden="true" focusable="false"><path fill="currentColor" fill-rule="evenodd" d="'
        'M94.50 362.59C94.16 362.55 92.75 362.38 91.38 362.23C90.00 362.07 88.23 361.73 87.44 361.47C86.65 361.21 85.80 361.00 85.56 360.99C85.32 360.99 84.67 360.77 84.12 360.50C83.58 360.23 83.02 360.01 82.90 360.01C82.68 360.00 80.69 359.12 80.00 358.73C79.79 358.61 79.04 358.22 78.33 357.87C76.57 357.00 72.66 354.36 70.31 352.46C63.66 347.08 56.60 339.43 49.62 330.02C48.80 328.91 47.67 327.40 47.12 326.68C46.58 325.96 45.86 325.00 45.54 324.54C43.86 322.16 43.35 321.42 43.12 321.03C42.99 320.79 42.53 320.16 42.11 319.61C41.69 319.07 40.93 318.01 40.42 317.25C39.91 316.49 39.34 315.65 39.15 315.38C38.96 315.10 38.48 314.38 38.09 313.77C37.70 313.17 37.18 312.38 36.94 312.02C36.71 311.67 36.28 310.98 36.00 310.50C35.72 310.02 35.29 309.32 35.06 308.95C34.13 307.51 31.00 301.99 31.00 301.80C31.00 301.69 30.86 301.46 30.69 301.29C29.85 300.45 23.81 288.41 21.51 283.00C20.42 280.43 20.02 279.53 19.47 278.45C19.21 277.94 19.00 277.38 18.99 277.20C18.99 277.02 18.77 276.43 18.50 275.88C18.23 275.32 18.01 274.72 18.01 274.54C18.00 274.35 17.83 273.90 17.63 273.54C17.42 273.17 17.10 272.43 16.90 271.88C16.14 269.71 15.92 269.08 15.50 268.00C14.98 266.64 14.81 266.15 13.24 261.38C11.54 256.19 11.15 254.93 10.52 252.62C10.22 251.53 9.75 249.95 9.49 249.12C9.22 248.30 9.00 247.39 9.00 247.11C9.00 246.83 8.79 245.93 8.53 245.11C8.27 244.29 7.94 243.06 7.80 242.38C7.65 241.69 7.41 240.56 7.25 239.88C6.76 237.69 6.02 234.17 5.75 232.75C4.95 228.42 4.07 222.93 3.75 220.25C3.60 218.94 3.38 217.03 3.25 216.00C2.36 208.43 2.10 193.91 2.71 185.62C3.01 181.44 3.65 176.17 4.28 172.62C4.43 171.80 4.70 170.27 4.88 169.22C5.06 168.17 5.39 166.71 5.61 165.99C5.82 165.26 6.00 164.43 6.00 164.14C5.99 163.86 6.23 162.84 6.51 161.88C6.80 160.91 7.25 159.39 7.52 158.50C8.00 156.88 9.13 153.39 9.87 151.25C10.08 150.63 10.42 149.83 10.63 149.46C10.83 149.10 11.00 148.66 11.00 148.50C11.00 148.33 11.18 147.79 11.40 147.29C12.73 144.30 13.20 143.30 14.71 140.29C16.52 136.66 17.26 135.28 18.00 134.12C18.27 133.71 18.72 132.98 19.00 132.50C19.56 131.55 19.80 131.18 21.53 128.59C23.06 126.32 27.21 121.16 29.67 118.50C32.68 115.23 37.86 110.40 40.20 108.67C40.79 108.23 42.03 107.31 42.95 106.61C43.87 105.92 45.24 104.95 46.00 104.46C48.84 102.62 49.64 102.12 50.25 101.81C50.59 101.64 51.33 101.23 51.88 100.90C53.99 99.64 61.61 96.00 62.14 96.00C62.24 96.00 62.78 95.79 63.35 95.54C64.82 94.88 67.73 93.91 70.25 93.24C70.87 93.07 72.11 92.74 73.00 92.49C75.41 91.82 79.37 91.09 83.92 90.49C87.35 90.03 88.79 89.96 93.54 90.06C99.14 90.17 100.70 90.35 106.25 91.53C109.74 92.28 116.73 94.36 119.50 95.48C120.12 95.73 121.02 96.07 121.50 96.24C123.82 97.07 124.43 97.30 125.16 97.64C125.60 97.84 126.09 98.00 126.26 98.00C126.43 98.00 127.03 98.21 127.60 98.47C128.16 98.73 129.24 99.19 130.00 99.50C130.76 99.80 131.86 100.27 132.44 100.53C133.03 100.79 133.71 101.00 133.95 101.00C134.19 101.00 134.80 101.23 135.32 101.50C135.83 101.78 136.39 102.00 136.56 102.00C136.73 102.00 137.21 102.18 137.61 102.39C138.01 102.60 138.74 102.87 139.23 102.99C139.72 103.12 140.63 103.39 141.25 103.60C143.45 104.36 145.14 104.81 146.62 105.03C151.19 105.72 151.51 105.72 154.80 105.23C156.58 104.97 158.25 104.64 158.51 104.49C158.78 104.35 159.47 104.14 160.06 104.01C161.14 103.79 162.69 103.28 164.75 102.50C165.37 102.26 166.27 101.93 166.75 101.76C167.23 101.59 168.13 101.25 168.75 101.00C169.37 100.75 170.27 100.41 170.75 100.24C171.23 100.08 171.96 99.79 172.38 99.60C172.79 99.42 173.57 99.11 174.12 98.91C174.68 98.71 175.74 98.30 176.50 98.00C177.26 97.70 178.32 97.29 178.88 97.10C179.43 96.90 180.10 96.62 180.37 96.46C180.65 96.30 181.21 96.08 181.62 95.98C182.04 95.87 183.16 95.48 184.12 95.11C185.09 94.75 186.32 94.31 186.88 94.15C187.43 93.99 188.38 93.68 189.00 93.47C191.26 92.67 194.13 91.88 199.25 90.63C200.80 90.25 203.55 89.78 207.38 89.24C209.29 88.96 220.00 88.88 222.53 89.12C230.34 89.86 238.79 91.51 243.88 93.29C244.29 93.44 245.15 93.70 245.78 93.88C246.42 94.06 247.29 94.38 247.71 94.60C248.13 94.82 248.61 95.00 248.77 95.00C248.94 95.00 249.59 95.24 250.22 95.53C250.86 95.82 251.82 96.25 252.38 96.50C255.60 97.93 259.21 99.81 262.70 101.88C263.25 102.20 266.31 104.26 267.72 105.26C269.95 106.83 272.95 109.38 275.62 111.97C278.44 114.69 282.44 118.97 282.86 119.70C282.98 119.93 283.80 121.01 284.67 122.11C285.54 123.21 286.25 124.29 286.25 124.51C286.25 124.90 285.27 126.00 284.91 126.00C284.82 126.00 284.18 126.42 283.51 126.94C282.83 127.45 281.88 128.16 281.39 128.50C280.89 128.84 280.18 129.38 279.81 129.70C279.43 130.01 278.51 130.74 277.76 131.32C274.20 134.07 268.75 139.61 265.14 144.12C261.69 148.46 260.67 149.91 258.45 153.72C257.86 154.73 257.14 155.97 256.84 156.47C256.25 157.47 255.23 159.51 254.44 161.25C254.16 161.87 253.72 162.79 253.47 163.30C253.21 163.81 253.00 164.35 253.00 164.51C253.00 164.67 252.84 165.15 252.64 165.59C252.12 166.72 251.25 169.23 251.03 170.25C250.93 170.73 250.66 171.63 250.45 172.25C249.41 175.25 248.27 181.79 247.96 186.50C247.67 190.77 247.87 201.10 248.27 203.41C248.42 204.22 248.69 205.92 248.87 207.20C249.33 210.30 250.48 215.13 251.39 217.75C251.61 218.37 251.88 219.28 252.01 219.77C252.13 220.26 252.40 220.99 252.61 221.39C252.82 221.79 253.00 222.30 253.00 222.51C253.00 222.72 253.15 223.11 253.34 223.38C253.53 223.65 253.77 224.16 253.87 224.50C254.10 225.24 257.04 231.18 257.89 232.62C258.22 233.18 258.71 234.02 259.00 234.50C261.79 239.22 265.11 243.44 269.96 248.38C273.08 251.55 277.85 255.68 280.75 257.72C282.96 259.26 285.54 261.00 285.64 261.00C285.70 261.00 286.36 261.40 287.12 261.88C288.87 263.00 294.69 266.00 295.12 266.00C295.29 266.00 295.58 266.17 295.74 266.37C296.06 266.74 295.68 268.19 294.46 271.30C294.21 271.94 294.00 272.60 294.00 272.76C294.00 272.92 293.84 273.40 293.64 273.84C293.30 274.57 293.10 275.09 292.12 277.81C291.91 278.40 291.58 279.21 291.39 279.62C291.20 280.04 290.80 280.99 290.50 281.75C289.97 283.06 289.68 283.74 288.47 286.44C288.17 287.09 287.73 288.07 287.49 288.62C286.56 290.71 282.44 298.95 281.49 300.62C280.94 301.59 280.32 302.71 280.11 303.12C279.89 303.54 279.39 304.44 278.99 305.12C278.59 305.81 278.09 306.71 277.88 307.12C277.67 307.54 277.28 308.21 277.01 308.62C276.74 309.04 276.28 309.77 276.00 310.25C275.72 310.73 275.36 311.34 275.18 311.60C275.01 311.86 274.40 312.82 273.82 313.73C272.16 316.31 270.52 318.72 265.95 325.27C256.56 338.73 247.22 349.04 240.25 353.63C239.63 354.04 239.07 354.44 239.00 354.53C238.93 354.61 238.54 354.87 238.12 355.10C237.71 355.33 237.04 355.74 236.62 356.01C236.21 356.28 235.43 356.72 234.88 357.00C234.32 357.27 233.71 357.59 233.50 357.71C231.11 359.09 226.69 360.59 222.33 361.51C220.03 362.00 219.21 362.04 213.71 361.94C209.22 361.86 207.13 361.72 205.75 361.41C204.72 361.18 203.43 360.89 202.88 360.76C200.28 360.18 197.44 359.29 195.56 358.47C194.97 358.21 194.36 358.00 194.21 358.00C194.06 358.00 193.41 357.76 192.78 357.47C190.61 356.48 189.62 356.05 188.31 355.53C187.59 355.24 186.41 354.76 185.69 354.47C184.97 354.18 183.93 353.75 183.38 353.50C182.82 353.26 181.84 352.82 181.18 352.53C180.52 352.24 179.85 352.00 179.69 352.00C179.52 352.00 178.82 351.79 178.13 351.53C176.52 350.92 173.91 350.15 171.38 349.53C169.55 349.08 168.66 348.92 164.12 348.24C162.30 347.96 150.17 347.96 148.25 348.24C142.99 348.99 142.17 349.16 138.12 350.20C136.82 350.54 134.11 351.36 133.00 351.76C131.17 352.41 125.30 354.75 123.62 355.50C123.08 355.75 122.03 356.18 121.31 356.47C114.27 359.30 113.79 359.47 110.38 360.46C105.07 362.01 97.53 363.02 94.50 362.59ZM148.89 84.69C148.27 82.63 148.05 76.06 148.50 73.00C148.63 72.10 148.85 70.36 148.99 69.12C149.40 65.51 151.59 57.12 152.68 55.00C152.85 54.66 153.00 54.24 153.00 54.07C153.00 53.78 153.22 53.26 154.76 49.88C156.28 46.55 157.54 44.11 158.96 41.75C159.25 41.27 159.72 40.48 160.00 40.00C162.53 35.68 167.52 29.29 171.48 25.29C173.76 22.99 178.56 18.89 181.17 17.00C182.79 15.83 185.32 14.13 185.76 13.91C185.96 13.82 187.03 13.19 188.12 12.52C190.38 11.14 195.80 8.40 198.25 7.39C199.14 7.02 200.17 6.56 200.54 6.36C200.90 6.16 201.38 6.00 201.59 6.00C201.81 6.00 202.47 5.79 203.06 5.53C206.56 3.99 215.54 2.00 218.98 2.00L220.96 2.00L221.14 4.19C221.45 7.92 221.10 16.60 220.50 19.93C219.45 25.75 218.78 28.20 216.24 35.50C215.50 37.64 213.10 42.78 211.46 45.75C209.91 48.56 209.90 48.57 209.39 49.38C204.32 57.39 199.90 62.70 194.12 67.71C189.95 71.34 188.48 72.46 185.17 74.55C184.23 75.14 183.16 75.82 182.79 76.06C182.43 76.30 181.68 76.73 181.12 77.01C180.57 77.28 179.17 78.02 178.00 78.65C176.83 79.27 175.48 79.93 175.00 80.11C174.52 80.30 173.51 80.69 172.75 80.99C171.22 81.59 167.80 82.70 165.12 83.45C163.55 83.90 162.39 84.12 158.38 84.76C156.23 85.11 149.00 85.05 148.89 84.69Z"/></svg>')
LOCK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
        '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>')

def _stage():
    return ('<div class="aq-lap" aria-hidden="true"><div class="aq-lid"><span class="aq-cam-dot"></span><div class="aq-screen"><div class="aq-in">'
            + MARK + '<span class="aq-nda">' + LOCK + 'Confidential</span>'
            '</div></div></div><span class="aq-base"></span></div>')

def html(I=None):
    pause = I['pause'] if I else ''
    play = I['play'] if I else ''
    return ('  <div class="cs-hero-well aq-wrap">'
            '<div class="pm-media pm-media--21x9 aq" data-aq role="img" aria-label="A laptop showing the Apple logo and the word Confidential.">'
            + _stage() + '</div>'
            '<button type="button" class="pm-btn pm-btn--on-image pm-btn--icon pm-btn--sm aq-toggle" aria-pressed="false" aria-label="Pause animation" data-aq-toggle hidden>'
            f'<span class="aq-ic aq-ic--pause">{pause}</span><span class="aq-ic aq-ic--play" hidden>{play}</span></button></div>\n'
            '  <script>(function(h){if(h&&!matchMedia("(prefers-reduced-motion: reduce)").matches)h.classList.add("aq--anim")})(document.querySelector("[data-aq]"))</script>\n')

def card(uid='c'):
    return '<div class="aq aq--card" data-aqc aria-hidden="true">' + _stage() + '</div>'

T = 7.0
def pc(s): return f'{s / T * 100:.2f}%'

CSS = r"""
/* ===== Apple case study, public hero (apple_public_hero.py): the Apple mark on the QA platform hero's laptop ===== */
.aq-wrap { position: relative; }
.aq { --u: 1.12cqw; container-type: inline-size; overflow: hidden; background: radial-gradient(70% 95% at 50% 105%, #2C2C2E 0%, rgb(44 44 46 / 0%) 70%), #000; }
.aq-lap { position: absolute; left: calc(50% - 29 * var(--u)); top: 50%; width: calc(58 * var(--u)); height: calc(35.85 * var(--u)); transform: translateY(-50%); }
.aq-lid { position: absolute; left: calc(3 * var(--u)); top: 0; width: calc(52 * var(--u)); height: calc(34.65 * var(--u)); border-radius: calc(1.8 * var(--u)) calc(1.8 * var(--u)) calc(.3 * var(--u)) calc(.3 * var(--u)); background: #0B0D12;
  box-shadow: 0 0 0 calc(.28 * var(--u)) var(--silver, #C5CDD8), 0 0 0 calc(.36 * var(--u)) var(--steel, #A4B0C0), 0 calc(2.4 * var(--u)) calc(6 * var(--u)) rgb(0 0 0 / 55%); }
.aq-cam-dot { position: absolute; left: 50%; top: calc(.42 * var(--u)); width: calc(.34 * var(--u)); aspect-ratio: 1; border-radius: 50%; transform: translateX(-50%); background: #23272F; }
.aq-screen { position: absolute; left: calc(.9 * var(--u)); top: calc(1.1 * var(--u)); width: calc(50.2 * var(--u)); aspect-ratio: 1000 / 646.41; overflow: hidden; border-radius: calc(.2 * var(--u));
  background: radial-gradient(60% 70% at 50% 42%, #1A1C22 0%, #050608 100%); container-type: inline-size; }
.aq-base { position: absolute; left: 0; top: calc(34.65 * var(--u)); width: 100%; height: calc(1.2 * var(--u)); border-radius: calc(.15 * var(--u)) calc(.15 * var(--u)) calc(1.6 * var(--u)) calc(1.6 * var(--u)) / calc(.15 * var(--u)) calc(.15 * var(--u)) calc(1 * var(--u)) calc(1 * var(--u));
  background: linear-gradient(var(--mist, #E2E7EE), var(--silver, #C5CDD8) 65%, var(--steel, #A4B0C0)); box-shadow: 0 calc(1.2 * var(--u)) calc(2.6 * var(--u)) rgb(0 0 0 / 40%); }
.aq-base::before { content: ""; position: absolute; left: 50%; top: 0; width: calc(9 * var(--u)); height: calc(.5 * var(--u)); transform: translateX(-50%); border-radius: 0 0 calc(.6 * var(--u)) calc(.6 * var(--u)); background: #A9AEB7; }
/* Screen content, sized from the screen's width (cqw) */
.aq-in { position: absolute; inset: 0; }
/* Final frame: the mark (10cqw wide) and the label as one group centred on the screen (64.64cqw tall) */
.aq-mark { position: absolute; left: 50%; top: 32.32cqw; width: 10cqw; transform: translate(-50%, -50%) translateY(-2.7cqw); color: #F5F5F7; }
.aq-nda { position: absolute; left: 50%; top: 39.9cqw; transform: translate(-50%, -50%); display: inline-flex; align-items: center; gap: 1cqw; font-family: var(--font-sans, system-ui, sans-serif); font-size: 2.4cqw; line-height: 1; font-weight: 500; color: rgb(245 245 247 / 80%); white-space: nowrap; }
.aq-nda svg { width: 2.4cqw; height: 2.4cqw; }
/* Pause / Play, outside the image role */
.aq-toggle { position: absolute; right: var(--space-3); bottom: var(--space-3); z-index: 2; }
.aq-toggle[hidden], .aq-ic[hidden] { display: none; }
.aq-ic { display: contents; }
/* Wide hero: the same larger laptop as the other case-study heroes, running off the bottom edge (base dropped) */
.aq:not(.aq--card) .aq-lap { --u: 1.18cqw; top: 2.4cqw; transform: none; }
.aq:not(.aq--card) .aq-base { display: none; }
@container (max-width: 700px) { .aq:not(.aq--card) .aq-lap { --u: 1.4cqw; top: 50%; transform: translateY(-50%); } .aq:not(.aq--card) .aq-base { display: block; } }

/* ---- Timeline (8s): the rules above are the final frame ---- */
.aq--anim * { animation-duration: 7s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: cubic-bezier(.4, 0, .2, 1); animation-play-state: paused; }
.aq--anim.is-play:not(.is-paused) * { animation-play-state: running; }
.aq--anim .aq-in { animation-name: aq-out; }
.aq--anim .aq-mark { animation-name: aq-mark; }
.aq--anim .aq-nda { animation-name: aq-nda; }
""" + f"""
@keyframes aq-mark {{ 0%, {pc(.3)} {{ opacity: 0; transform: translate(-50%, -50%) scale(.94); }} {pc(1.6)}, {pc(2.4)} {{ opacity: 1; transform: translate(-50%, -50%) scale(1); }} {pc(3.4)}, 100% {{ opacity: 1; transform: translate(-50%, -50%) translateY(-2.7cqw); }} }}
@keyframes aq-nda {{ 0%, {pc(2.7)} {{ opacity: 0; transform: translate(-50%, -20%); }} {pc(3.6)}, 100% {{ opacity: 1; transform: translate(-50%, -50%); }} }}
@keyframes aq-out {{ 0%, {pc(6.4)} {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
"""

JS = r"""
  // Apple public hero: loops while in view and the tab is visible; Pause/Play (WCAG 2.2.2)
  (function () {
    var hero = document.querySelector('[data-aq].aq--anim'); if (!hero) return;
    var btn = document.querySelector('[data-aq-toggle]'), inView = false, user = false;
    function sync() {
      hero.classList.add('is-play');
      hero.classList.toggle('is-paused', !(inView && document.visibilityState === 'visible' && !user));
      btn.setAttribute('aria-pressed', String(user)); btn.setAttribute('aria-label', user ? 'Play animation' : 'Pause animation');
      btn.querySelector('.aq-ic--pause').hidden = user; btn.querySelector('.aq-ic--play').hidden = !user;
    }
    btn.hidden = false;
    btn.addEventListener('click', function () { user = !user; sync(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { inView = es[0].isIntersecting; sync(); }, { threshold: .25 }).observe(hero);
    else inView = true;
    document.addEventListener('visibilitychange', sync);
    sync();
  })();
"""

# Landing card: the laptop alone, centred where the other cards' devices sit; plays once and rests on "Confidential".
CARD_CSS = """
.aq.aq--card { --u: 1.48cqw; position: absolute; inset: 0; background: none; overflow: visible; }
.aq--card .aq-lid::after, .aq--card .aq-base::after { content: ""; position: absolute; inset: 0; z-index: 1; border-radius: inherit; background: var(--cx-tint, transparent); opacity: var(--dim, 0); pointer-events: none; }
.aq--card.aq--anim * { animation-iteration-count: 1; }
.aq--card.aq--anim .aq-in { animation-name: none; }
"""

CARD_JS = r"""
  // Apple card: rest on the final frame; play once whenever the card becomes the active card
  (function () {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    document.querySelectorAll('[data-aqc]').forEach(function (aq) {
      var shot = aq.closest('.cx-img'); if (!shot) return;
      function active() { return shot.getAttribute('data-active') === 'true'; }
      function play() { aq.classList.remove('aq--anim', 'is-play'); void aq.offsetWidth; aq.classList.add('aq--anim'); requestAnimationFrame(function () { if (active()) aq.classList.add('is-play'); }); }
      function rest() { aq.classList.remove('aq--anim', 'is-play'); }
      new MutationObserver(function () { if (active()) { if (!aq.classList.contains('aq--anim')) play(); } else rest(); })
        .observe(shot, { attributes: true, attributeFilter: ['data-active'] });
      if (active()) play();
    });
  })();
"""
