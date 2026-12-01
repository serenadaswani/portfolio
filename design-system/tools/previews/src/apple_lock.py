"""Encrypt the full Apple case study for the public site (under NDA, Serena 2026-11-30).

Reads the plain page apple/full.html (git-ignored; built by casestudy_apple.py) and the password from
.private/apple-password.txt (git-ignored; Serena types it there herself, it is never printed or committed; its salt is kept beside it as
.private/apple-password.txt.salt, so delete that file when the password changes), then writes:
  apple/locked/page.bin   salt (16) | iv (16) | AES-256-CBC(JSON {html, files}) | HMAC-SHA256(iv | ciphertext)
  apple/locked/aNN.bin    iv (16) | AES-256-CBC(asset bytes) | HMAC-SHA256(iv | ciphertext)
Keys: PBKDF2-SHA256(password, salt, ITERATIONS) -> 64 bytes = AES key (32) | HMAC key (32). The asset names, types and
original paths live only inside the encrypted page. casestudy_apple_public.py decrypts with the same scheme (Web Crypto).
Run (from the repo root):
  python3 design-system/tools/previews/src/casestudy_apple.py && python3 design-system/tools/previews/src/apple_lock.py
"""
import hashlib, hmac, json, mimetypes, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import I
from casestudy_apple_public import ITERATIONS, STORE

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
APPLE = os.path.join(REPO, 'apple')
OUT = os.path.join(APPLE, 'locked')
PW = os.environ.get('APPLE_PW_FILE') or os.path.join(REPO, '.private', 'apple-password.txt')   # the override is for testing only

def _aes(data, key, iv):
    """AES-256-CBC with PKCS#7 padding, through the system's openssl (no third-party Python packages here)."""
    return subprocess.run(['openssl', 'enc', '-aes-256-cbc', '-K', key.hex(), '-iv', iv.hex()], input=data,
                          stdout=subprocess.PIPE, check=True).stdout

def seal(data, kb):
    # Synthetic IV (keyed hash of the content): unchanged files encrypt to the same bytes, so rebuilds don't re-add
    # every asset to git history; it reveals only whether two files are identical
    iv = hmac.new(kb[32:], b'iv' + data, hashlib.sha256).digest()[:16]
    body = iv + _aes(data, kb[:32], iv)
    return body + hmac.new(kb[32:], body, hashlib.sha256).digest()

def _unseal_check(blob, kb, data):
    """Round-trip check with openssl -d, so a bad build never ships."""
    body, mac = blob[:-32], blob[-32:]
    assert hmac.compare_digest(mac, hmac.new(kb[32:], body, hashlib.sha256).digest())
    out = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-K', kb[:32].hex(), '-iv', body[:16].hex()], input=body[16:],
                         stdout=subprocess.PIPE, check=True).stdout
    assert out == data

LOCK_BTN = ('<button type="button" class="pm-btn pm-btn--ghost pm-btn--xs" style="margin-left:auto;margin-right:var(--space-2)" data-nda-lock aria-label="Lock the case study on this device">'
            + I['lock'] + 'Lock</button>\n    ')
LOCK_JS = ('<script>(function(){var b=document.querySelector("[data-nda-lock]");if(b)b.addEventListener("click",function(){'
           'try{localStorage.removeItem("' + STORE + '")}catch(e){}location.reload()})})();</script>\n')

def main():
    if not os.path.exists(PW):
        sys.exit('Missing .private/apple-password.txt: type the password into that file (one line), then run this again.')
    pw = open(PW, encoding='utf-8').read().strip()
    if len(pw) < 10:
        sys.exit('The password in .private/apple-password.txt is shorter than 10 characters; use a longer one.')
    html = open(os.path.join(APPLE, 'full.html'), encoding='utf-8').read()

    # The Lock control sits in the page's top bar, beside the theme toggle
    anchor = '<span class="pm-tooltip-anchor">'
    assert anchor in html
    html = html.replace(anchor, LOCK_BTN + anchor, 1) + LOCK_JS

    # Page assets are relative paths (assets/...); absolute URLs such as the link-preview image (https://.../assets/og/...) are not
    paths = sorted(set(re.findall(r'(?<![/\w.-])assets/[A-Za-z0-9_./-]+\.(?:jpg|jpeg|png|webp|mp4|svg|gif)', html)))
    html = re.sub(r'(?<![/\w.-])(assets/[A-Za-z0-9_./-]+\.(?:jpg|jpeg|png|webp|mp4|svg|gif))\?v=\d+', r'\1', html)   # blob URLs take no query
    datas = [open(os.path.join(APPLE, p), 'rb').read() for p in paths]   # read everything before clearing the old output

    # One salt per password, kept with it (git-ignored), so rebuilds keep the key a browser has saved valid
    sp = PW + '.salt'
    if not os.path.exists(sp):
        open(sp, 'wb').write(os.urandom(16))
    salt = open(sp, 'rb').read()
    kb = hashlib.pbkdf2_hmac('sha256', pw.encode('utf-8'), salt, ITERATIONS, 64)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    files = []
    for n, (p, data) in enumerate(zip(paths, datas)):
        name = f'a{n:02d}.bin'
        blob = seal(data, kb)
        _unseal_check(blob, kb, data)
        open(os.path.join(OUT, name), 'wb').write(blob)
        files.append({'p': p, 'f': name, 't': mimetypes.guess_type(p)[0] or 'application/octet-stream'})
    page = json.dumps({'html': html, 'files': files}, ensure_ascii=False).encode('utf-8')
    blob = seal(page, kb)
    _unseal_check(blob, kb, page)
    open(os.path.join(OUT, 'page.bin'), 'wb').write(salt + blob)
    total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(f'Encrypted the page and {len(files)} assets into apple/locked/ ({total / 1e6:.1f} MB).')

if __name__ == '__main__':
    main()
