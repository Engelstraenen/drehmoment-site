#!/usr/bin/env python3
"""Baut abnahme/index.html (Artifact): je Kapitel Storyboard | Laptop | Handy groß, antippen = Vollbild, Zeile Abweichung, oben Links + Status, unten Embed-Code."""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, 'tools', 'abnahme8.json')))
STATUS = json.load(open(os.path.join(ROOT, 'tools', 'abnahme8_status.json')))
E = html.escape
reihen = ''.join(f'''<section class="kap"><h2><span>{i+1}</span>{E(c['t'])}</h2><div class="trio">
<figure><button data-voll="{i+1}-storyboard.jpg"><img src="{i+1}-storyboard.jpg" alt="Storyboard Panel {i+1}" loading="lazy"></button><figcaption>Storyboard</figcaption></figure>
<figure><button data-voll="{i+1}-laptop.jpg"><img src="{i+1}-laptop.jpg" alt="Laptop {i+1}" loading="lazy"></button><figcaption>Laptop 1440 × 900</figcaption></figure>
<figure class="hoch"><button data-voll="{i+1}-handy.jpg"><img src="{i+1}-handy.jpg" alt="Handy {i+1}" loading="lazy"></button><figcaption>Handy 390 × 844</figcaption></figure></div>
<p class="abw"><b>Abweichung:</b> {E(c['a'])}</p></section>''' for i, c in enumerate(CH))
pages = 'https://engelstraenen.github.io/drehmoment-site/'
iframe = f'<iframe src="{pages}" title="DREHMOMENT Kfz-Meisterbetrieb" style="width:100%;height:100vh;border:0" loading="lazy" allow="autoplay; fullscreen"></iframe>'
s = f'''<title>DREHMOMENT Abnahme</title><meta name="claude:viewport-fit-sides" content="cover">
<style>
/* Abnahme-Bogen: Werkstatt-Beton + Ocker, wie die Seite */
:root{{--bg:#eceae5;--card:#f7f6f3;--ink:#23262a;--mut:#5e6268;--line:rgba(35,38,42,.14);--ac:#9a6a1f;--acb:#b9822f;--disp:"Archivo",system-ui,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#17191b;--card:#212427;--ink:#ecebe7;--mut:#a3a6aa;--line:rgba(236,235,231,.14);--ac:#e0a955;--acb:#b9822f;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#17191b;--card:#212427;--ink:#ecebe7;--mut:#a3a6aa;--line:rgba(236,235,231,.14);--ac:#e0a955;--acb:#b9822f;color-scheme:dark}}
body{{background:var(--bg);color:var(--ink);font:15px/1.5 var(--disp);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:24px 60px}}
.wrap{{max-width:1500px;margin:0 auto;display:grid;gap:28px}}
header h1{{font:800 clamp(28px,4vw,48px)/1.05 var(--disp);font-stretch:118%;margin:0 0 10px;text-wrap:balance}}
.links{{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}}.links a{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;background:var(--acb);color:#1b1d20;font-weight:700;text-decoration:none}}.links a.hohl{{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line)}}
.status{{display:grid;gap:6px;background:var(--card);border-radius:14px;padding:16px 18px;font-size:14px}}.status li{{margin-left:18px}}
.kap{{background:var(--card);border-radius:16px;padding:18px}}.kap h2{{display:flex;gap:12px;align-items:center;font:800 22px var(--disp);margin:0 0 14px}}.kap h2 span{{width:36px;height:36px;border-radius:50%;background:var(--acb);color:#1b1d20;display:grid;place-items:center;font-size:17px;flex:0 0 36px}}
.trio{{display:grid;grid-template-columns:1fr 1fr .36fr;gap:14px;align-items:start}}
figure{{margin:0;min-width:0}}figure button{{all:unset;cursor:zoom-in;display:block;border-radius:10px;overflow:hidden;outline-offset:3px}}figure button:focus-visible{{outline:2px solid var(--ac)}}figure img{{display:block;width:100%;height:auto}}
figcaption{{font:500 12px var(--mono);color:var(--mut);margin-top:6px;text-transform:uppercase;letter-spacing:.04em}}
.abw{{margin:12px 0 0;font-size:15px}}
.embed textarea{{width:100%;min-height:90px;font:13px var(--mono);background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:12px;box-sizing:border-box}}
.embed button{{min-height:44px;padding:0 16px;border-radius:999px;border:0;background:var(--ink);color:var(--bg);font-weight:700;cursor:pointer;margin-top:8px}}
#voll{{position:fixed;inset:0;background:rgba(0,0,0,.9);display:flex;align-items:center;justify-content:center;z-index:9;cursor:zoom-out;padding:env(safe-area-inset-top,0px) max(10px,env(safe-area-inset-right,0px)) env(safe-area-inset-bottom,0px) max(10px,env(safe-area-inset-left,0px))}}#voll img{{max-width:100%;max-height:100%;object-fit:contain}}
@media (max-width:760px){{.trio{{grid-template-columns:1fr}}figure.hoch{{max-width:300px}}}}
</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&family=IBM+Plex+Mono:wght@500&display=swap">
<div class="wrap"><header><h1>DREHMOMENT · Durchflug</h1><p>Storyboard 1 „Durchflug“ neben der fertigen Seite, je Kapitel Laptop und Handy. Bild antippen = Vollbild.</p>
<div class="links"><a href="{pages}">Seite öffnen</a><a class="hohl" href="https://github.com/Engelstraenen/drehmoment-site">GitHub-Repo</a></div>
<div class="status"><b>Status {E(STATUS['stand'])}</b><ul>{''.join(f'<li>{E(x)}</li>' for x in STATUS['punkte'])}</ul></div></header>
{reihen}
<section class="embed"><h2>Einbetten auf projektex.de</h2><textarea id="emb" readonly>{E(iframe)}</textarea><button id="kopie">Code kopieren</button></section></div>
<div id="voll" hidden><img alt=""></div>
<script>
const v=document.getElementById('voll');document.querySelectorAll('[data-voll]').forEach(b=>b.onclick=()=>{{v.querySelector('img').src=b.dataset.voll;v.hidden=false}});v.onclick=()=>v.hidden=true;
document.getElementById('kopie').onclick=async e=>{{const t=document.getElementById('emb');try{{await navigator.clipboard.writeText(t.value);e.target.textContent='Kopiert'}}catch(_){{t.select()}}}};
</script>'''
open(os.path.join(ROOT, 'abnahme', 'index.html'), 'w').write(s)
print('abnahme/index.html')
