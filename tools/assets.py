#!/usr/bin/env python3
"""4K-Motive (sjinn) -> WebP für die Seite + site/assets/js/img.js.
Quelle: assets-roh/4k/<ID>.jpg  ->  site/assets/img/<name>-l.webp (3840) und -s.webp (1800)
Unveränderte Quellen werden nicht neu geöffnet (Cache, Dropbox lädt sonst neu).
Bildschirm-Lage der Handy-Fotos: tools/geo.json {name:{x,y,w,h,rot,r}} (Anteile des Fotos)
Start: python3 tools/assets.py
"""
import json, os, time
from PIL import Image
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "assets-roh", "4k")
OUT = os.path.join(HERE, "site", "assets", "img")
JS = os.path.join(HERE, "site", "assets", "js", "img.js")
MOTIVE = {"DMF1": "buehne-vorher", "DMF2": "bremse-arbeit", "DMF3": "buehne-fertig", "DMF4": "karriere",
          "DMM1": "m-bremse", "DMM4": "m-reifen", "DMM5": "m-motor", "DMM6": "m-klima", "DMM7": "m-auspuff",
          "DMM2": "handy-hand", "DMM3": "handy-frontal"}
SMALL = {"m-bremse": (1600, 900), "m-reifen": (1600, 900), "m-motor": (1600, 900), "m-klima": (1600, 900), "m-auspuff": (1600, 900),
         "handy-frontal": (2000, 1100)}
os.makedirs(OUT, exist_ok=True)
CF = os.path.join(HERE, "tools", ".assets_cache.json")
try: CACHE = json.load(open(CF))
except Exception: CACHE = {}
try: GEO = json.load(open(os.path.join(HERE, "tools", "geo.json")))
except Exception: GEO = {}
stamp = str(int(time.time())); data = {"_v": stamp}
for sid, name in MOTIVE.items():
    src = next((os.path.join(SRC, sid + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(SRC, sid + e))), None)
    if not src: continue
    big, small = SMALL.get(name, (3840, 1800))
    key = [src, os.path.getmtime(src), big, small]
    paths = {t: os.path.join(OUT, f"{name}-{t}.webp") for t in "ls"}
    old = CACHE.get(name)
    if old and old[:4] == key and all(os.path.exists(p) for p in paths.values()):
        w, h = old[4], old[5]; im = None
    else:
        im = Image.open(src).convert("RGB"); w, h = im.size
    e = {"w": w, "h": h}
    for t, tw in (("l", big), ("s", small)):
        tw = min(tw, w); th = round(h * tw / w)
        if im is not None: im.resize((tw, th), Image.LANCZOS).save(paths[t], "WEBP", quality=82 if t == "l" else 78, method=6)
        e[t] = f"assets/img/{name}-{t}.webp?v={int(os.path.getmtime(paths[t]))}"
    if name in GEO: e["screen"] = GEO[name]
    CACHE[name] = key + [w, h]; data[name] = e
    print(name, w, "x", h, "" if im is None else "(neu)")
json.dump(CACHE, open(CF, "w"))
open(JS, "w").write("window.DM_IMG=" + json.dumps(data) + ";\n")
print(len(data) - 1, "Bilder")
