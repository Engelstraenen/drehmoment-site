#!/usr/bin/env python3
"""Nimmt eine Scroll-Fahrt durch die Seite als Video auf (headless). python3 tools/rec.py <out.mp4> [w h] [kapitel...]"""
import sys, os, glob, shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright
out = sys.argv[1]; w = int(sys.argv[2]) if len(sys.argv) > 2 else 1280; h = int(sys.argv[3]) if len(sys.argv) > 3 else 720
tmp = tempfile.mkdtemp()
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": w, "height": h}, record_video_dir=tmp, record_video_size={"width": w, "height": h}, is_mobile=w < 900, has_touch=w < 900)
    pg = ctx.new_page()
    pg.goto("http://localhost:4420/", wait_until="domcontentloaded")
    try: pg.wait_for_function("document.querySelector('#buehne .media').classList.contains('has-vid')", timeout=60000)
    except Exception: print("video nicht geladen")
    pg.wait_for_timeout(1500)
    sec = sys.argv[4] if len(sys.argv) > 4 else ""
    if sec:
        st, end = pg.evaluate(f"(()=>{{const s=document.getElementById('{sec}');return [s.offsetTop-innerHeight*.3, s.offsetTop+s.offsetHeight-innerHeight*.7]}})()")
        pg.evaluate(f"window.scrollTo(0,{st})"); pg.wait_for_timeout(1200)
    else:
        st = 0; end = pg.evaluate("(()=>{const s=document.getElementById('check');return s.offsetTop+(s.offsetHeight-innerHeight)*.75})()")
    steps = 420
    for i in range(steps + 1):
        pg.evaluate(f"window.scrollTo(0,{st+(end-st)*i/steps})"); pg.wait_for_timeout(33)
    pg.wait_for_timeout(1500)
    ctx.close(); b.close()
src = glob.glob(tmp + "/*.webm")[0]
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out])
shutil.rmtree(tmp); print(out)
