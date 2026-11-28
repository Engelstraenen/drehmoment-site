#!/usr/bin/env python3
"""DREHMOMENT Abnahme: je Storyboard-Panel (DM7-1) das Panel + Seite Laptop (1440x900) + Handy (390x844) an derselben Stelle.
Start: python3 tools/abnahme8.py [url]  -> abnahme/<n>-{storyboard,laptop,handy}.jpg + abnahme/index.html"""
import os, sys, json
from playwright.sync_api import sync_playwright
from PIL import Image
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:4425/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'abnahme'); os.makedirs(OUT, exist_ok=True)
SB = os.path.join(ROOT, 'konzepte', 'v5', 'DM7-1.png')
# (Kapitel-ID, Fortschritt im Kapitel, Titel, Abweichung)
CH = json.load(open(os.path.join(ROOT, 'tools', 'abnahme8.json')))
im = Image.open(SB).convert('RGB'); W, H = im.size; pw, ph = W / 3, H / 3
for i in range(9):
    r, c = divmod(i, 3)
    im.crop((int(c * pw) + 3, int(r * ph) + 3, int((c + 1) * pw) - 3, int((r + 1) * ph) - 3)).save(f'{OUT}/{i+1}-storyboard.jpg', quality=88)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for tag, w, h, mob in (('laptop', 1440, 900, False), ('handy', 390, 844, True)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
        pg.goto(URL, wait_until='networkidle', timeout=120000); pg.wait_for_timeout(3000)
        for i, c in enumerate(CH):
            pg.evaluate(f"(()=>{{const s=document.getElementById('{c['id']}');const L=Math.max(1,s.offsetHeight-innerHeight);scrollTo(0,s.offsetTop+L*{c['p']})}})()")
            pg.wait_for_timeout(2600)
            pg.screenshot(path=f'{OUT}/{i+1}-{tag}.jpg', type='jpeg', quality=80)
        pg.close()
    b.close()
print('ok', OUT)
