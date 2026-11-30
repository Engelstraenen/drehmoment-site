#!/usr/bin/env python3
"""DREHMOMENT V8: assets-roh/v8/<ID>.png -> neu/assets/img/<name>-<breite>.webp, nachgeschärft (Unsharp), mit Cache.
Start: python3 tools/assets8.py"""
import os, json, sys
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, 'assets-roh', 'v8'); OUT = os.path.join(HERE, 'neu', 'assets', 'img')
CACHE = os.path.join(SRC, '.cache.json')
# ID -> (name, breiten)
MAP = {
 'Z1': ('z1-gang', (960, 1280, 1920, 2560, 3584)), 'Z2': ('z2-reifentuer', (960, 1280, 1920, 2560, 3584)), 'Z3': ('z3-platz9', (960, 1280, 1920, 2560, 3584)),
 'S1': ('anflug', (960, 1280, 1920, 2560, 3584)), 'S2': ('unterm-auto', (960, 1280, 1920, 2560)),
 'S3': ('reifenhotel', (960, 1280, 1920, 2560)), 'S4': ('platz9', (960, 1280, 1920, 2560)),
 'S5': ('vorplatz', (960, 1280, 1920, 2560)), 'M0': ('halle', (960, 1280, 1920, 2560, 3584)),
 'U1': ('inspektion', (960, 1280, 1920)), 'U1B': ('hu', (960, 1280, 1920)), 'U2': ('bremsen', (960, 1280, 1920)),
 'U3': ('kalibrierung', (960, 1280, 1920)), 'U4': ('diagnose', (960, 1280, 1920)), 'U5': ('hochvolt', (960, 1280, 1920)),
 'U6': ('klima', (960, 1280, 1920)), 'U7': ('reifen', (960, 1280, 1920)), 'U8': ('scheibe', (960, 1280, 1920)),
 'U8B': ('delle', (960, 1280, 1920)), 'U9': ('ausbildung', (960, 1280, 1920)), 'U10': ('annahme', (960, 1280, 1920)),
 'U11': ('holdienst', (960, 1280, 1920)),
}
os.makedirs(OUT, exist_ok=True)
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
for i, (name, ws) in MAP.items():
    p = os.path.join(SRC, i + '.png')
    if not os.path.exists(p): continue
    key = f'{os.path.getmtime(p)}-{ws}'
    if cache.get(i) == key and all(os.path.exists(os.path.join(OUT, f'{name}-{w}.webp')) for w in ws if w): continue
    im = Image.open(p).convert('RGB')
    for w in ws:
        if w > im.width: continue
        h = round(im.height * w / im.width)
        r = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
        r.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=84 if w < 2560 else 80, method=4)
    # Hochformat-Ausschnitt fürs Handy (Mitte, 3:4)
    cw = round(im.height * 3 / 4); x = (im.width - cw) // 2
    pc = im.crop((x, 0, x + cw, im.height)).resize((1080, round(1080 * im.height / cw)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=2))
    pc.save(os.path.join(OUT, f'{name}-hoch.webp'), 'WEBP', quality=82, method=4)
    cache[i] = key; json.dump(cache, open(CACHE, 'w')); print('ok', i, name, im.size, flush=True)
json.dump(cache, open(CACHE, 'w'))
