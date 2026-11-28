#!/usr/bin/env python3
"""DREHMOMENT V8: Screenshot-Serie der Startseite (alle X % Scrollweg) + Prüfung Querscroll/Konsole/kleine Schrift/Tipp-Flächen.
Start: python3 tools/shots8.py [breite]x[höhe] [schritt%] [ausgabe] [seite]"""
import sys, os, json
from playwright.sync_api import sync_playwright
from PIL import Image
vp = (sys.argv[1] if len(sys.argv) > 1 else '1440x900').split('x'); W, H = int(vp[0]), int(vp[1])
STEP = float(sys.argv[2]) if len(sys.argv) > 2 else 5
OUT = sys.argv[3] if len(sys.argv) > 3 else '/tmp/dm8'
SEITE = sys.argv[4] if len(sys.argv) > 4 else 'index.html'
os.makedirs(OUT, exist_ok=True)
PROBE = r"""() => { const r = {qs: document.documentElement.scrollWidth - innerWidth, klein: [], tipp: [], rechts: []};
 for (const e of document.querySelectorAll('body *')) { const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue; const b = e.getBoundingClientRect(); if (!b.width || b.bottom < 0 || b.top > innerHeight) continue;
  if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(cs.fontSize) < 12 && !e.closest('.hud,.pk')) r.klein.push(e.tagName + '.' + e.className + ' ' + cs.fontSize);
  if (e.matches('a,button,input,summary') && !e.closest('.fuss,.pk,.laufband') && (b.height < 40 || b.width < 40) && cs.position !== 'static' || (e.matches('button') && b.height < 40)) r.tipp.push(e.tagName + ' ' + (e.innerText || e.getAttribute('aria-label') || '').slice(0, 24) + ' ' + Math.round(b.width) + 'x' + Math.round(b.height));
  if (e.closest('.kopf') && b.right > innerWidth + 1) r.rechts.push(e.className); }
 r.klein = [...new Set(r.klein)].slice(0, 6); r.tipp = [...new Set(r.tipp)].slice(0, 6); r.rechts = [...new Set(r.rechts)]; return r; }"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1, is_mobile=W < 800, has_touch=W < 800)
    errs = []; pg.on('console', lambda m: m.type == 'error' and errs.append(m.text)); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(f'http://localhost:4425/{SEITE}', wait_until='networkidle', timeout=90000); pg.wait_for_timeout(2500)
    tot = pg.evaluate('document.documentElement.scrollHeight - innerHeight')
    res = []; i = 0; pct = 0
    while pct <= 100:
        pg.evaluate(f'window.scrollTo(0, {tot * pct / 100})'); pg.wait_for_timeout(900)
        f = f'{OUT}/{W}x{H}-{i:03d}.jpg'; pg.screenshot(path=f, type='jpeg', quality=70)
        pr = pg.evaluate(PROBE); pr['pct'] = pct; res.append(pr)
        i += 1; pct += STEP
    print(json.dumps({'errs': errs[:5], 'probleme': [r for r in res if r['qs'] > 0 or r['klein'] or r['tipp'] or r['rechts']][:8]}, ensure_ascii=False, indent=0)[:3000])
    b.close()
# Kontaktbogen (4 Spalten)
fs = sorted(f for f in os.listdir(OUT) if f.startswith(f'{W}x{H}-'))
tw = 480; th = round(tw * H / W); cols = 4; rows = (len(fs) + cols - 1) // cols
for k in range(0, rows, 4):
    sheet = Image.new('RGB', (cols * tw, min(4, rows - k) * th), 'white')
    for j, f in enumerate(fs[k * cols:(k + 4) * cols]):
        im = Image.open(os.path.join(OUT, f)).resize((tw, th)); sheet.paste(im, ((j % cols) * tw, (j // cols) * th))
    sheet.save(f'{OUT}/bogen-{W}x{H}-{k // 4}.jpg', quality=72)
print('bögen', (rows + 3) // 4)
