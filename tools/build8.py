#!/usr/bin/env python3
"""DREHMOMENT „Durchflug“ (V8, 28.11.2026) – baut neu/*.html. Start: python3 tools/build8.py
Bilder: neu/assets/img/<name>-<breite>.webp (fehlt eins: Element entfällt). Filme: neu/assets/video/<f>.mp4 (+ -m.mp4 Handy)."""
import os, time, html
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'neu'); IMG = os.path.join(OUT, 'assets', 'img'); VID = os.path.join(OUT, 'assets', 'video')
VER = time.strftime('%Y%m%d%H%M')
WS = (960, 1280, 1920, 2560, 3584)
E = html.escape

def breiten(n): return [w for w in WS if os.path.exists(os.path.join(IMG, f'{n}-{w}.webp'))]
def hat(n): return bool(breiten(n))
def img(n, alt='', eager=False, sizes='100vw', cls='', hoch=True):
    ws = breiten(n)
    if not ws: return ''
    ss = ', '.join(f'assets/img/{n}-{w}.webp {w}w' for w in ws)
    lad = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    src = f'assets/img/{n}-{ws[min(2, len(ws)-1)]}.webp'
    tag = f'<img{c} src="{src}" srcset="{ss}" sizes="{sizes}" alt="{E(alt)}" {lad}>'
    if hoch and os.path.exists(os.path.join(IMG, f'{n}-hoch.webp')):
        return f'<picture><source media="(max-aspect-ratio: 4/5)" srcset="assets/img/{n}-hoch.webp">{tag}</picture>'
    return tag
def video(f, poster, alt=''):
    v = os.path.join(VID, f + '.mp4')
    if not os.path.exists(v): return ''
    m = f'assets/video/{f}-m.mp4?v={VER}' if os.path.exists(os.path.join(VID, f + '-m.mp4')) else f'assets/video/{f}.mp4?v={VER}'
    ws = breiten(poster); pst = f' poster="assets/img/{poster}-{1920 if 1920 in ws else ws[-1]}.webp"' if ws else ''
    return (f'<video muted playsinline preload="auto"{pst} aria-label="{E(alt)}" data-src-m="{m}" data-src-d="assets/video/{f}.mp4?v={VER}"></video>')

# Plätze in der Halle: (nr, datei, name, kurz, bild, x%, y% auf dem Hallenplan)
PL = [
 (1, 'inspektion', 'Inspektion & HU', 'Nach Herstellervorgabe, HU-Prüfer im Haus', 'inspektion'),
 (2, 'bremsen', 'Bremsen & Fahrwerk', 'Beläge, Scheiben, Flüssigkeit, Stoßdämpfer', 'bremsen'),
 (3, 'achse-kalibrierung', 'Achse & Kamera', 'Achsvermessung und Fahrerassistenz kalibrieren', 'kalibrierung'),
 (4, 'diagnose', 'Diagnose', 'Fehlerspeicher, Messtechnik, Kontrollleuchten', 'diagnose'),
 (5, 'e-auto', 'E-Auto & Hybrid', 'Hochvolt-geschultes Team, Batterie-Check', 'hochvolt'),
 (6, 'klima', 'Klimaservice', 'Kältemittel, Dichtheit, Desinfektion', 'klima'),
 (7, 'reifen', 'Reifen & Reifenhotel', 'Wechsel, Wuchten, Einlagerung', 'reifen'),
 (8, 'unfall-scheibe', 'Unfall & Scheibe', 'Dellen, Steinschlag, Scheibentausch', 'scheibe'),
 (9, 'karriere', 'Platz 9 · frei', 'Für dich: Ausbildung und Jobs', 'ausbildung'),
]
HOT = {1: (19, 30), 2: (39, 30), 3: (59, 30), 4: (79, 30), 5: (19, 72), 6: (39, 72), 7: (59, 72), 8: (79, 72), 9: (50, 50)}
try:
    import json; HOT.update({int(k): tuple(v) for k, v in json.load(open(os.path.join(HERE, 'tools', 'hot8.json'))).items()})
except Exception: pass

def kopf(titel, desc, pre=''):
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titel}</title><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#e6e4df">
<link rel="preload" href="assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>{pre}
<link rel="stylesheet" href="assets/css/style.css?v={VER}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%2323262a'/%3E%3Ccircle cx='16' cy='16' r='8' fill='none' stroke='%23b9822f' stroke-width='3'/%3E%3C/svg%3E">
</head>'''

def leiste():
    nav = ''.join(f'<a href="{d}.html"><small>{n:02d}</small>{E(t)}</a>' for n, d, t, k, b in PL)
    return f'''<header class="kopf"><a class="logo" href="index.html" aria-label="DREHMOMENT Kfz-Meisterbetrieb, Startseite"><i></i><b>DREHMOMENT</b><small>Kfz-Meisterbetrieb</small></a>
<nav class="haupt"><a href="index.html#halle">Die Halle</a><a href="index.html#faellig">Was ist fällig?</a><a href="karriere.html">Karriere</a><a href="index.html#stimmen">Stimmen</a><a href="kontakt.html">Kontakt</a></nav>
<a class="knopf klein" href="index.html#termin">Termin<span class="lang"> buchen</span></a><button class="burger" data-menue aria-label="Menü öffnen"><span></span></button></header>
<div class="menue" aria-label="Menü"><button class="zu" aria-label="Menü schließen">×</button><nav><a href="index.html#halle"><small>00</small>Die Halle von oben</a>{nav}<a href="index.html#stimmen"><small>10</small>Stimmen</a><a href="kontakt.html"><small>11</small>Kontakt &amp; Anfahrt</a></nav>
<aside><h3>Auto macht Geräusche? Leuchte an?</h3><p>Termin in einer Minute, Rückruf am selben Tag.</p><a class="knopf" href="index.html#termin">Termin buchen</a><a class="zeile" href="#" data-modal="m-job">In 60 Sekunden bewerben →</a></aside></div>'''

MODALE = '''<div class="modal" id="m-job" data-schritte role="dialog" aria-modal="true" aria-labelledby="mj-t"><div class="box"><button class="zu" aria-label="Schließen">×</button>
<div class="uhr">NOCH <b>60</b> SEKUNDEN</div><h3 id="mj-t">Platz 9 · Bewerben in 60 Sekunden</h3><div class="fortschritt"><i></i></div>
<div class="schritt an"><p>Was passt zu dir?</p><div class="chips" data-eins><button class="an">Ausbildung Kfz-Mechatroniker:in</button><button>Kfz-Mechatroniker:in</button><button>Hochvolt-Techniker:in</button><button>Serviceberater:in</button><button>Quereinstieg</button></div><button class="knopf" data-weiter>Weiter</button></div>
<div class="schritt"><p>Was schraubst du am liebsten?</p><div class="chips"><button>Diagnose &amp; Elektrik</button><button>Mechanik</button><button>E-Autos</button><button>Reifen &amp; Fahrwerk</button><button>Kundenkontakt</button></div><button class="knopf" data-weiter>Weiter</button><button class="knopf hohl" data-zurueck>Zurück</button></div>
<div class="schritt"><p>Wie erreichen wir dich?</p><label class="form">Vorname<input required autocomplete="given-name"></label><label class="form">Handy (Anruf oder WhatsApp)<input required type="tel" autocomplete="tel"></label><p class="demo">Kein Anschreiben, kein Lebenslauf nötig.</p><button class="knopf" data-weiter>Abschicken</button></div>
<div class="schritt"><h3>Platz 9 ist reserviert.</h3><p>Demo-Seite: Es wurde nichts gesendet. Im echten Betrieb ruft dich hier der Meister innerhalb eines Tages an und lädt dich zum Probetag ein.</p></div>
</div></div>'''

def fuss():
    l = ''.join(f'<a href="{d}.html">{E(t)}</a>' for n, d, t, k, b in PL[:8])
    return f'''<footer class="fuss"><div class="spalten"><div><a class="logo" href="index.html"><i></i><b>DREHMOMENT</b><small>Kfz-Meisterbetrieb</small></a><p>Freie Meisterwerkstatt für alle Marken. Neun Plätze, ein Team, und Sie sehen jederzeit, was an Ihrem Auto passiert.</p>
<p class="mono">Mo–Fr 7:00–18:00 · Sa 8:00–12:00<br>Schlüsselbox rund um die Uhr</p></div>
<div><h4>Die neun Plätze</h4>{l}</div><div><h4>Betrieb</h4><a href="karriere.html">Karriere · Platz 9</a><a href="#" data-modal="m-job">In 60 Sekunden bewerben</a><a href="kontakt.html">Kontakt &amp; Anfahrt</a><a href="index.html#stimmen">Stimmen</a></div>
<div><h4>Rechtliches</h4><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></div></div>
<p class="klein">Demo-Seite von Projekt EX. DREHMOMENT ist ein erfundener Betrieb, Bewertungen sind als Beispiel gekennzeichnet, Formulare senden nichts. Bilder und Filme KI-generiert.</p></footer>
{MODALE}<script src="assets/js/site.js?v={VER}" defer></script>'''

def minikarte(nr=None):
    """kleiner Hallenplan mit markiertem Platz (Unterseiten) / Drohnen-Punkt (Start)"""
    if not hat('halle'): return ''
    pts = ''.join(f'<a class="pk{" an" if n == nr else ""}" href="{d}.html" style="left:{HOT[n][0]}%;top:{HOT[n][1]}%" aria-label="Platz {n}: {E(t)}">{n}</a>' for n, d, t, k, b in PL)
    return f'<div class="minikarte">{img("halle", "Hallenplan von oben", sizes="320px", hoch=False)}{pts}</div>'

# ---------------- Startseite ----------------
def film_kap(kid, f, poster, alt, hoehe, inhalt, cls=''):
    return f'''<section class="film {cls}" id="{kid}" data-film="{f}" style="--h:{hoehe}vh"><div class="buehne">
<div class="bild">{img(poster, alt, eager=(f == 'f1'))}{video(f, poster, alt)}</div><div class="schleier"></div>{inhalt}
<div class="fortschritt-film"><i></i></div></div></section>'''

def tag(t0, t1, txt, pos, link=None, extra=''):
    a = f'<a class="mehr" href="{link}">Mehr zu {E(txt)}</a>' if link else ''
    return f'<div class="marke {pos}" data-t="{t0}-{t1}"><span class="etikett">{E(txt)}</span>{extra}{a}</div>'

# Übergänge: je eigenes Foto aus anderer Perspektive + eigene Kamerabewegung (Eugen 30.11.: nicht 3x dasselbe Hallenbild)
# (bild, Ziel x%, y%, Bewegung dx, dy in % der Bildbreite, Zoom-Faktor)
ZW = {'z1': ('z1-gang', 47, 40, 0, -5, 3.4), 'z2': ('z2-reifentuer', 45, 34, 4, 3, 4.0), 'z3': ('z3-platz9', 74, 45, -18, -4, 3.0)}
def zwischen(kid, ziel, poster_naechst, text):
    """Eigenes Perspektiv-Foto fährt auf Platz <ziel> zu und blendet ins Startbild des nächsten Films"""
    bild, x, y, dx, dy, k = ZW[kid]
    if not hat(bild):  # Rückfall: Hallenplan
        bild, (x, y), dx, dy, k = 'halle', HOT[ziel], 0, 0, 5
    return f'''<section class="zwischen" id="{kid}" style="--zx:{x}%;--zy:{y}%;--dx:{dx}%;--dy:{dy}%;--zk:{k}"><div class="buehne"><div class="plan">{img(bild, text, hoch=False)}<span class="ziel" style="left:{x}%;top:{y}%">Platz {ziel}</span></div>
<div class="naechst">{img(poster_naechst, '', hoch=True)}</div><p class="zt">{text}</p></div></section>'''

def startseite():
    pre = ''
    if hat('anflug'):
        pre = f'<link rel="preload" as="image" imagesrcset="{", ".join(f"assets/img/anflug-{w}.webp {w}w" for w in breiten("anflug"))}" imagesizes="100vw" media="(min-aspect-ratio: 4/5)" fetchpriority="high">'
    hall = ''.join(f'''<button class="platz" data-platz="{n}" style="left:{HOT[n][0]}%;top:{HOT[n][1]}%" aria-label="Platz {n}: {E(t)}"><b>{n}</b><span>{E(t)}</span></button>''' for n, d, t, k, b in PL)
    karten = ''.join(f'''<article class="pkarte" data-karte="{n}"><div class="pb">{img(b, t, sizes="(max-width:800px) 90vw, 420px", hoch=False)}</div><div class="pt"><small>Platz {n}</small><h3>{E(t)}</h3><p>{E(k)}</p><a class="mehr" href="{d}.html">Platz {n} ansehen</a></div></article>''' for n, d, t, k, b in PL)
    s = kopf('DREHMOMENT – Kfz-Meisterbetrieb · Einmal durch. Alles gesehen.', 'Freie Kfz-Meisterwerkstatt für alle Marken: Inspektion, HU, Bremsen, Reifen, Achse, Klima, E-Auto, Unfall und Scheibe. Fliegen Sie einmal durch unsere Halle.', pre)
    s += '<body class="start">' + leiste() + '<main>'
    # K1 Anflug
    s += film_kap('anflug', 'f1', 'anflug', 'Drohnenflug über der Stadt ins Dachfenster der Werkstatt', 300, f'''
<div class="hero-text" data-t="0-0.32"><span class="kicker">Kfz-Meisterbetrieb · alle Marken</span><h1>Einmal durch.<br><em>Alles</em> gesehen.</h1>
<p>Scrollen Sie mit uns durchs Dachfenster: neun Plätze, ein Team, keine Geheimnisse. Sie sehen jederzeit, was an Ihrem Auto passiert.</p>
<div class="reihe"><a class="knopf" href="#termin">Termin buchen</a><a class="knopf hohl" href="#halle">Zur Halle</a></div></div>
<div class="scrollhinweis" data-t="0-0.08"><span>Scrollen = fliegen</span><i></i></div>
{tag(0.42, 0.72, 'Durchs Dach', 'mitte', None, '<p>Von oben sehen Sie alles: neun Arbeitsplätze, jeder für eine Sache. Gleich landen wir.</p>')}
''')
    # K2 Halle von oben
    s += f'''<section class="halle" id="halle"><div class="kopfzeile"><span class="kicker">00 · Die Halle von oben</span><h2>Neun Plätze. <em>Alles,</em> was Ihr Auto braucht.</h2>
<p>Tippen Sie auf einen Platz. Oder sagen Sie uns unten, wie alt Ihr Auto ist, dann leuchten die Plätze auf, die jetzt dran sind.</p></div>
<div class="plan-gross" data-plan>{img('halle', 'Werkstatthalle von oben mit neun Arbeitsplätzen', sizes='(max-width:900px) 100vw, 1200px', hoch=False)}{hall}</div>
<div class="karten" data-karten>{karten}</div></section>'''
    # K3 Fälligkeits-Rechner
    s += '''<section class="faellig" id="faellig"><div class="innen"><div class="links"><span class="kicker">Was ist fällig?</span><h2>Drei Angaben. <em>Wir</em> sagen, welcher Platz dran ist.</h2>
<form class="rechner" data-rechner onsubmit="return false"><label>Erstzulassung<input type="month" name="ez" value="2019-05" min="1990-01"></label>
<label>Kilometerstand<input type="number" name="km" value="86000" min="0" step="1000" inputmode="numeric"></label>
<fieldset><legend>Antrieb</legend><div class="chips" data-eins data-name="antrieb"><button type="button" class="an" data-v="benzin">Benzin</button><button type="button" data-v="diesel">Diesel</button><button type="button" data-v="hybrid">Hybrid</button><button type="button" data-v="elektro">Elektro</button></div></fieldset></form>
<p class="quelle">HU-Fristen nach § 29 StVZO (neu nach 36 Monaten, dann alle 24). Wartung: Richtwerte, verbindlich ist Ihr Serviceheft. Mängelquote: TÜV-Report 2026.</p></div>
<div class="rechts"><div class="ergebnis" data-ergebnis aria-live="polite"></div><a class="knopf" href="#termin" data-uebernehmen>Diese Plätze buchen</a></div></div></section>'''
    s += zwischen('z1', 2, 'unterm-auto', 'Runter auf Kniehöhe. Platz 2.')
    # K4 Film 2
    s += film_kap('unten', 'f2', 'unterm-auto', 'Drohne fliegt unter einem Auto auf der Hebebühne durch', 340, f'''
{tag(0.02, 0.2, 'Bremsen', 'links', 'bremsen.html', '<p>Bremsen gehören zu den häufigsten Mängeln bei der Hauptuntersuchung. Wir messen Scheibe und Belag und zeigen Ihnen das Foto, bevor wir tauschen.</p>')}
{tag(0.24, 0.52, 'Achsvermessung', 'rechts', 'achse-kalibrierung.html', '<p>Vier Kameras, ein Laser, Werte auf ein Hundertstel Grad. Danach läuft das Auto geradeaus und die Reifen halten länger.</p>')}
{tag(0.6, 1, 'Diagnose', 'links', 'diagnose.html', '<p>Wir lesen den Fehlerspeicher aus, messen nach und erklären Ihnen in einem Satz, was die Leuchte bedeutet.</p>')}
<div class="daten" data-t="0.7-1"><span class="kicker">TÜV-Report 2026</span><div class="zahl"><b data-zahl="21.5" data-komma="1">21,5</b><span>% der Pkw fielen bei der HU mit erheblichen oder gefährlichen Mängeln durch</span></div>
<div class="balken" data-balken><div><span>3 Jahre</span><i style="--w:21%"></i><b>≈ 6 %</b></div><div><span>10 Jahre</span><i style="--w:82%"></i><b>≈ 23 %</b></div><div><span>über 12 Jahre</span><i style="--w:100%"></i><b>≈ 28 %</b></div></div>
<p class="quelle">Mängelquote nach Fahrzeugalter: TÜV-Report 2026, Auswertung TÜV NORD · ca. 9,5 Mio. Prüfungen 07/2024–06/2025</p></div>''')
    s += zwischen('z2', 7, 'reifenhotel', 'Ab ins Reifenhotel. Platz 7.')
    # K5 Film 3
    s += film_kap('reifen-hv', 'f3', 'reifenhotel', 'Drohne rast durch das Reifenlager zum Elektroauto', 320, f'''
{tag(0.02, 0.42, 'Reifenhotel', 'links', 'reifen.html', '<p>Ihre Räder wohnen bei uns: gewaschen, geprüft, mit Profiltiefe auf dem Etikett. Zweimal im Jahr tauschen wir, ohne dass Sie etwas schleppen.</p>')}
<div class="profil" data-t="0.12-0.46" data-profil><span class="kicker">Profiltiefe</span><input type="range" min="0" max="8" step="0.5" value="3" aria-label="Profiltiefe in Millimetern"><div class="pr-anzeige"><b data-pr>3,0 mm</b><span data-pr-text></span></div>
<p class="quelle">Gesetzlich mindestens 1,6 mm (§ 36 StVZO). Empfehlung ADAC: Sommerreifen 3 mm, Winterreifen 4 mm.</p></div>
{tag(0.58, 1, 'E-Auto & Hybrid', 'rechts', 'e-auto.html', '<p>Hochvolt-geschultes Team, abgesperrter Platz, eigene Messgeräte. Auch Bremsen und Fahrwerk von E-Autos brauchen Pflege.</p>')}
<div class="daten rechts-unten" data-t="0.62-1"><span class="kicker">Kraftfahrt-Bundesamt · 1.1.2026</span><div class="zahl"><b data-zahl="2034260">2.034.260</b><span>reine E-Autos auf deutschen Straßen, 4,1 % des Bestands</span></div><div class="zahl klein"><b data-zahl="10.9" data-komma="1">10,9</b><span>Jahre ist ein Pkw in Deutschland im Schnitt alt, so alt wie nie</span></div></div>''')
    s += zwischen('z3', 9, 'platz9', 'Und dann Platz 9. Der ist noch frei.')
    # K6 Film 4
    s += film_kap('platz-9', 'f4', 'platz9', 'Junge Crew am freien Arbeitsplatz, Drohne fliegt durchs Rolltor hinaus', 340, f'''
<div class="marke links breit" data-t="0.02-0.42"><span class="etikett">Platz 9</span><h2 class="riesig">Platz 9 ist frei.<br><em>Für dich.</em></h2>
<ul class="kinetik"><li>Feste Crew</li><li>Hochvolt-Schein auf unsere Kosten</li><li>Freitag um 14 Uhr Feierabend</li><li>Eigener Werkzeugwagen</li></ul>
<div class="reihe"><button class="knopf" data-modal="m-job">In 60 Sekunden bewerben</button><a class="knopf hohl" href="karriere.html">Alles zu Platz 9</a></div></div>
<div class="daten rechts-unten" data-t="0.1-0.42"><span class="kicker">Ausbildung 2024</span><div class="zahl"><b data-zahl="25221">25.221</b><span>neue Ausbildungsverträge Kfz-Mechatronik, so viele wie seit 20 Jahren nicht</span></div><div class="zahl klein"><b data-zahl="6.2" data-komma="1">6,2</b><span>% davon Frauen. Das ändern wir gern.</span></div><p class="quelle">ZDK, Stichtag 30.9.2024 · Frauenanteil: BIBB</p></div>
{tag(0.58, 0.95, 'Feierabend', 'rechts', None, '<p>Durchs Rolltor raus: Ihr Auto ist fertig, gewaschen, mit Foto-Bericht.</p>')}''')
    # K7 Stimmen
    s += '''<section class="stimmen" id="stimmen"><div class="innen"><span class="kicker">Stimmen · an der Wand neben der Annahme</span><h2>Was Kund:innen <em>an die Wand</em> pinnen.</h2>
<div class="noten"><div class="note"><b data-zahl="4.9" data-komma="1">4,9</b><span class="sterne" style="--s:4.9"></span><small>Google · Beispiel</small></div><div class="note"><b data-zahl="212">212</b><span>Bewertungen</span><small>Beispiel</small></div><div class="note"><b data-zahl="96">96</b><span>% würden wiederkommen</span><small>Beispiel</small></div></div>
<div class="zettelwand" data-zettel><figure class="zettel"><blockquote>Ich habe das Foto von der Bremse aufs Handy bekommen, bevor sie getauscht wurde. So stelle ich mir eine Werkstatt vor.</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure>
<figure class="zettel"><blockquote>Auto morgens in die Schlüsselbox, nachmittags fertig. Die Leuchte war ein Sensor, kein Motorschaden.</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure>
<figure class="zettel"><blockquote>Die Winterreifen lagen schon gewaschen bereit. Zwanzig Minuten, dann war ich wieder weg.</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure>
<figure class="zettel"><blockquote>Endlich eine Werkstatt, die sich mit meinem E-Auto auskennt und mir trotzdem nichts aufschwatzt.</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure></div>
<div class="laufband"><div><span>pünktlich</span><span>Foto vor jeder Reparatur</span><span>ehrlich</span><span>E-Auto-Know-how</span><span>Schlüsselbox</span><span>sauberes Auto zurück</span><span>pünktlich</span><span>Foto vor jeder Reparatur</span><span>ehrlich</span><span>E-Auto-Know-how</span><span>Schlüsselbox</span><span>sauberes Auto zurück</span></div></div>
<p class="quelle">Alle Werte und Zitate sind Beispiele für die Demo, keine echten Bewertungen.</p></div></section>'''
    # K8 Termin
    chips = ''.join(f'<button type="button" data-v="{n}">{E(t)}</button>' for n, d, t, k, b in PL[:8])
    s += f'''<section class="termin" id="termin"><div class="hg">{img('vorplatz', 'Kundin steigt am Abend vor der Werkstatt in ihr Auto')}</div><div class="innen"><div class="links"><span class="kicker">Landung</span><h2>Termin in <em>einer Minute.</em></h2>
<p>Platz wählen, Tag wählen, fertig. Wir rufen am selben Tag zurück und schicken vor jeder Reparatur ein Foto zur Freigabe.</p>
<ul class="haken"><li>Schlüsselbox rund um die Uhr</li><li>Hol- und Bringdienst im Umkreis von 15 km</li><li>Ersatzwagen auf Wunsch</li></ul></div>
<form class="buchung" data-buchung data-schritte onsubmit="return false"><div class="fortschritt"><i></i></div>
<div class="schritt an"><p class="frage">Welche Plätze brauchen Sie?</p><div class="chips" data-name="plaetze">{chips}</div><button type="button" class="knopf" data-weiter>Weiter</button></div>
<div class="schritt"><p class="frage">Wann passt es?</p><div class="tage" data-tage></div><div class="chips" data-eins data-name="zeit"><button type="button" class="an">7:00 · Schlüsselbox</button><button type="button">9:30</button><button type="button">13:00</button><button type="button">15:30</button></div>
<label class="schalter"><input type="checkbox" name="hol"> Hol- und Bringdienst</label><label class="schalter"><input type="checkbox" name="ersatz"> Ersatzwagen</label>
<button type="button" class="knopf" data-weiter>Weiter</button><button type="button" class="knopf hohl" data-zurueck>Zurück</button></div>
<div class="schritt"><p class="frage">Wer kommt?</p><label class="form">Name<input required autocomplete="name"></label><label class="form">Telefon<input required type="tel" autocomplete="tel"></label><label class="form">Kennzeichen (optional)<input autocomplete="off"></label><div class="zusammen" data-zusammen></div><button type="button" class="knopf" data-weiter>Termin anfragen</button><button type="button" class="knopf hohl" data-zurueck>Zurück</button></div>
<div class="schritt"><h3>Gelandet.</h3><p>Demo-Seite: Es wurde nichts gesendet. Im echten Betrieb bestätigt die Annahme Ihren Termin noch heute per SMS.</p></div></form></div></section>'''
    s += '</main>' + minidrohne() + fuss() + '</body></html>'
    return s

def minidrohne():
    if not hat('halle'): return ''
    return f'<div class="hud" aria-hidden="true"><div class="hud-plan">{img("halle", "", sizes="200px", hoch=False)}<i class="dot"></i></div><span class="hud-t">Platz <b>–</b></span></div>'

# ---------------- Unterseiten ----------------
SUB = {
'inspektion': dict(h='Inspektion nach Plan. <em>HU</em> gleich mit.', lead='Wir warten Ihr Auto nach Herstellervorgabe, mit Original- oder gleichwertigen Teilen, und tragen alles ins digitale Serviceheft ein. Die Herstellergarantie bleibt erhalten. Den HU-Prüfer haben wir zweimal pro Woche im Haus.',
  bild2='hu', bild2alt='Prüfer misst die Scheinwerfereinstellung',
  schritte=[('Annahme', 'Kurzer Rundgang ums Auto, Kilometerstand und Wünsche aufnehmen.'), ('Checkliste', 'Öl, Filter, Flüssigkeiten, Licht, Bremsen, Reifen, Fahrwerk nach Herstellerplan.'), ('Foto-Freigabe', 'Finden wir etwas, das nicht im Plan steht, bekommen Sie zuerst ein Foto.'), ('HU/AU', 'Auf Wunsch direkt im Anschluss, ohne zweiten Termin.')],
  fakten=[('36 / 24', 'Monate: erste HU nach drei Jahren, danach alle zwei Jahre', '§ 29 StVZO'), ('21,5 %', 'der Pkw fielen 2024/25 mit erheblichen oder gefährlichen Mängeln durch', 'TÜV-Report 2026'), ('Licht', 'ist die häufigste Mängelgruppe, vor Bremsen und Fahrwerk', 'TÜV-Report 2026')],
  faq=[('Verliere ich die Garantie, wenn ich nicht zum Vertragshändler gehe?', 'Nein. Seit der Kfz-Gruppenfreistellungsverordnung der EU dürfen freie Werkstätten warten, solange nach Herstellervorgabe gearbeitet und dokumentiert wird. Genau das machen wir.'), ('Wie lange dauert eine Inspektion?', 'Je nach Umfang zwei bis vier Stunden. Mit Schlüsselbox geben Sie morgens ab und holen nachmittags ab.'), ('Kann ich die HU am selben Tag machen?', 'Ja. Der Prüfer kommt dienstags und donnerstags, die Vorab-Durchsicht machen wir vorher.')]),
'bremsen': dict(h='Bremsen. <em>Erst</em> messen, dann tauschen.', lead='Quietschen, Schleifen, Rubbeln im Pedal: Wir messen Scheibendicke und Belagstärke, prüfen die Bremsflüssigkeit und schicken Ihnen das Foto, bevor wir etwas tauschen. Dazu Stoßdämpfer, Federn, Koppelstangen.',
  bild2='unterm-auto', bild2alt='Mechaniker prüft die Bremsscheibe unter dem Auto',
  schritte=[('Probefahrt', 'Wir hören, wo es quietscht oder zieht.'), ('Messen', 'Scheibendicke mit der Bügelmessschraube, Belag, Flüssigkeit auf Wassergehalt.'), ('Foto-Freigabe', 'Sie sehen den Verschleiß auf dem Handy und entscheiden.'), ('Einbremsen', 'Neue Beläge und Scheiben werden auf der Probefahrt eingebremst.')],
  fakten=[('2 Jahre', 'Wechselintervall der Bremsflüssigkeit bei den meisten Herstellern, sie zieht Wasser', 'Herstellervorgaben'), ('Top 3', 'Bremsen gehören zu den häufigsten HU-Mängeln', 'TÜV-Report 2026'), ('E-Auto', 'Durch Rekuperation wird wenig gebremst, Scheiben rosten eher fest', 'Werkstattpraxis')],
  faq=[('Muss ich immer Scheiben und Beläge zusammen tauschen?', 'Nein. Ist die Scheibe noch über der Mindestdicke und glatt, reichen neue Beläge. Wir zeigen Ihnen den Messwert.'), ('Warum quietscht es nur morgens?', 'Oft Flugrost nach Regen, der nach ein paar Bremsungen weg ist. Bleibt es, schauen wir nach.'), ('Was kostet der Bremsflüssigkeitswechsel an Zeit?', 'Etwa eine halbe Stunde, gut mit Inspektion oder Reifenwechsel kombinierbar.')]),
'achse-kalibrierung': dict(h='Geradeaus. <em>Und</em> die Kamera sieht richtig.', lead='Wir vermessen die Achsen mit 3D-Kameras und stellen Spur und Sturz nach Herstellerwerten ein. Nach Scheibentausch, Fahrwerksarbeiten oder einem Rempler kalibrieren wir Frontkamera und Radar, damit Spurhalte- und Notbremsassistent wieder stimmen.',
  bild2='kalibrierung', bild2alt='Kalibriertafel vor der Windschutzscheibe',
  schritte=[('Vermessen', 'Vier Messtafeln an den Rädern, Kameras lesen Spur und Sturz in Echtzeit.'), ('Einstellen', 'Spurstangen und Exzenter nach Sollwert, live auf dem Monitor.'), ('Kalibrieren', 'Tafel exakt vor dem Auto ausrichten, Kamera per Diagnosegerät anlernen.'), ('Protokoll', 'Vorher-Nachher-Werte als PDF für Ihre Unterlagen.')],
  fakten=[('Pflicht', 'Seit 07/2024 müssen Neuwagen in der EU u. a. Notbrems- und Spurhalteassistent haben', 'EU-Verordnung 2019/2144'), ('Nach Scheibentausch', 'muss die Frontkamera neu kalibriert werden, wenn sie an der Scheibe sitzt', 'Herstellervorgaben'), ('Schief?', 'Lenkrad steht schräg oder Auto zieht: Zeit für die Achsvermessung', 'Werkstattpraxis')],
  faq=[('Woran merke ich, dass die Spur nicht stimmt?', 'Das Lenkrad steht bei Geradeausfahrt schief, das Auto zieht zur Seite oder die Reifen sind innen oder außen stärker abgefahren.'), ('Wie lange dauert eine Kalibrierung?', 'Statisch meist unter einer Stunde, dynamisch kommt eine Probefahrt dazu.'), ('Brauche ich das nach jedem Reifenwechsel?', 'Nein. Nach einem Schlag gegen den Bordstein, neuen Fahrwerksteilen oder ungleichmäßigem Abrieb aber schon.')]),
'diagnose': dict(h='Leuchte an? <em>Wir</em> sagen, was sie meint.', lead='Wir lesen den Fehlerspeicher mit herstellernahen Testern aus, messen mit Oszilloskop und Multimeter nach und erklären Ihnen in einem Satz, was los ist. Kein Teiletausch auf Verdacht.',
  bild2='diagnose', bild2alt='Techniker mit Diagnosetablet in der offenen Fahrertür',
  schritte=[('Auslesen', 'Fehlerspeicher aller Steuergeräte, Freeze-Frame-Daten, Live-Werte.'), ('Nachmessen', 'Sensor, Kabel oder Stecker: wir prüfen, was der Code wirklich bedeutet.'), ('Erklären', 'Ursache und Lösung in Klartext, mit Foto oder Messkurve.'), ('Löschen & prüfen', 'Fehler löschen, Probefahrt, nochmal auslesen.')],
  fakten=[('Rot', 'heißt: anhalten, sobald es sicher geht (z. B. Öldruck, Bremse, Kühlmittel)', 'ADAC'), ('Gelb', 'heißt: bald in die Werkstatt (z. B. Motorkontrolle, Reifendruck)', 'ADAC'), ('OBD', 'Pflicht-Diagnoseschnittstelle in allen Benzinern ab 2001 und Diesel ab 2004', 'EU-Abgasrecht')],
  faq=[('Kann ich mit gelber Motorleuchte weiterfahren?', 'Meist ja, aber vorsichtig und bald zu uns. Blinkt sie, bitte langsam fahren und sofort anrufen, dann drohen Schäden am Katalysator.'), ('Was kostet das Auslesen?', 'Das Auslesen ist bei uns schnell gemacht, die Messung danach rechnen wir nach Aufwand ab. Sie bekommen vorher Bescheid.'), ('Ich habe den Code schon mit einer App gelesen.', 'Super, bringen Sie ihn mit. Er zeigt den Bereich, nicht die Ursache. Die messen wir nach.')]),
'e-auto': dict(h='Hochvolt. <em>Ohne</em> Bauchweh.', lead='Unser Team ist für Arbeiten an Hochvolt-Systemen geschult, der Platz ist abgesperrt, Werkzeug und Messgeräte sind isoliert. Wir prüfen Batterie und Kühlung, warten Bremsen und Fahrwerk und lesen den Batteriezustand aus.',
  bild2='hochvolt', bild2alt='Techniker mit Isolierhandschuhen am Elektroauto',
  schritte=[('Freischalten', 'System spannungsfrei schalten und gegen Wiedereinschalten sichern, nur durch geschulte Fachkräfte.'), ('Prüfen', 'Isolationswiderstand, Kühlkreis, Ladeanschluss und Leitungen.'), ('Batterie-Check', 'Zustand der Hochvolt-Batterie auslesen, mit Bericht.'), ('Warten', 'Bremsen, Reifen, Innenraumfilter, Klima: alles, was auch ein E-Auto braucht.')],
  fakten=[('2.034.260', 'reine E-Autos auf deutschen Straßen, 4,1 % des Pkw-Bestands', 'KBA, 1.1.2026'), ('DGUV 209-093', 'regelt die Qualifizierung für Arbeiten an Hochvolt-Fahrzeugen', 'DGUV Information'), ('Weniger Öl', 'aber nicht weniger Wartung: Bremsen, Reifen und Klima bleiben', 'Werkstattpraxis')],
  faq=[('Darf eine freie Werkstatt mein E-Auto warten?', 'Ja, mit entsprechend geschultem Personal und Ausstattung. Beides haben wir, die Garantie bleibt erhalten.'), ('Wie gesund ist meine Batterie?', 'Wir lesen den Zustand aus und geben Ihnen einen Bericht, praktisch auch vor einem Verkauf.'), ('Was ist mit Hybrid?', 'Gleiche Sicherheitsregeln, dazu der Verbrennungsmotor mit Öl, Filtern und Zahnriemen.')]),
'klima': dict(h='Kalt. <em>Und</em> riecht nach nichts.', lead='Wir saugen das Kältemittel ab, prüfen auf Dichtheit, füllen exakt nach Herstellermenge und desinfizieren Verdampfer und Kanäle. Dazu ein neuer Innenraumfilter, damit Pollen draußen bleiben.',
  bild2='klima', bild2alt='Klimaservice-Station am geöffneten Motorraum',
  schritte=[('Absaugen', 'Kältemittel wird abgesaugt, gereinigt und gewogen.'), ('Vakuum', 'Unterdruck zeigt, ob das System dicht ist.'), ('Befüllen', 'Exakte Menge nach Herstellerangabe, mit Kontrastmittel bei Verdacht auf Leck.'), ('Hygiene', 'Desinfektion und neuer Innenraumfilter.')],
  fakten=[('bis 10 %', 'Kältemittel kann eine Klimaanlage pro Jahr auf natürlichem Weg verlieren', 'ADAC'), ('1–2 Jahre', 'empfohlener Abstand für den Klimacheck', 'ADAC'), ('R1234yf', 'ist das Kältemittel in neueren Pkw, wir haben die Station dafür', 'EU-MAC-Richtlinie')],
  faq=[('Warum riecht es muffig?', 'Feuchtigkeit am Verdampfer, Bakterien und Pilze. Desinfektion und neuer Filter helfen.'), ('Soll ich die Klima im Winter laufen lassen?', 'Ja, ab und zu. Das hält Dichtungen geschmeidig und trocknet die Luft, die Scheiben beschlagen weniger.'), ('Wie lange dauert der Service?', 'Etwa eine Stunde.')]),
'reifen': dict(h='Ihre Räder <em>wohnen</em> bei uns.', lead='Wechseln, wuchten, einlagern: Im Reifenhotel liegen Ihre Räder gewaschen und geprüft, mit Profiltiefe auf dem Etikett. Wir erinnern Sie zur Saison und montieren mit Drehmomentschlüssel nach Herstellerwert.',
  bild2='reifenhotel', bild2alt='Reifenlager mit gestapelten Radsätzen',
  schritte=[('Abnehmen', 'Räder ab, Profil und Alter (DOT-Nummer) prüfen.'), ('Waschen & wuchten', 'Saubere Räder, Unwucht weg.'), ('Montieren', 'Mit Drehmomentschlüssel, Reifendruck und RDKS anlernen.'), ('Einlagern', 'Etikett mit Profiltiefe, Platz im Reifenhotel, Erinnerung zur Saison.')],
  fakten=[('1,6 mm', 'gesetzliche Mindestprofiltiefe', '§ 36 StVZO'), ('3 / 4 mm', 'empfohlen für Sommer- bzw. Winterreifen', 'ADAC'), ('Situativ', 'Winterreifenpflicht bei Glätte, Schnee, Eis – Faustregel O bis O', '§ 2 Abs. 3a StVO')],
  faq=[('Wann ist der richtige Zeitpunkt?', 'Faustregel: Von Oktober bis Ostern Winterreifen. Bei uns bekommen Sie zwei Wochen vorher eine Nachricht.'), ('Wie alt dürfen Reifen sein?', 'Ein festes Limit gibt es nicht, aber nach etwa acht Jahren wird der Gummi hart. Wir zeigen Ihnen die DOT-Nummer.'), ('Lohnen sich Ganzjahresreifen?', 'Für wenig Kilometer im Flachland oft ja. Wir beraten ehrlich nach Ihrem Fahrprofil.')]),
'unfall-scheibe': dict(h='Rempler. Steinschlag. <em>Wieder</em> glatt.', lead='Kleine Dellen drücken wir ohne Lackieren heraus, Steinschläge harzen wir, bevor ein Riss wird. Muss die Scheibe raus, setzen wir sie ein und kalibrieren die Kamera danach direkt nebenan. Mit Versicherungen rechnen wir direkt ab.',
  bild2='delle', bild2alt='Technikerin drückt eine Delle unter der Prüflampe aus',
  schritte=[('Schaden ansehen', 'Fotos per Handy reichen für eine erste Einschätzung.'), ('Versicherung', 'Wir klären Teilkasko oder Haftpflicht direkt.'), ('Reparieren', 'Ausbeulen ohne Lack, Harz in den Steinschlag oder neue Scheibe.'), ('Kalibrieren', 'Nach Scheibentausch Kamera neu einstellen, mit Protokoll.')],
  fakten=[('2-Euro-Münze', 'Faustregel: kleinere Steinschläge außerhalb des Sichtfelds lassen sich meist reparieren', 'Werkstattpraxis'), ('Kalibrierung', 'nach Scheibentausch Pflicht, wenn die Kamera an der Scheibe sitzt', 'Herstellervorgaben'), ('Ohne Lack', 'Kleine Dellen verschwinden ohne Spachtel und Lackierung', 'Smart Repair')],
  faq=[('Zahlt die Versicherung den Steinschlag?', 'Bei Teilkasko meist ja, die Reparatur oft sogar ohne Selbstbeteiligung. Wir prüfen das für Sie.'), ('Wie schnell muss ich kommen?', 'Bald. Kälte, Hitze und Schlaglöcher machen aus einem Punkt schnell einen Riss.'), ('Lackieren Sie auch?', 'Größere Lackschäden geben wir an unseren Partner-Lackierer, Sie haben trotzdem nur uns als Ansprechpartner.')]),
}

def unterseite(n, d, t, k, b):
    c = SUB[d]
    st = ''.join(f'<li><b>{i+1:02d}</b><h3>{E(a)}</h3><p>{E(x)}</p></li>' for i, (a, x) in enumerate(c['schritte']))
    fk = ''.join(f'<div class="fakt"><b>{E(a)}</b><p>{E(x)}</p><span class="quelle">{E(q)}</span></div>' for a, x, q in c['fakten'])
    fq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in c['faq'])
    nxt = PL[n % 8]
    s = kopf(f'Platz {n} · {t} – DREHMOMENT Kfz-Meisterbetrieb', f'{t}: {k}. Freie Kfz-Meisterwerkstatt DREHMOMENT.')
    s += '<body class="unter">' + leiste() + f'''<main><section class="u-hero"><div class="u-bild">{img(b, t, eager=True)}</div><div class="u-text"><a class="zurueck" href="index.html#halle">← Zurück in die Halle</a>
<span class="platznr">{n}</span><span class="kicker">Platz {n}</span><h1>{c['h']}</h1><p>{E(c['lead'])}</p><div class="reihe"><a class="knopf" href="index.html?platz={n}#termin">Platz {n} buchen</a></div></div></section>
<section class="u-ablauf"><div class="innen"><div class="u-links"><span class="kicker">So läuft es auf Platz {n}</span><ol class="schritte">{st}</ol></div><div class="u-rechts">{minikarte(n)}<p class="mono">Hier steht Platz {n} in der Halle.</p></div></div></section>
<section class="u-bild2">{img(c['bild2'], c['bild2alt'], sizes='100vw')}</section>
<section class="u-fakten"><div class="innen"><span class="kicker">Gut zu wissen</span><div class="fakten">{fk}</div></div></section>
<section class="u-faq"><div class="innen"><span class="kicker">Häufige Fragen</span>{fq}</div></section>
<section class="u-weiter"><div class="innen"><a class="weiter" href="{nxt[1]}.html"><small>Weiterfliegen zu Platz {nxt[0]}</small><b>{E(nxt[2])}</b></a><a class="knopf" href="index.html?platz={n}#termin">Termin für Platz {n}</a></div></section></main>''' + fuss() + '</body></html>'
    return s

def karriere():
    s = kopf('Platz 9 ist frei – Karriere bei DREHMOMENT Kfz-Meisterbetrieb', 'Ausbildung Kfz-Mechatroniker:in, Jobs in der Kfz-Werkstatt, Hochvolt-Schulung. Bewerben in 60 Sekunden.')
    jobs = [('Ausbildung Kfz-Mechatroniker:in', '3,5 Jahre · Start 1. August · Schwerpunkt Pkw oder System- und Hochvolttechnik'), ('Kfz-Mechatroniker:in', 'Vollzeit · Diagnose, Mechanik, E-Auto'), ('Hochvolt-Techniker:in', 'Vollzeit · Qualifizierung zahlen wir'), ('Serviceberater:in', 'Vollzeit · Annahme, Kundenkontakt, Termine')]
    jl = ''.join(f'<li><div><h3>{E(a)}</h3><p>{E(b)}</p></div><button class="knopf hohl" data-modal="m-job">Bewerben</button></li>' for a, b in jobs)
    s += '<body class="unter">' + leiste() + f'''<main><section class="u-hero"><div class="u-bild">{img('platz9', 'Junge Crew am freien Arbeitsplatz', eager=True)}</div><div class="u-text"><a class="zurueck" href="index.html#platz-9">← Zurück in die Halle</a>
<span class="platznr">9</span><span class="kicker">Platz 9 · Karriere</span><h1>Platz 9 ist frei. <em>Für dich.</em></h1><p>Ein eigener Platz, ein eigener Werkzeugwagen, eine feste Crew. Wir bilden aus, wir zahlen Weiterbildungen, und freitags ist um 14 Uhr Feierabend.</p>
<div class="reihe"><button class="knopf" data-modal="m-job">In 60 Sekunden bewerben</button></div></div></section>
<section class="u-ablauf"><div class="innen"><div class="u-links"><span class="kicker">Was du bekommst</span><ul class="kinetik gross"><li>Eigener Werkzeugwagen</li><li>Hochvolt-Schein auf unsere Kosten</li><li>Meisterschule? Wir zahlen mit.</li><li>Freitag 14 Uhr Feierabend</li><li>Feste Crew, kein Leasing</li></ul></div>
<div class="u-rechts">{minikarte(9)}<p class="mono">Platz 9 ist der einzige leere in der Halle.</p></div></div></section>
<section class="u-bild2">{img('ausbildung', 'Auszubildende und Meister am Motorraum')}</section>
<section class="u-fakten"><div class="innen"><span class="kicker">Ausbildung in Zahlen</span><div class="fakten">
<div class="fakt"><b>25.221</b><p>neue Ausbildungsverträge Kfz-Mechatronik 2024, höchster Stand seit 20 Jahren</p><span class="quelle">ZDK, Stichtag 30.9.2024</span></div>
<div class="fakt"><b>Nr. 1</b><p>Kfz-Mechatroniker ist der häufigste Ausbildungsberuf bei jungen Männern</p><span class="quelle">Statistisches Bundesamt</span></div>
<div class="fakt"><b>6,2 %</b><p>der neuen Azubis in der Kfz-Mechatronik sind Frauen. Bei uns gern mehr.</p><span class="quelle">BIBB</span></div></div></div></section>
<section class="u-jobs"><div class="innen"><span class="kicker">Offene Plätze</span><ul class="jobs">{jl}</ul></div></section></main>''' + fuss() + '</body></html>'
    return s

def kontakt():
    s = kopf('Kontakt & Anfahrt – DREHMOMENT Kfz-Meisterbetrieb', 'Öffnungszeiten, Schlüsselbox, Hol- und Bringdienst, Anfahrt.')
    s += '<body class="unter">' + leiste() + f'''<main><section class="u-hero"><div class="u-bild">{img('annahme', 'Serviceberaterin übergibt einen Autoschlüssel an der Annahme', eager=True)}</div><div class="u-text"><a class="zurueck" href="index.html">← Zur Startseite</a>
<span class="kicker">Kontakt &amp; Anfahrt</span><h1>Die Annahme. <em>Gleich</em> neben Platz 1.</h1><p>Rufen Sie an, schreiben Sie oder werfen Sie den Schlüssel einfach in die Box. Den Rest klären wir.</p>
<div class="reihe"><a class="knopf" href="index.html#termin">Termin buchen</a></div></div></section>
<section class="u-fakten"><div class="innen"><div class="fakten">
<div class="fakt"><b>Mo–Fr</b><p>7:00–18:00 Uhr</p><span class="quelle">Sa 8:00–12:00 Uhr</span></div>
<div class="fakt"><b>24/7</b><p>Schlüsselbox an der Einfahrt. Umschlag mit Name und Telefonnummer, fertig.</p><span class="quelle">Rückruf am selben Tag</span></div>
<div class="fakt"><b>15 km</b><p>Hol- und Bringdienst: Wir holen das Auto zu Hause oder im Büro ab.</p><span class="quelle">Auf Wunsch mit Ersatzwagen</span></div></div></div></section>
<section class="u-bild2">{img('holdienst', 'Mitarbeiter übergibt einer Kundin den Schlüssel vor ihrem Haus')}</section>
<section class="u-faq"><div class="innen"><span class="kicker">Adresse</span><p class="mono gross">DREHMOMENT Kfz-Meisterbetrieb<br>Musterstraße 1 · 00000 Musterstadt<br>Telefon 0000 000000 · werkstatt@beispiel.de</p><p class="quelle">Demo-Seite: Adresse und Telefonnummer sind Platzhalter des erfundenen Betriebs.</p></div></section></main>''' + fuss() + '</body></html>'
    return s

def recht(datei, titel, text):
    return kopf(f'{titel} – DREHMOMENT', titel) + '<body class="unter">' + leiste() + f'<main><section class="u-recht"><div class="innen"><a class="zurueck" href="index.html">← Zur Startseite</a><h1>{titel}</h1>{text}</div></section></main>' + fuss() + '</body></html>'

def main():
    pages = {'index.html': startseite(), 'karriere.html': karriere(), 'kontakt.html': kontakt(),
             'impressum.html': recht('impressum', 'Impressum', '<p>Demo-Seite von Projekt EX. DREHMOMENT ist ein erfundener Kfz-Meisterbetrieb. Diese Seite zeigt, wie eine moderne Werkstatt-Webseite aussehen kann.</p><p>Angaben gemäß § 5 DDG im echten Betrieb: Name, Anschrift, Vertretungsberechtigte, Handwerkskammer, Registereintrag.</p>'),
             'datenschutz.html': recht('datenschutz', 'Datenschutz', '<p>Diese Demo-Seite setzt keine Cookies, lädt keine Schriften von fremden Servern und sendet keine Formulardaten. Schriften und Medien liegen auf demselben Server.</p>')}
    for n, d, t, k, b in PL[:8]: pages[d + '.html'] = unterseite(n, d, t, k, b)
    for f, s in pages.items(): open(os.path.join(OUT, f), 'w').write(s)
    print(len(pages), 'Seiten', VER)

if __name__ == '__main__': main()
