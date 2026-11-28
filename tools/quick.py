#!/usr/bin/env python3
"""Schnellcheck: Konsole, Querscroll, Screenshots je Kapitel (Desktop + Handy). python3 tools/quick.py [out]"""
import sys, os
from playwright.sync_api import sync_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/dm"
os.makedirs(OUT, exist_ok=True)
CH = ["buehne", "check", "freigabe", "arbeit", "fertig", "leistungen", "karriere", "bewerben", "stimmen", "termin"]
with sync_playwright() as p:
    b = p.chromium.launch()
    for (w, h) in [(1440, 900), (390, 844)]:
        pg = b.new_page(viewport={"width": w, "height": h}, is_mobile=w < 900, has_touch=w < 900)
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("http://localhost:4420/", wait_until="domcontentloaded")
        for ch in CH:
            for f in ([0, .5, .9] if pg.evaluate("(id)=>document.getElementById(id).offsetHeight", ch) > h * 1.3 else [0]):
                pg.evaluate("([id,f])=>{const s=document.getElementById(id);window.scrollTo(0,s.offsetTop+Math.max(0,s.offsetHeight-innerHeight)*f)}", [ch, f])
                pg.wait_for_timeout(500)
                pg.screenshot(path=f"{OUT}/{w}_{ch}_{int(f*100)}.jpg", type="jpeg", quality=60)
        qs = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
        print(w, "x", h, "querscroll", qs, "fehler", errs[:5])
        pg.close()
    b.close()
