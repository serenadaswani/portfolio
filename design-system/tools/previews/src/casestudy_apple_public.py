"""Apple case study, public version (Serena 2026-11-30): the project is under NDA and this repo is public.

The public page follows the other case studies (2026-12-15): header, At a glance (no product terms), then one Confidential section
with a LinkedIn link over blurred stand-ins. The TL;DR tab is hidden (detailed_only); a small lock after the footer line opens a password field. The full page and its assets are encrypted
by apple_lock.py into apple/locked/ (AES-256-CBC + HMAC-SHA256, keys from PBKDF2-SHA256); the right password decrypts them
in the browser (Web Crypto) and the full page replaces this one. The derived key stays in this browser's localStorage until
Lock is pressed, so the page reopens unlocked on that device.
Run: python3 design-system/tools/previews/src/casestudy_apple_public.py  ->  apple/index.html
"""
import casestudy as C
from casestudy import I, S, stats, section, lede
import apple_public_hero as AQ

LINKEDIN = 'https://www.linkedin.com/in/serena-daswani'
ITERATIONS = 310000   # PBKDF2-SHA256; must match apple_lock.py
STORE = 'qa-nda-key'

STATS = [('30%', 'Projected lift in org-wide adoption'), ('50%', 'Projected cut in team training sessions'), ('14 mo', 'From kickoff to launch')]

# The other case studies' header (Serena, 2026-12-15): title, one-line subtitle, hairline, description; Role / Timeline / Skills.
# Subtitle, description and At a glance are DRAFT, reworded from what this page already said publicly. Apple is named once.
HEADER = f'''  <header class="cs-head">
    <h1 class="cs-title">Redesigning QA report creation for a projected 30% lift in adoption</h1>
    <p class="cs-subtitle">A simpler way for testing teams to turn their results into reports.</p>
    <div class="cs-head__rule" aria-hidden="true"></div>
    <p class="cs-dek">Testing teams at Apple record results in an internal QA platform, then turn them into reports for leadership. I redesigned how those reports get made, working with a PM, front-end and back-end engineers, and a QA tester.</p>
    <ul class="cs-badges" aria-label="Status and disciplines"><li class="pm-badge pm-badge--success">{S["success"]}Shipped</li><li class="pm-badge">Product design</li><li class="pm-badge">Redesign</li><li class="pm-badge">Internal</li></ul>
  </header>

  <section class="cs-facts" aria-label="Project details"><dl class="cs-facts__list">
    <div><dt>Role</dt><dd>Product designer</dd></div>
    <div><dt>Timeline</dt><dd>September 2024 – November 2025</dd></div>
    <div><dt>Skills</dt><dd>User research<br>Product design<br>Design QA</dd></div>
  </dl></section>'''

GLANCE = f'''<section class="cs-glance" aria-labelledby="cs-glance-h"><h2 class="cs-glance__h" id="cs-glance-h">At a glance</h2>
  <dl class="cs-glance__rows">
    <div><dt>The problem</dt><dd>Creating a report took many steps across two parts of the platform. Many teams skipped reports, or set them up wrong without knowing.</dd></div>
    <div><dt>What we built</dt><dd>Two focused tasks replaced the old flow, shaped by two rounds of research with 30–40 people and three versions.</dd></div>
    <div><dt>The outcome</dt><dd>It shipped in November 2025, and is projected to lift adoption by 30% and halve team training sessions.</dd></div>
  </dl>
  {stats(STATS, ' pm-stats--sm cs-glance__stats')}</section>'''

TLDR = f'''      <dl class="cs-tldr__rows">
        <div class="cs-tldr__row"><dt>Background</dt><dd>Testing teams use an internal QA platform to record test results and turn them into reports for leadership.</dd></div>
        <div class="cs-tldr__row"><dt>Problem</dt><dd>Creating a report took many steps across two parts of the platform. Many teams skipped reports or set them up wrong without knowing.</dd></div>
        <div class="cs-tldr__row"><dt>Approach</dt><dd>I mapped every flow, ran two research rounds with 30–40 people, and went through three versions before landing on two focused tasks.</dd></div>
        <div class="cs-tldr__row"><dt>Outcome</dt><dd>Shipped in November 2025. Research participants were eager to use it, and it’s projected to lift adoption by 30% and halve team training sessions.</dd></div>
      </dl>
      {stats(STATS, ' pm-stats--sm cs-tldr__stats')}'''

def _screen(rows):
    """A generic, blurred stand-in for a screen: no product content."""
    r = ''.join(f'<i style="width:{w}%"></i>' for w in rows)
    return f'<div class="aq-sk"><b></b><span class="aq-sk__side"></span><span class="aq-sk__main">{r}</span></div>'

def _contact(cls='pm-btn--secondary'):
    return (f'<a class="pm-btn {cls} aq-li" href="{LINKEDIN}" target="_blank" rel="noopener"><span>Reach out on LinkedIn</span>'
            f'{I["ext"]}<span class="aq-sr"> (opens in a new tab)</span></a>')

# Blurred stand-ins on the shared grey plate, with a lock: the section's visual, no product content
PLATE = (f'<div class="aq-plate" aria-hidden="true"><div class="aq-plate__art">{_screen([62, 88, 74, 80, 56])}{_screen([70, 52, 84, 66, 78])}{_screen([58, 76, 90, 60, 72])}</div>'
         f'<span class="aq-plate__icon">{I["lock"]}</span></div>')

BODY = GLANCE + section('confidential', 'Confidential', 'The full case study is confidential.',
    lede('I can’t share the final designs here, but I’d be glad to walk you through the project at a high level: '
         'the problem we set out to solve, how I approached it, and what I learned.')
    + f'<p class="aq-cta">{_contact()}</p>' + PLATE)

CSS = r"""
/* ===== Apple, public (confidential) ===== */
.aq-plate { position: relative; display: grid; place-items: center; min-height: 360px; border-radius: 16px; background: var(--ms-card, #F2F4F7); overflow: hidden; container-type: inline-size; }
.aq-plate__art { position: absolute; inset: 40px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; filter: blur(10px); }
@container (max-width: 560px) { .aq-plate__art { inset: 24px; grid-template-columns: minmax(0, 1fr); } .aq-plate__art > :nth-child(n+2) { display: none; } }
.aq-plate__icon { position: relative; display: grid; place-items: center; width: 48px; height: 48px; border-radius: 12px; background: var(--color-bg-elevated); color: var(--color-text-primary); box-shadow: 0 0 0 1px var(--color-border-subtle); }
.aq-plate__icon svg { width: 20px; height: 20px; }
.aq-sk { position: relative; border-radius: var(--radius-md); background: var(--color-bg-elevated); box-shadow: var(--shadow-xs); overflow: hidden; }
.aq-sk b { position: absolute; left: 0; right: 0; top: 0; height: 12%; background: var(--color-border-subtle); }
.aq-sk__side { position: absolute; left: 0; top: 12%; bottom: 0; width: 24%; background: var(--color-bg-surface); }
.aq-sk__main { position: absolute; left: 30%; right: 6%; top: 20%; bottom: 8%; display: grid; align-content: start; gap: 9%; }
.aq-sk__main i { display: block; height: 11px; border-radius: var(--radius-sm); background: var(--color-border-default); }
.aq-sk__main i:first-child { background: var(--color-action-primary); opacity: .55; }
/* LinkedIn button: icon centred on the label */
.aq-li { display: inline-flex; align-items: center; gap: var(--space-2); }
.aq-li > span:first-child { line-height: 1; }
.aq-li .pm-icon { width: 14px; height: 14px; }
.aq-cta { margin: 0; }
/* Owner access: a small lock at the end of the footer line */
.aq-key { display: inline-grid; place-items: center; width: 24px; height: 24px; margin-left: var(--space-2); padding: 0; vertical-align: middle; border: 0; border-radius: var(--radius-sm);
  background: none; color: var(--color-text-tertiary); cursor: pointer; }
.aq-key .pm-icon { width: 12px; height: 12px; }
@media (hover: hover) { .aq-key:hover { color: var(--color-text-secondary); } }
@media (pointer: coarse) { .aq-key { width: 44px; height: 44px; margin: -10px -10px -10px 0; } }
.aq-key:focus-visible { outline: 2px solid var(--color-focus, var(--color-action-primary)); outline-offset: 2px; }
.aq-key__form { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); margin-top: var(--space-3); }
.aq-key__form[hidden] { display: none; }
.aq-key__form .pm-input { width: 12rem; }
.aq-key__msg { flex-basis: 100%; margin: 0; font-size: var(--type-label); line-height: var(--line-label); color: var(--color-text-secondary); }
.aq-key__msg:empty { display: none; }
.aq-key__msg.is-error { color: var(--color-state-error-text, var(--color-state-error)); }
html.nda-wait .cs { visibility: hidden; }
.aq-sr { position: absolute; width: 1px; height: 1px; margin: -1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
"""

# Before first paint: if this browser holds the key, hide the public page while the full one loads
HEAD = f'<script>try{{if(localStorage.getItem("{STORE}"))document.documentElement.classList.add("nda-wait")}}catch(e){{}}</script>\n'

NDA_JS = r"""
  // Unlock: PBKDF2 -> HMAC check -> AES-CBC decrypt (Web Crypto), then the full page replaces this one
  (function () {
    var STORE = '__STORE__', IT = __IT__, DIR = 'locked/', root = document.documentElement, sub = window.crypto && crypto.subtle;
    function hex(b) { return [].map.call(b, function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
    function unhex(s) { var a = new Uint8Array(s.length / 2); for (var i = 0; i < a.length; i++) a[i] = parseInt(s.substr(i * 2, 2), 16); return a; }
    function get(p) { return fetch(DIR + p, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error('fetch'); return r.arrayBuffer(); }).then(function (b) { return new Uint8Array(b); }); }
    function derive(pw, salt) {
      return sub.importKey('raw', new TextEncoder().encode(pw), 'PBKDF2', false, ['deriveBits'])
        .then(function (k) { return sub.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: salt, iterations: IT }, k, 512); })
        .then(function (b) { return new Uint8Array(b); });
    }
    function open(buf, kb) {   // buf = iv (16) | ciphertext | HMAC-SHA256(iv | ciphertext) (32)
      var body = buf.subarray(0, buf.length - 32), mac = buf.subarray(buf.length - 32);
      return sub.importKey('raw', kb.slice(32), { name: 'HMAC', hash: 'SHA-256' }, false, ['verify'])
        .then(function (mk) { return sub.verify('HMAC', mk, mac, body); })
        .then(function (ok) { if (!ok) throw new Error('key'); return sub.importKey('raw', kb.slice(0, 32), 'AES-CBC', false, ['decrypt']); })
        .then(function (ek) { return sub.decrypt({ name: 'AES-CBC', iv: body.slice(0, 16) }, ek, body.slice(16)); })
        .then(function (b) { return new Uint8Array(b); });
    }
    function show(kb, page) {
      return open(page.subarray(16), kb).then(function (raw) {
        var data = JSON.parse(new TextDecoder().decode(raw)), html = data.html;
        return Promise.all(data.files.map(function (f) {
          return get(f.f).then(function (b) { return open(b, kb); }).then(function (d) {
            html = html.split(f.p).join(URL.createObjectURL(new Blob([d], { type: f.t })));
          });
        })).then(function () { return html; });
      }).then(function (html) {
        try { localStorage.setItem(STORE, hex(kb)); } catch (e) {}
        document.open(); document.write(html); document.close();
      });
    }
    var saved = null; try { saved = localStorage.getItem(STORE); } catch (e) {}
    if (saved && sub) {
      var t = setTimeout(function () { root.classList.remove('nda-wait'); }, 20000);
      get('page.bin').then(function (page) { return show(unhex(saved), page); })
        .catch(function (e) { clearTimeout(t); root.classList.remove('nda-wait'); if (e && e.message === 'key') try { localStorage.removeItem(STORE); } catch (x) {} });
    } else root.classList.remove('nda-wait');

    // Owner access: a small lock after the footer line opens a password field
    var foot = document.querySelector('.cs-colophon'); if (!foot || !sub) return;
    var LOCK = document.querySelector('.aq-plate__icon svg').outerHTML;
    var key = document.createElement('button');
    key.type = 'button'; key.className = 'aq-key'; key.setAttribute('aria-label', 'Owner access'); key.setAttribute('aria-expanded', 'false'); key.setAttribute('aria-controls', 'aq-key-form');
    key.innerHTML = LOCK; foot.appendChild(key);
    var form = document.createElement('form');
    form.className = 'aq-key__form'; form.id = 'aq-key-form'; form.hidden = true; form.noValidate = true;
    form.innerHTML = '<input class="pm-input pm-input--sm" type="password" autocomplete="current-password" aria-label="Password" aria-describedby="aq-key-msg">'
      + '<button type="submit" class="pm-btn pm-btn--secondary pm-btn--sm">Unlock</button><p class="aq-key__msg" id="aq-key-msg" aria-live="polite"></p>';
    foot.parentNode.insertBefore(form, foot.nextSibling);
    var input = form.querySelector('input'), msg = form.querySelector('.aq-key__msg'), btn = form.querySelector('button');
    function toggle(open) { form.hidden = !open; key.setAttribute('aria-expanded', String(open)); if (open) input.focus(); else key.focus(); }
    key.addEventListener('click', function () { toggle(form.hidden); });
    form.addEventListener('keydown', function (e) { if (e.key === 'Escape') toggle(false); });
    function say(t, err) { msg.textContent = t; msg.classList.toggle('is-error', !!err); input.setAttribute('aria-invalid', err ? 'true' : 'false'); }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!input.value) { input.focus(); return; }
      btn.disabled = true; say('Unlocking…');
      get('page.bin').then(function (page) { return derive(input.value, page.slice(0, 16)).then(function (kb) { return show(kb, page); }); })
        .catch(function (err) { btn.disabled = false; say(err && err.message === 'key' ? 'That didn’t work.' : 'Couldn’t load. Try again.', true); input.select(); });
    });
  })();
""".replace('__STORE__', STORE).replace('__IT__', str(ITERATIONS))

PAGE = dict(page_title='QA Reporting Case Study', out='apple/base.html', sections=[('confidential', 'Confidential')], body=BODY, header=HEADER, tldr=TLDR,
            css=AQ.CSS + CSS, js=AQ.JS + NDA_JS, hero=AQ.html(I=I), head_extra=HEAD, detailed_only=True)

if __name__ == '__main__':
    print(len(C.render(PAGE)))
