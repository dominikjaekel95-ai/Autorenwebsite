// Prüfung der Fassung „schwarz am Ende“ (aus pruefen2.cjs des weißen Entwurfs): Satoshi zeichnet sich, die Tinte steigt, fertig ist
// er der Rücken von vorher. Formate, Folge und Globus, Bedienung, reduzierte Bewegung, Zurück-Taste, verborgener Tab, Neubau, Kurzform,
// Vergleich mit dem Live-Stand (alle Rücken, auch Satoshi, auch pixelgenau), Konsole und CSP.
// Aufruf: node pruefen-schwarz.cjs <url-neu> <url-vorher> <bilder-ordner> [kurz]
// Kopie für die Nachbesserung vom 18. Dezember (Tinte ab 0,95 s, 0,6 s, Kante 2 px): angepasst nur die Prüfung des Tintenbeginns
// (gerechnet aus den Läufen) und der Fall „Neubau, während die Tinte steigt“ (ohne Folge, nach der Uhr, Warten auf den Neubau)
const { chromium } = require('playwright');
const [URL, VORHER, BILDER, KURZ] = process.argv.slice(2);
const ergebnis = [], fehlerAlle = [];
const ok = (bed, text) => { ergebnis.push((bed ? 'OK    ' : 'FEHLER') + ' ' + text); };
const INIT = () => {
  window.__csp = []; window.__wartete = false; window.__klassen = [];
  document.addEventListener('securitypolicyviolation', e => window.__csp.push(e.violatedDirective + ' ' + e.blockedURI));
  new MutationObserver(l => l.forEach(m => { const t = m.target; if (t.dataset && t.dataset.werk === 'satoshi' && t.classList.contains('wartet')) window.__wartete = true; m.addedNodes && m.addedNodes.forEach(n => { if (n.dataset && n.dataset.werk === 'satoshi' && n.classList.contains('wartet')) window.__wartete = true; }); })).observe(document, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] });
};
async function seite(b, vp, extra = {}) {
  const ctx = await b.newContext(Object.assign({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: 2, isMobile: !!vp.m, hasTouch: !!vp.m }, extra));
  await ctx.addInitScript(INIT);
  const p = await ctx.newPage();
  p.__fehler = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') p.__fehler.push(vp.n + ' ' + m.type() + ': ' + m.text()); });
  p.on('pageerror', e => p.__fehler.push(vp.n + ' pageerror: ' + e.message));
  return { ctx, p };
}
async function abschluss(p, name) {
  const csp = await p.evaluate(() => window.__csp).catch(() => []);
  ok(!csp.length, `${name}: keine CSP-Verletzung ${csp.length ? JSON.stringify(csp) : ''}`);
  ok(!p.__fehler.length, `${name}: keine Konsolenfehler ${p.__fehler.length ? JSON.stringify(p.__fehler) : ''}`);
  fehlerAlle.push(...p.__fehler);
}
const ruecken = p => p.evaluate(() => Array.from(document.querySelectorAll('#regalbild-flaeche .stueck')).map(x => {
  const r = x.getBoundingClientRect(), s = getComputedStyle(x), sp = x.querySelector('span');
  return { id: x.dataset.werk || 'b' + x.dataset.buch, x: +r.left.toFixed(2), y: +(r.top + scrollY).toFixed(2), w: +r.width.toFixed(2), h: +r.height.toFixed(2), bg: s.backgroundColor, farbe: s.color, kontur: s.borderTopColor, breite: s.borderTopWidth, klasse: x.className, titel: sp ? sp.textContent + '|' + getComputedStyle(sp).fontSize + '|' + getComputedStyle(sp).opacity : '' };
}));
const satoshiFertig = (p, t = 15000) => p.waitForFunction(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'); return s && !s.classList.contains('wartet') && !s.querySelector('.strich, .tinte') && !document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')); }, null, { timeout: t, polling: 50 });
// Pixelvergleich des fertigen Regals mit dem Live-Stand, mit Satoshi; dazu eigens gezählt: sein Rücken und 3 px darum
const { execFileSync } = require('child_process');
async function pixelVergleich(b, vp, pNeu, name) {
  const box = await pNeu.evaluate(() => { const f = document.getElementById('regalbild').getBoundingClientRect(), s = document.querySelector('.stueck[data-werk="satoshi"]').getBoundingClientRect(); return { x: f.x + scrollX, y: f.y + scrollY, w: f.width, h: f.height, sx: s.x - f.x, sy: s.y - f.y, sw: s.width, sh: s.height }; });
  const { ctx, p } = await seite(b, vp);
  await p.goto(VORHER + '/', { waitUntil: 'load' });
  await p.waitForTimeout(7500);
  const y = await pNeu.evaluate(() => scrollY);
  await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(400);
  await p.mouse.move(1, 1); await pNeu.mouse.move(1, 1); await p.waitForTimeout(200); await pNeu.waitForTimeout(200);
  const clip = { x: box.x, y: box.y - y, width: box.w, height: box.h };
  const a = `${BILDER}/../fix/vergleich-${name}-vorher.png`, n = `${BILDER}/../fix/vergleich-${name}-neu.png`;
  await p.screenshot({ path: a, clip }); await pNeu.screenshot({ path: n, clip });
  await ctx.close();
  const out = execFileSync('python3', ['-W', 'ignore', '-c', `
import sys
from PIL import Image, ImageChops
a, n, sx, sy, sw, sh, d = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:8])
A = Image.open(a).convert('RGB'); N = Image.open(n).convert('RGB')
D = ImageChops.difference(A, N).convert('L')
w, h = D.size
x0, y0, x1, y1 = int((sx - 3) * d), int((sy - 3) * d), int((sx + sw + 3) * d) + 1, int((sy + sh + 3) * d) + 1
k = [D.getpixel((x, y)) for y in range(h) for x in range(w)]
ks = [D.getpixel((x, y)) for y in range(h) for x in range(w) if (x0 <= x < x1 and y0 <= y < y1)]
print(sum(1 for v in k if v > 0), max(k) if k else 0, len(k), sum(1 for v in ks if v > 0), len(ks))
`, a, n, String(box.sx), String(box.sy), String(box.sw), String(box.sh), '2']).toString().trim().split(' ');
  ok(+out[0] === 0, `${vp.n}: fertiges Regal mit Satoshi pixelgleich mit dem Live-Stand (${out[0]} von ${out[2]} Gerätepixeln anders, höchstens ${out[1]}; davon an Satoshi ${out[3]} von ${out[4]})`);
}
async function vergleich(b, vp, neu) {
  const { ctx, p } = await seite(b, vp);
  await p.goto(VORHER + '/', { waitUntil: 'load' });
  await p.waitForTimeout(7500);
  if (vp.m) { await p.evaluate(() => document.getElementById('regalbild').scrollIntoView({ block: 'center' })); await p.waitForTimeout(600); }
  const alt = await ruecken(p);
  await ctx.close();
  const lage = (a, b) => Math.abs(a.x - b.x) < .02 && Math.abs(a.y - b.y) < .6 && Math.abs(a.w - b.w) < .02 && Math.abs(a.h - b.h) < .02;
  const anders = neu.filter((n, i) => { const a = alt[i]; if (!a || a.id !== n.id || !lage(a, n)) return true; return a.bg !== n.bg || a.farbe !== n.farbe || a.kontur !== n.kontur || a.breite !== n.breite || a.klasse !== n.klasse || a.titel !== n.titel; });
  ok(alt.length === neu.length && !anders.length, `${vp.n}: alle ${neu.length} Rücken, auch Satoshi, an Ort und Größe, in Farbe, Kontur, Klasse und Titel wie live${anders.length ? ' ABWEICHUNG ' + JSON.stringify(anders.map(a => [a, alt.find(x => x.id === a.id)])) : ''}`);
  const s = neu.find(x => x.id === 'satoshi');
  ok(s && s.bg === 'rgb(29, 30, 33)' && s.farbe === 'rgb(255, 254, 252)' && s.kontur === 'rgb(255, 254, 252)' && s.klasse === 'stueck eigen dunkel', `${vp.n}: Satoshi schwarz wie live (${s && s.bg}), Titel und Kontur in Papier (${s && s.farbe}, ${s && s.kontur}, ${s && s.breite}), Klasse „${s && s.klasse}“, Titel ${s && s.titel}`);
}
(async () => {
  const b = await chromium.launch();
  // ---------- Desktop: Folge, Zeichnen, fertig, Bedienung ----------
  for (const vp of [{ n: 'desktop-1440x900', w: 1440, h: 900 }, { n: 'desktop-1280x800', w: 1280, h: 800 }]) {
    const { ctx, p } = await seite(b, vp);
    await p.goto(URL + '/', { waitUntil: 'load' });
    const anfang = await p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'); return { klasse: s && s.className, folge: document.documentElement.classList.contains('folge'), da: document.getElementById('regalbild').classList.contains('da') }; });
    ok(/wartet/.test(anfang.klasse) && anfang.folge && !anfang.da, `${vp.n}: beim Laden wartet Satoshi (${anfang.klasse}), Folge läuft, Regal noch nicht da`);
    await p.waitForFunction(() => document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')), null, { timeout: 15000, polling: 10 });
    const beginn = await p.evaluate(() => { const plan = window.FSeite.folgePlan, sch = document.querySelector('#regalbild .regal-schleier'); return { jetzt: Math.round(performance.now()), regal: plan && plan.nebenbild ? plan.nebenbild.map(Math.round) : null, globus: plan && plan.globus ? plan.globus.map(Math.round) : null, da: document.getElementById('regalbild').classList.contains('da'), schleier: !!sch && /path\(evenodd/.test(sch.style.clipPath), deckkraft: document.getElementById('regalbild').getAnimations().length }; });
    // Nachbesserung 18. Dezember: die Tinte beginnt, wenn dem Strich nur noch ein Rest am Brett fehlt, und deckt das Brett, bevor er
    // dort ankommt (der Rest geht in ihr auf); dazu ihre Kante (2 px). Aus den Läufen selbst gerechnet (Zeiten, Kurve über eine
    // Probe-Animation des Browsers, Maße), nicht aus Bildern des Hauptfadens: der rechnet während der Blende des Globus mitunter
    // 0,3 s am Stück, die Läufe im Compositor laufen derweil weiter
    const T = await p.evaluate(() => {
      const s = document.querySelector('.stueck[data-werk="satoshi"]'), ti = s.querySelector('.tinte'), an = ti.getAnimations()[0];
      const al = s.querySelector('.strich.l').getAnimations()[0], ts = al.effect.getTiming(), tt = an.effect.getTiming();
      const kurve = (t, x) => { const a = new Animation(new KeyframeEffect(null, [], { duration: 1000, easing: t.easing, fill: 'both' })); a.currentTime = Math.min(1, Math.max(0, x)) * 1000; return a.effect.getComputedTiming().progress; };
      const umfang = 2 * (s.offsetWidth + s.offsetHeight), hoehe = ti.offsetHeight, kante = +(ti.offsetHeight - s.clientHeight).toFixed(2);
      const rest = t => +((1 - kurve(ts, (t - ts.delay) / ts.duration)) * umfang).toFixed(2);
      let deckt = null;
      for (let t = tt.delay; t <= tt.delay + tt.duration; t += 1) if (hoehe * kurve(tt, (t - tt.delay) / tt.duration) - kante >= .75) { deckt = t; break; }
      return { t: Math.round(tt.delay), rest: rest(tt.delay), breite: s.offsetWidth, kante, deckt, restDeckt: deckt == null ? null : rest(deckt), strichEnde: Math.round(ts.delay + ts.duration), tinteEnde: Math.round(tt.delay + tt.duration), start: Math.round(an.startTime) };
    });
    ok(beginn.schleier && !beginn.deckkraft, `${vp.n}: das Regal erscheint unter dem Schleier mit Loch über Satoshi (clip-path), die Figur selbst ohne Blende der Deckkraft`);
    // Strich klar, solange das Regal noch blass ist: rund 0,5 s nach dem Beginn der Blende (Deckkraft des Regals dann rund 0,7), nur im Fenster
    await p.waitForFunction(t => performance.now() > t, beginn.regal[0] + 480, { polling: 10 });
    const klar = await p.evaluate(() => { const r = document.querySelector('.stueck[data-werk="satoshi"]').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: Math.min(r.bottom, innerHeight) - r.y }; });
    const klarBild = `${BILDER}/../fix/klar-${vp.n}.png`;
    await p.screenshot({ path: klarBild, clip: { x: Math.floor(klar.x) - 2, y: Math.floor(klar.y) + 2, width: 6, height: Math.floor(klar.h) - 4 } });
    const dunkelst = +execFileSync('python3', ['-W', 'ignore', '-c', 'import sys\nfrom PIL import Image\nprint(min(Image.open(sys.argv[1]).convert("L").getdata()))', klarBild]).toString();
    ok(dunkelst < 45, `${vp.n}: der Strich steht in voller Tinte, während das Regal erst erscheint (dunkelster Pixel links ${dunkelst}, Tinte 30)`);
    const amGlobus = await p.evaluate(t => new Promise(r => { (function f() { if (performance.now() >= t) { const a = document.querySelector('.stueck[data-werk="satoshi"] .strich.l'); const an = a && a.getAnimations()[0]; return r(an ? +an.effect.getComputedTiming().progress.toFixed(3) : 1); } requestAnimationFrame(f); })(); }), beginn.globus[0]);
    await satoshiFertig(p);
    const ende = await p.evaluate(() => Math.round(performance.now()));
    const schleierFort = await p.evaluate(() => !document.querySelector('#regalbild .regal-schleier'));
    // Zeiten ab dem Beginn der Läufe (stift.t0, in der Folge der Beginn der Regalblende)
    const ab = x => x == null ? '-' : x;
    ok(T && T.rest > 0 && T.rest < T.breite / 2 && T.deckt != null && T.deckt < T.strichEnde, `${vp.n}: die Tinte beginnt, wenn dem Strich nur noch ein Rest am Brett fehlt (bei ${ab(T.t)} ms ab Beginn ${T.rest} px, Rücken ${T.breite} px breit), und deckt das Brett bei ${ab(T.deckt)} ms, als noch ${T.restDeckt} px fehlten, vor dem Ende des Strichs (${ab(T.strichEnde)} ms): der Rest geht in ihr auf`);
    ok(T && Math.abs(T.kante - 2) < .01, `${vp.n}: die Kante der Tinte ist ${T && T.kante} px weich (2 px, so viel wie die Kantenglättung)`);
    ok(beginn.da && amGlobus >= .8 && ende < beginn.globus[1] && schleierFort, `${vp.n}: Zeichnen beginnt mit der Blende des Regals (Regal ${JSON.stringify(beginn.regal)}), der Strich ist zu ${Math.round(amGlobus * 100)} % gezogen, wenn der Globus kommt (${beginn.globus[0]} ms), Satoshi steht bei ${ende} ms, vor dem Globus (${beginn.globus[1]} ms); Schleier fort`);
    await p.waitForTimeout(1500);
    const neu = await ruecken(p);
    await vergleich(b, vp, neu);
    await pixelVergleich(b, vp, p, vp.n);
    await p.mouse.move(5, 5);
    await p.screenshot({ path: `${BILDER}/${vp.n}-erster-bildschirm.png` });
    const fig = await p.$('#regalbild');
    await fig.screenshot({ path: `${BILDER}/${vp.n}-regal-fertig.png` });
    if (KURZ) { await abschluss(p, vp.n); await ctx.close(); continue; }
    // Zeigen
    const sat = await p.$('.stueck[data-werk="satoshi"]');
    const sb = await sat.boundingBox();
    await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2);
    await p.waitForTimeout(200);
    const zeigen = await p.evaluate(() => ({ name: document.getElementById('regal-name').hidden ? null : document.getElementById('regal-name').textContent, schatten: getComputedStyle(document.querySelector('.stueck[data-werk="satoshi"]')).boxShadow }));
    ok(zeigen.name === 'Satoshi' && /inset/.test(zeigen.schatten), `${vp.n}: Zeigen: Name „${zeigen.name}“ über dem Rücken, Kontur ${zeigen.schatten}`);
    await fig.screenshot({ path: `${BILDER}/${vp.n}-satoshi-zeigen.png` });
    // Herausziehen
    await p.mouse.click(sb.x + sb.width / 2, sb.y + sb.height / 2);
    await p.waitForTimeout(400);
    const offen = await p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'); return { klasse: s.className, versatz: s.getBoundingClientRect().top, zeile: document.getElementById('regal-zeile').textContent.trim() }; });
    ok(/ist-offen/.test(offen.klasse) && Math.abs(sb.y - offen.versatz - 12) < .6 && /Satoshi/.test(offen.zeile), `${vp.n}: Klick zieht Satoshi 12 px heraus (${(sb.y - offen.versatz).toFixed(2)} px), Buchzeile: „${offen.zeile.slice(0, 90)}…“`);
    await p.mouse.move(5, 5);
    await p.waitForTimeout(200);
    await fig.screenshot({ path: `${BILDER}/${vp.n}-satoshi-herausgezogen.png` });
    await p.mouse.click(sb.x + sb.width / 2, sb.y + sb.height / 2 - 12);
    await p.waitForTimeout(400);
    const zu = await p.evaluate(() => ({ klasse: document.querySelector('.stueck[data-werk="satoshi"]').className, zeile: document.getElementById('regal-zeile').textContent.trim() }));
    ok(!/ist-offen/.test(zu.klasse), `${vp.n}: zweiter Klick stellt ihn zurück (${zu.klasse})`);
    // Fokus mit der Tastatur
    await p.mouse.click(vp.w - 5, vp.h - 5);
    await p.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
    let n = 0;
    for (; n < 40; n++) { await p.keyboard.press('Tab'); if (await p.evaluate(() => document.activeElement && document.activeElement.matches('.stueck[data-werk="satoshi"]'))) break; }
    await p.waitForTimeout(200);
    const fokus = await p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'); return { sichtbar: s.matches(':focus-visible'), umriss: getComputedStyle(s).outlineStyle + ' ' + getComputedStyle(s).outlineWidth, name: document.getElementById('regal-name').hidden ? null : document.getElementById('regal-name').textContent }; });
    ok(fokus.sichtbar && fokus.name === 'Satoshi', `${vp.n}: Tab erreicht Satoshi nach ${n + 1} Schritten, Fokusring ${fokus.umriss}, Name „${fokus.name}“`);
    await fig.screenshot({ path: `${BILDER}/${vp.n}-satoshi-fokus.png` });
    await p.keyboard.press('ArrowRight');
    const pfeil = await p.evaluate(() => document.activeElement && document.activeElement.dataset.werk);
    ok(pfeil === 'ursprung-1', `${vp.n}: Pfeil rechts geht zu ${pfeil}`);
    await p.keyboard.press('ArrowLeft');
    await p.keyboard.press('Enter');
    await p.waitForTimeout(400);
    const taste = await p.evaluate(() => document.querySelector('.stueck[data-werk="satoshi"]').className);
    ok(/ist-offen/.test(taste), `${vp.n}: Eingabetaste zieht heraus (${taste})`);
    await fig.screenshot({ path: `${BILDER}/${vp.n}-satoshi-fokus-herausgezogen.png` });
    await p.keyboard.press('Escape');
    await p.waitForTimeout(300);
    ok(!/ist-offen/.test(await p.evaluate(() => document.querySelector('.stueck[data-werk="satoshi"]').className)), `${vp.n}: Escape stellt zurück`);
    // Werkverzeichnis-Kopplung fehlt im Platzhalter; Anker #satoshi
    await abschluss(p, vp.n);
    await ctx.close();
  }
  // ---------- Telefon und Tablet: Zeichnen beim Hinrollen ----------
  for (const vp of [{ n: 'telefon-393x852', w: 393, h: 852, m: true }, { n: 'telefon-360x740', w: 360, h: 740, m: true }, { n: 'tablet-768x1024', w: 768, h: 1024, m: true }]) {
    const { ctx, p } = await seite(b, vp);
    await p.goto(URL + '/', { waitUntil: 'load' });
    await p.waitForTimeout(6500);
    const vor = await p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'), r = s.getBoundingClientRect(); return { klasse: s.className, oben: Math.round(r.top), H: innerHeight, da: document.getElementById('regalbild').classList.contains('da') }; });
    ok(vor.oben > vor.H ? /wartet/.test(vor.klasse) : true, `${vp.n}: Regal unter dem ersten Bildschirm (Rücken oben bei ${vor.oben} px, Fenster ${vor.H} px), Regal da: ${vor.da}, Satoshi wartet: ${/wartet/.test(vor.klasse)}`);
    // Langsam hinrollen wie mit dem Finger
    const ziel = await p.evaluate(() => { const r = document.querySelector('.stueck[data-werk="satoshi"]').getBoundingClientRect(); return Math.round(r.top + scrollY - innerHeight / 2 + r.height / 2); });
    let gestartet = null;
    for (let y = 0; y <= ziel; y += 60) {
      await p.evaluate(y => window.scrollTo(0, y), Math.min(y, ziel));
      await p.waitForTimeout(40);
      if (gestartet == null && await p.evaluate(() => document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')))) gestartet = await p.evaluate(() => { const r = document.querySelector('.stueck[data-werk="satoshi"]').getBoundingClientRect(); return { oben: Math.round(r.top), unten: Math.round(r.bottom), H: innerHeight }; });
    }
    await p.evaluate(y => window.scrollTo(0, y), ziel);
    await p.waitForTimeout(500);
    const regalBox = await (await p.$('#regalbild')).boundingBox();
    await p.screenshot({ path: `${BILDER}/${vp.n}-zeichnet.png`, clip: { x: 0, y: regalBox.y - 8, width: vp.w, height: regalBox.height + 16 } });
    await satoshiFertig(p);
    ok(!!gestartet, `${vp.n}: Zeichnen beginnt beim Hinrollen, als der Rücken bei ${gestartet && gestartet.oben}–${gestartet && gestartet.unten} px stand (Fenster ${gestartet && gestartet.H} px), und endet`);
    await p.waitForTimeout(400);
    const neu = await ruecken(p);
    await vergleich(b, vp, neu);
    await pixelVergleich(b, vp, p, vp.n);
    await p.screenshot({ path: `${BILDER}/${vp.n}-regal-fertig.png`, clip: { x: 0, y: regalBox.y - 8, width: vp.w, height: regalBox.height + 16 } });
    await p.screenshot({ path: `${BILDER}/${vp.n}-bildschirm.png` });
    if (!KURZ) {
      const sb = await (await p.$('.stueck[data-werk="satoshi"]')).boundingBox();
      await p.touchscreen.tap(sb.x + sb.width / 2, sb.y + sb.height / 2);
      await p.waitForTimeout(500);
      const offen = await p.evaluate(() => ({ klasse: document.querySelector('.stueck[data-werk="satoshi"]').className, zeile: document.getElementById('regal-zeile').textContent.trim() }));
      ok(/ist-offen/.test(offen.klasse) && /Satoshi/.test(offen.zeile), `${vp.n}: Tipp zieht Satoshi heraus, Buchzeile „${offen.zeile.slice(0, 70)}…“`);
      const rb = await (await p.$('#regalbild')).boundingBox();
      await p.screenshot({ path: `${BILDER}/${vp.n}-satoshi-herausgezogen.png`, clip: { x: 0, y: rb.y - 8, width: vp.w, height: rb.height + 16 } });
    }
    await abschluss(p, vp.n);
    await ctx.close();
  }
  if (!KURZ) {
    // ---------- Telefon: Tipp während des Zeichnens ----------
    {
      const vp = { n: 'telefon-eilen', w: 393, h: 852, m: true };
      const { ctx, p } = await seite(b, vp);
      await p.goto(URL + '/', { waitUntil: 'load' });
      await p.waitForTimeout(6500);
      await p.evaluate(() => document.querySelector('.stueck[data-werk="satoshi"]').scrollIntoView({ block: 'center' }));
      await p.waitForFunction(() => document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')), null, { timeout: 5000, polling: 10 });
      await p.waitForTimeout(300);
      const sb = await (await p.$('.stueck[data-werk="satoshi"]')).boundingBox();
      const t0 = Date.now();
      await p.touchscreen.tap(sb.x + sb.width / 2, sb.y + sb.height / 2);
      await satoshiFertig(p, 3000);
      const dauer = Date.now() - t0;
      const offen = await p.evaluate(() => document.querySelector('.stueck[data-werk="satoshi"]').className);
      ok(dauer < 700 && /ist-offen/.test(offen), `${vp.n}: Tipp mitten im Zeichnen: fertig nach ${dauer} ms, herausgezogen (${offen})`);
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Neubau mitten im Zeichnen (Fenster schmaler) ----------
    {
      const vp = { n: 'desktop-neubau', w: 1440, h: 900 };
      const { ctx, p } = await seite(b, vp);
      await p.goto(URL + '/', { waitUntil: 'load' });
      await p.waitForFunction(() => document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]') && a.currentTime > a.effect.getComputedTiming().delay + 300), null, { timeout: 15000, polling: 10 });
      const zeit = () => p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'), a = s && s.querySelector('.strich.l'), an = a && a.getAnimations()[0]; return { t: an ? Math.round(an.currentTime) : null, klasse: s.className, w: s.style.width, el: a ? (window.__alt === a ? 'alt' : (window.__alt = a, 'neu')) : null }; });
      const vorher = await zeit();
      await p.setViewportSize({ width: 1300, height: 900 });
      await p.waitForTimeout(220);
      const nachher = await zeit();
      await satoshiFertig(p);
      ok(nachher.t >= vorher.t + 150 && nachher.el === 'neu' && /wartet/.test(nachher.klasse), `${vp.n}: neu gebaut (Breite ${vorher.w} → ${nachher.w}, neue Striche) zeichnet er an derselben Stelle weiter (Lauf ${vorher.t} → ${nachher.t} ms) und endet`);
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Neubau, während die Tinte steigt ----------
    /* Nachbesserung: die Tinte läuft nur noch 0,6 s. In der Folge rechnet der Hauptfaden um ihren Beginn rund 0,35 s am Stück (Globus),
       dazu wartet der Neubau der Seite 140 ms nach dem Ziehen des Fensters: er käme erst nach ihrem Ende. Darum hier ohne Folge: im
       Hintergrund geladen, dann sichtbar (wie „verborgen“ unten), das Fenster nach der Uhr des Prüfprogramms 300 ms vor dem Beginn
       der Tinte schmaler ziehen (der Neubau braucht hier rund 0,55 s) und auf ihn warten (neue Tinte im Rücken) */
    {
      const vp = { n: 'desktop-neubau-tinte', w: 1440, h: 900 };
      const ctx = await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: 2 });
      await ctx.addInitScript(() => { window.__hidden = true; Object.defineProperty(Document.prototype, 'hidden', { configurable: true, get: () => window.__hidden }); Object.defineProperty(Document.prototype, 'visibilityState', { configurable: true, get: () => window.__hidden ? 'hidden' : 'visible' }); });
      await ctx.addInitScript(INIT);
      const p = await ctx.newPage(); p.__fehler = [];
      p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') p.__fehler.push(vp.n + ' ' + m.type() + ': ' + m.text()); });
      p.on('pageerror', e => p.__fehler.push(vp.n + ' pageerror: ' + e.message));
      await p.goto(URL + '/', { waitUntil: 'load' });
      await p.waitForTimeout(3000);
      await p.evaluate(() => { window.__hidden = false; document.dispatchEvent(new Event('visibilitychange')); });
      await p.waitForFunction(() => { const t = document.querySelector('.stueck[data-werk="satoshi"] .tinte'), a = t && t.getAnimations()[0]; return !!a; }, null, { timeout: 5000, polling: 10 });
      const plan = await p.evaluate(() => { const a = document.querySelector('.stueck[data-werk="satoshi"] .tinte').getAnimations()[0]; return { jetzt: performance.now(), tinteAb: a.startTime + a.effect.getTiming().delay }; });
      const zeit = () => p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'), t = s && s.querySelector('.tinte'), an = t && t.getAnimations()[0]; return { t: an ? Math.round(an.currentTime) : null, weg: an ? +an.effect.getComputedTiming().progress.toFixed(3) : null, klasse: s.className, w: s.style.width, el: t ? (window.__altT === t ? 'alt' : (window.__altT = t, 'neu')) : null }; });
      await new Promise(r => setTimeout(r, Math.max(0, plan.tinteAb - plan.jetzt - 300)));
      const vorher = await zeit();
      await p.setViewportSize({ width: 1100, height: 900 });
      await p.waitForFunction(() => { const t = document.querySelector('.stueck[data-werk="satoshi"] .tinte'); return !t || t !== window.__altT; }, null, { timeout: 3000, polling: 10 });
      const nachher = await zeit();
      await satoshiFertig(p);
      const k = await p.evaluate(() => document.querySelector('.stueck[data-werk="satoshi"]').className);
      ok(nachher.t >= vorher.t + 100 && nachher.weg > 0 && nachher.weg < 1 && nachher.el === 'neu' && /wartet/.test(nachher.klasse) && k === 'stueck eigen dunkel', `${vp.n}: neu gebaut, während die Tinte steigt (Breite ${vorher.w} → ${nachher.w}), steigt sie an derselben Stelle weiter (Lauf ${vorher.t} → ${nachher.t} ms, Weg ${vorher.weg} → ${nachher.weg}) und endet (${k})`);
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Reduzierte Bewegung ----------
    for (const vp of [{ n: 'reduziert-1440x900', w: 1440, h: 900 }, { n: 'reduziert-393x852', w: 393, h: 852, m: true }]) {
      const { ctx, p } = await seite(b, vp, { reducedMotion: 'reduce' });
      await p.goto(URL + '/', { waitUntil: 'load' });
      await p.waitForTimeout(1500);
      if (vp.m) { await p.evaluate(() => document.getElementById('regalbild').scrollIntoView({ block: 'center' })); await p.waitForTimeout(400); }
      const r = await p.evaluate(() => ({ wartete: window.__wartete, klasse: document.querySelector('.stueck[data-werk="satoshi"]').className, laeufe: document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')).length, folge: document.documentElement.classList.contains('folge') }));
      ok(!r.wartete && !r.laeufe && !r.folge && r.klasse === 'stueck eigen dunkel', `${vp.n}: Satoshi steht gleich ganz da, schwarz (${r.klasse}), wartete nie, keine Läufe`);
      const box = await (await p.$('#regalbild')).boundingBox();
      await p.screenshot({ path: `${BILDER}/${vp.n}-regal.png`, clip: { x: vp.m ? 0 : box.x - 8, y: box.y - 8, width: vp.m ? vp.w : box.width + 16, height: box.height + 16 } });
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Zurück-Taste: nach dem Zeichnen und mitten in der Folge ----------
    for (const fall of ['fertig', 'frueh']) {
      const vp = { n: 'zurueck-' + fall, w: 1440, h: 900 };
      const { ctx, p } = await seite(b, vp);
      await p.goto(URL + '/', { waitUntil: 'load' });
      if (fall === 'fertig') await satoshiFertig(p); else await p.waitForTimeout(800);
      await p.goto(URL + '/vita', { waitUntil: 'load' });
      await p.waitForTimeout(500);
      await p.goBack({ waitUntil: 'load' });
      await p.waitForTimeout(300);
      const r = await p.evaluate(() => ({ wartete: window.__wartete, zurueck: document.documentElement.classList.contains('zurueck'), klasse: document.querySelector('.stueck[data-werk="satoshi"]').className, nav: performance.getEntriesByType('navigation')[0].type }));
      const sofort = r.klasse === 'stueck eigen dunkel';
      ok(sofort, `${vp.n}: nach der Zurück-Taste steht Satoshi sofort ganz da (${r.klasse}; Navigation ${r.nav}, .zurueck ${r.zurueck}, wartete in dieser Seite ${r.wartete})`);
      if (fall === 'frueh') { const box = await (await p.$('#regalbild')).boundingBox(); await p.screenshot({ path: `${BILDER}/zurueck-regal.png`, clip: { x: box.x - 8, y: box.y - 8, width: box.width + 16, height: box.height + 16 } }); }
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Tab im Hintergrund geladen (Befund 3): im ersten Bildschirm zeichnet er sich beim Sichtbarwerden, ohne Rollen ----------
    for (const [w, h] of [[1440, 900], [1280, 800], [1366, 768]]) {
      const vp = { n: `verborgen-${w}x${h}`, w, h };
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
      await ctx.addInitScript(() => { window.__hidden = true; Object.defineProperty(Document.prototype, 'hidden', { configurable: true, get: () => window.__hidden }); Object.defineProperty(Document.prototype, 'visibilityState', { configurable: true, get: () => window.__hidden ? 'hidden' : 'visible' }); });
      await ctx.addInitScript(INIT);
      const p = await ctx.newPage(); p.__fehler = [];
      p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') p.__fehler.push(vp.n + ' ' + m.type() + ': ' + m.text()); });
      p.on('pageerror', e => p.__fehler.push(vp.n + ' pageerror: ' + e.message));
      await p.goto(URL + '/', { waitUntil: 'load' });
      await p.waitForTimeout(3000);
      const vor = await p.evaluate(() => ({ folge: document.documentElement.classList.contains('folge'), k: document.querySelector('.stueck[data-werk="satoshi"]').className }));
      await p.evaluate(() => { window.__hidden = false; document.dispatchEvent(new Event('visibilitychange')); });
      const t0 = Date.now();
      await satoshiFertig(p, 5000).catch(() => {});
      const nach = await p.evaluate(() => { const s = document.querySelector('.stueck[data-werk="satoshi"]'), r = s.getBoundingClientRect(); return { k: s.className, oben: Math.round(r.top), unten: Math.round(r.bottom), H: innerHeight, y: scrollY }; });
      ok(/wartet/.test(vor.k) && !vor.folge && !/wartet/.test(nach.k) && nach.y === 0, `${vp.n}: verborgen geladen wartet er (${vor.k}), sichtbar zeichnet er sich ohne Rollen in ${Date.now() - t0} ms (Rücken ${nach.oben}–${nach.unten} px, Fenster ${nach.H} px)`);
      await abschluss(p, vp.n);
      await ctx.close();
    }
    // ---------- Kurzform der Folge (Verweis von einer Seite der Website) ----------
    {
      const vp = { n: 'kurzform-1440x900', w: 1440, h: 900 };
      const { ctx, p } = await seite(b, vp);
      await p.goto(URL + '/vita', { waitUntil: 'load' });
      await p.waitForTimeout(600);
      await p.evaluate(() => { const a = [...document.querySelectorAll('a')].find(x => /^\/(index(\.html)?)?$/.test(new URL(x.href).pathname)); a.click(); });
      await p.waitForURL(u => /\/$/.test(u.pathname || String(u)), { timeout: 5000 }).catch(() => {});
      await p.waitForFunction(() => document.getAnimations().some(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.stueck[data-werk="satoshi"]')), null, { timeout: 15000, polling: 10 });
      const t = await p.evaluate(() => ({ jetzt: performance.now(), aufruf: FSeite.AUFRUF, plan: FSeite.folgePlan }));
      await satoshiFertig(p);
      const ende = await p.evaluate(() => performance.now());
      ok(t.aufruf === 'kurz' && ende - t.jetzt > 1000 && ende - t.jetzt < 1700 && ende < t.plan.globus[1], `${vp.n}: Kurzform (${t.aufruf}): Satoshi zeichnet sich in ${Math.round(ende - t.jetzt)} ms (0,7-fach), fertig vor dem Globus (${Math.round(ende)} < ${Math.round(t.plan.globus[1])} ms)`);
      await abschluss(p, vp.n);
      await ctx.close();
    }
  }
  await b.close();
  console.log(ergebnis.join('\n'));
  console.log(ergebnis.filter(x => x.startsWith('FEHLER')).length ? 'NICHT BESTANDEN' : 'ALLES BESTANDEN');
})().catch(e => { console.log(ergebnis.join('\n')); console.error(e); process.exit(1); });
