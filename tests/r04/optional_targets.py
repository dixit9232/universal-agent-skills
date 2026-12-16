"""Optional executable R04 checks using already-installed libraries only."""
import importlib.metadata
import json
import secrets
import shutil
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path


def jwt_check():
    import jwt
    version = importlib.metadata.version('PyJWT')
    key = secrets.token_bytes(64)
    now = datetime.now(timezone.utc)
    claims = {'sub': 'synthetic-user', 'iss': 'synthetic-issuer', 'aud': 'synthetic-api',
              'exp': now + timedelta(minutes=2)}
    def verify(token):
        return jwt.decode(token, key, algorithms=['HS256'], issuer='synthetic-issuer',
                          audience='synthetic-api', options={'require': ['sub', 'iss', 'aud', 'exp']})
    assert verify(jwt.encode(claims, key, algorithm='HS256'))['sub'] == 'synthetic-user'
    rejected = 0
    for token in (jwt.encode(claims, secrets.token_bytes(32), algorithm='HS256'),
                  jwt.encode({**claims, 'exp': now - timedelta(minutes=2)}, key, algorithm='HS256'),
                  jwt.encode({**claims, 'aud': 'wrong'}, key, algorithm='HS256'),
                  jwt.encode({**claims, 'iss': 'wrong'}, key, algorithm='HS256'),
                  jwt.encode({k: v for k, v in claims.items() if k != 'exp'}, key, algorithm='HS256'),
                  jwt.encode(claims, key, algorithm='HS384')):
        try:
            verify(token)
        except jwt.InvalidTokenError:
            rejected += 1
        else:
            raise AssertionError('invalid synthetic token accepted')
    print('R04_TARGET ' + json.dumps({'case': 'SC-05', 'library': 'PyJWT', 'version': version,
          'valid_accepted': 1, 'invalid_rejected': rejected,
          'scope': 'installed library, synthetic keys only; no original auth project'}), flush=True)


def browser_check():
    from playwright.sync_api import sync_playwright
    executable = shutil.which('chromium') or shutil.which('google-chrome')
    if executable is None:
        raise RuntimeError('Installed Chromium unavailable')
    html = '''<!doctype html><html lang="en"><meta charset="utf-8"><title>Synthetic form</title>
    <style>body{margin:0;color:#888;background:#fff} main{padding:8px;max-width:100%;box-sizing:border-box}
    button{width:20px;height:20px;margin:0;padding:0} footer{position:fixed;bottom:0;background:white;height:70px;width:100%;z-index:2}
    #target{position:fixed;bottom:10px;left:8px} .fixed button{min-width:24px;min-height:24px}
    .fixed{color:#555} .fixed #target{bottom:80px}</style>
    <main><label for="email">Email</label><input id="email" aria-describedby="error"><p id="error"></p>
    <button id="target" aria-label="Save">S</button></main><footer>Footer</footer></html>'''
    with tempfile.TemporaryDirectory(prefix='uas-r04-browser-') as directory, sync_playwright() as p:
        path = Path(directory) / 'fixture.html'
        path.write_text(html, encoding='utf-8')
        browser = p.chromium.launch(executable_path=executable, headless=True,
                                    args=['--disable-background-networking', '--disable-dev-shm-usage'])
        try:
            context = browser.new_context(viewport={'width': 320, 'height': 480}, offline=True)
            context.route('**/*', lambda route: route.continue_() if route.request.url.startswith('file:') else route.abort())
            page = context.new_page()
            page.set_content(html)
            def measure():
                page.locator('#target').focus()
                return page.evaluate('''() => {
                  const b=document.querySelector('#target'), r=b.getBoundingClientRect();
                  const rgb=getComputedStyle(document.body).color.match(/\\d+/g).map(Number);
                  const lum=rgb.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);
                  const contrast=1.05/(.2126*lum[0]+.7152*lum[1]+.0722*lum[2]+.05);
                  return {width:r.width,height:r.height,contrast,
                    focused:document.activeElement===b,
                    center_visible:document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===b};
                }''')
            before = measure()
            assert before['width'] == 20 and before['contrast'] < 4.5 and not before['center_visible']
            page.evaluate("document.body.classList.add('fixed')")
            after = measure()
            assert after['width'] >= 24 and after['height'] >= 24 and after['contrast'] >= 4.5
            assert after['focused'] and after['center_visible']
            assert page.get_by_label('Email', exact=True).count() == 1
            assert page.locator('#email').get_attribute('aria-describedby') == 'error'
            page.evaluate("document.querySelector('#error').textContent='<b>Invalid email</b>'")
            assert page.locator('#error').inner_text() == '<b>Invalid email</b>'
            assert page.locator('#error b').count() == 0
            print('R04_TARGET ' + json.dumps({'case': 'FA-11/FA-09/SC-09',
                  'chromium': browser.version, 'playwright': importlib.metadata.version('playwright'),
                  'viewport': [320, 480], 'before': before, 'after': after,
                  'label_association': True, 'literal_markup_rendered': True,
                  'scope': 'actual synthetic DOM/CSS only; no React, Next.js, screen reader or full WCAG claim'}), flush=True)
        finally:
            browser.close()


if __name__ == '__main__':
    jwt_check()
    browser_check()
