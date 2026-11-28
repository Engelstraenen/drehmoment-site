// ASTREIN Dreamina-Video V3 (26.11.2026). Laden: input#avjs + file_upload + (0,eval)(await avjs.files[0].text())
// Je Clip: Startbild per avff + AVff() auf „First frame“, dann AVgo(id). Klick nur bei Schalter an, Preis 0, nichts läuft im Hauptbereich.
window.AVP = {"F1": {"p": "DREHMOMENT-F1. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken FPV drone shot, no cuts, starting exactly on the first frame. The drone is already moving forward in the very first frame. 0-3 s: the drone pushes forward over the town towards the long glass skylight on the flat roof of the light-grey workshop hall and tilts down. 3-6 s: it dives steeply, the skylight fills the frame and the drone flies through an open skylight panel into the hall. 6-10 s: inside the bright hall the drone levels out high under the ceiling, revealing from above the clean workshop with work bays, cars on two-post lifts and mechanics working. 10-15 s: it glides slowly along above the bays looking straight down and ends in a calm top-down view of the whole hall. Smooth, fast but stable FPV motion, natural morning light, photorealistic, consistent architecture, no brand logos, no text."}, "F2": {"p": "DREHMOMENT-F2. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken FPV drone shot at knee height, no cuts, the drone is already flying forward in the very first frame. 0-4 s: the drone races forward and flies under the raised grey car between the two lift posts, the brake disc passes close on the left, the mechanic keeps working on the brake and glances up. 4-8 s: it exits behind the car and banks right around a car standing on a wheel alignment platform with four black camera targets clamped to its wheels and thin red laser lines on the floor. 8-15 s: it slows down and glides towards a grey everyday car with its driver door open, where a technician sits sideways in the driver seat holding a diagnostic tablet connected by a cable under the dashboard; the drone stops close beside him and hovers, looking at the tablet. Bright daylight, photorealistic, people stay in frame, no morphing, no brand logos, no text."}, "F3": {"p": "DREHMOMENT-F3. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken FPV drone shot, no cuts, the drone is already racing forward in the very first frame. 0-6 s: the drone races straight down the long tyre storage aisle, the racks full of stacked wheel sets rush past on both sides with motion blur. 6-9 s: it bursts out of the bright doorway at the end into the workshop hall. 9-15 s: it slows down and circles halfway around a white electric car with its bonnet open showing orange high-voltage cables, the car stands inside a yellow-black barrier chain, a technician in orange insulated gloves works at it. Bright daylight, photorealistic, no brand logos or badges, no text."}, "F4": {"p": "DREHMOMENT-F4. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken first-person camera flight, no cuts, the camera is already moving in the very first frame. We only see what the camera sees: the camera itself is NEVER visible, NO drone, NO quadcopter, NO aircraft anywhere in the frame. 0-5 s: the camera slowly pushes towards the five young mechanics standing around the new tool trolley in the empty work bay, they smile, one of them nods, faces stay natural and consistent. 5-8 s: the camera rises over their heads and turns towards the open roller door at the end of the hall where warm evening light falls in. 8-15 s: it glides through the roller door out onto the paved workshop forecourt right in front of the light-grey hall at golden hour, a few parked cars, where a woman in a beige coat opens the driver door of her clean grey car; the camera rises gently and ends looking over the forecourt and the low town roofs into the sunset sky. Photorealistic, no brand logos, no text."}};
window.AVgrp = () => [...document.querySelectorAll('div')].find(d => d.offsetParent && /^reference-group-[A-Za-z0-9]+$/.test(d.classList[0] || '') && !/last-frame/.test(d.className) && !d.closest('[class*=record-]') && d.getBoundingClientRect().top > innerHeight * 0.45);
window.AVrmAll = () => [...document.querySelectorAll('button[aria-label*="Remove"],div[aria-label*="Remove"]')].filter(e => e.offsetParent && !e.closest('[class*=record-]') && e.getBoundingClientRect().top > innerHeight * 0.45 && /Reference|Remove/.test(e.getAttribute('aria-label')));
window.AVlog = window.AVlog || [];
window.AVsleep = ms => new Promise(r => setTimeout(r, ms));
window.AVset = (t) => { const ta = [...document.querySelectorAll('textarea')].find(e => e.offsetParent); if (!ta) return 'NOTA'; const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set; set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); set.call(ta, t); ta.dispatchEvent(new Event('input', { bubbles: true })); return ta.value.length; };
window.AVbar = () => { const sw = [...document.querySelectorAll('[role=switch]')].find(e => e.offsetParent); if (!sw) return null; let c = sw; while (c && !/Seedance/.test(c.innerText)) c = c.parentElement; if (!c) return null; const t = c.innerText.replace(/\s+/g, ' ').trim(); return { sw, c, t, price: (t.split('Unlimited')[1] || '').trim().split(' ')[0] }; };
window.AVrej = () => (document.body.innerText.match(/run up to 1 generation/gi) || []).length;
window.AVrunning = () => [...document.querySelectorAll('*')].some(e => e.children.length === 0 && e.getBoundingClientRect().left > 400 && (/(Generating|Waiting in queue|High demand)/i.test(e.textContent || '') || /^\d{1,2}%$/.test((e.textContent || '').trim())));
window.AVhasFF = () => AVrmAll().length;
window.AVff = async () => { AVrmAll().forEach(e => e.click()); await AVsleep(800);
  const f = avff.files[0]; const dt = new DataTransfer(); dt.items.add(f); const grp = AVgrp(); const el = grp && (grp.querySelector('[class*=reference-upload]') || grp);
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(5000); return AVhasFF(); };
window.AVgo = async (id) => {
  if (AVrunning()) return 'RUNNING'; if (AVhasFF() !== 1) return 'FF ' + AVhasFF();
  AVset(AVP[id].p); await AVsleep(1000);
  const b = AVbar(); if (!b) return 'NOBAR'; if (b.sw.getAttribute('aria-checked') !== 'true') return 'SWITCH-OFF'; if (!/720P/.test(b.t)) return 'RES ' + b.t; if (!/15s/.test(b.t)) return 'DUR ' + b.t; if (!/2\.5/.test(b.t)) return 'MODEL ' + b.t; if (b.price !== '0') return 'PRICE ' + b.price;
  const g = [...b.c.querySelectorAll('button')].filter(x => x.offsetParent).pop(); if (!g || g.disabled) return 'NOBUTTON';
  const n0 = AVrej(); g.click(); await AVsleep(45000);
  if (AVrej() > n0) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return 'BUSY'; }
  const r = AVrunning() ? 'SENT' : 'UNSURE'; AVlog.push(id + ' ' + r + ' ' + new Date().toLocaleTimeString()); return r; };
'AV geladen';
// Warteschlange: je Clip eigenes Datei-Feld avff_<ID> (vorher per file_upload füllen). Startet erst, wenn nichts mehr läuft.
window.AVffFrom = async (inp) => { AVrmAll().forEach(e => e.click()); await AVsleep(800);
  const f = inp.files[0]; const dt = new DataTransfer(); dt.items.add(f); const grp = AVgrp(); const el = grp && (grp.querySelector('[class*=reference-upload]') || grp);
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(6000); return AVhasFF(); };
window.AVq = async (ids) => { const run = Date.now(); window.AVqId = run; window.AVqLog = window.AVqLog || [];
  for (const id of ids) {
    if (AVlog.some(l => l.startsWith(id + ' SENT'))) continue;
    while (window.AVqId === run) {
      if (AVrunning()) { await AVsleep(60000); continue; }
      const inp = document.getElementById('avff_' + id); if (!inp || !inp.files[0]) { AVqLog.push(id + ' NOFILE'); break; }
      const n = await AVffFrom(inp); if (n !== 1) { AVqLog.push(id + ' FF' + n); await AVsleep(60000); continue; }
      const b = AVbar(); if (b && b.sw.getAttribute('aria-checked') !== 'true') { b.sw.click(); await AVsleep(1500); }
      const r = await AVgo(id); AVqLog.push(new Date().toLocaleTimeString() + ' ' + id + ' ' + r);
      if (r === 'SENT' || r === 'UNSURE') break;
      await AVsleep(180000);
    }
    if (window.AVqId !== run) return 'replaced';
  }
  return 'all sent'; };

window.AVffOk = () => { const g = AVgrp(); const r = AVrmAll(); return r.length === 1 && g && g.contains(r[0]); };
'DM8 AV geladen ' + Object.keys(AVP).join(',');
