#!/usr/bin/env node
/* Verschlüsselt einen Brief der Briefe an Juliet für seine Seite (ab Teil I; Dominik, 2. Dezember 2026: „Dann können wir es gerne
   mit Passwort lösen“). Das Repository ist öffentlich: in ihm steht nur der verschlüsselte Brief, nie der Klartext und nie das
   Passwort. Die Seite entschlüsselt ihn im Browser, wenn jemand das Passwort eingibt (WebCrypto, ohne fremde Bibliothek).

   Aufruf (Node 22, ohne Pakete, aus einem beliebigen Ordner):
     node website-c/werkzeuge/brief-verschluesseln.cjs <bruchstueck.html> <seite.html>
         verschlüsselt das Bruchstück und schreibt es in die Seite (der alte Inhalt dort fällt weg); danach entschlüsselt es zur
         Probe und vergleicht
     node website-c/werkzeuge/brief-verschluesseln.cjs --pruefen <bruchstueck.html> <seite.html>
         schreibt nichts: entschlüsselt, was in der Seite steht, und vergleicht es mit dem Bruchstück

   Das Passwort kommt nur aus der Umgebungsvariable BRIEF_PASSWORT, nie aus einer Datei oder dem Aufruf. So bleibt es auch aus dem
   Verlauf der Shell:
     read -rs BRIEF_PASSWORT && export BRIEF_PASSWORT        (Passwort tippen, Enter; es erscheint nicht)
     node website-c/werkzeuge/brief-verschluesseln.cjs ~/briefe/teil-1/bruchstueck.html website-c/briefe-an-juliet-teil-1.html
     unset BRIEF_PASSWORT
   Leerraum am Anfang und Ende des Passworts zählt nicht (die Seite schneidet ihn ebenso ab), Groß- und Kleinschreibung zählt.

   Einen Brief neu verschlüsseln (eine neue Fassung des Texts, ein neues Passwort):
     1. Das Bruchstück außerhalb des Repositorys bearbeiten. Liegt es im Repository, bricht das Werkzeug ab, ehe es etwas liest.
        Es ist ein Stück HTML ohne Gerüst: <p class="anrede">, je Absatz <p class="absatz">, <p class="gruss">,
        <p class="unterschrift">, dazu die Randzeichnungen als <figure class="rand" data-zu="…" aria-hidden="true"> mit einer
        Spanne <span class="anker" data-anker="…"> um die Wendung, neben der sie stehen (so beschrieben im Stil und im Skript der
        Seite). Kein <script>, keine Ereignis-Attribute (onclick=), kein javascript: (verbietet die Content-Security-Policy; das
        Werkzeug bricht dann ab).
     2. Den Aufruf oben ausführen. Jedes Mal entstehen neues Salz und ein neuer IV; die Seite ändert sich also auch bei
        gleichem Text, und mit ihr nichts sonst (das JSON ist kein Skript, die Hashes der CSP bleiben).
     3. Bauen und prüfen wie immer (python3 website-c/werkzeuge/veroeffentlichen.py; docs/todo.md).
   Wer das Passwort ändert, muss jeden Brief, der es nutzt, neu verschlüsseln; das alte öffnet ihn dann nicht mehr.

   Das Verfahren: PBKDF2 mit SHA-256 und ITERATIONEN Durchläufen über das Passwort (UTF-8, Unicode-Form NFC) und 16 Byte Salz
   ergibt einen Schlüssel für AES-256-GCM; verschlüsselt wird das Bruchstück (UTF-8) mit einem IV von 12 Byte, die Prüfsumme von
   GCM hängt an den Daten (so meldet die Seite ein falsches Passwort, statt Unsinn zu zeigen). In die Seite kommt zwischen
   <script type="application/json" id="brief-geheim"> und </script> genau ein JSON-Objekt:
     {"v":1,"kdf":"PBKDF2-SHA256","iter":600000,"salz":"<Base64>","iv":"<Base64>","daten":"<Base64>"}
   Ein <script type="application/json"> wird nicht ausgeführt: er braucht keinen Hash in der CSP, der Bau prüft nur seine Form. */
'use strict';
const fs = require('fs');
const path = require('path');

const ITERATIONEN = 600000;
const SALZ = 16;
const IV = 12;
const REPO = path.resolve(__dirname, '..', '..');
const GEHEIM = /(<script type="application\/json" id="brief-geheim">)([\s\S]*?)(<\/script>)/g;
const subtle = globalThis.crypto && globalThis.crypto.subtle;

function abbruch(text) {
  console.error('brief-verschluesseln.cjs: ' + text);
  process.exit(1);
}

function echt(p) {
  try { return fs.realpathSync(p); } catch (e) { return path.resolve(p); }
}

function passwort() {
  const roh = process.env.BRIEF_PASSWORT;
  if (roh == null) abbruch('BRIEF_PASSWORT ist nicht gesetzt. Das Passwort kommt nur aus dieser Umgebungsvariable (read -rs BRIEF_PASSWORT && export BRIEF_PASSWORT)');
  const pw = roh.normalize('NFC').trim();
  if (!pw) abbruch('BRIEF_PASSWORT ist leer');
  return pw;
}

function bruchstueckLesen(datei) {
  const p = echt(datei);
  const repo = echt(REPO);
  if (p === repo || p.startsWith(repo + path.sep)) {
    abbruch(`${datei} liegt im Repository (${repo}), das öffentlich ist. Der Klartext gehört nicht hinein: das Bruchstück außerhalb ablegen`);
  }
  if (!fs.existsSync(p) || !fs.statSync(p).isFile()) abbruch(`${datei} gibt es nicht`);
  const text = fs.readFileSync(p, 'utf8');
  if (!text.trim()) abbruch(`${datei} ist leer`);
  if (/<script\b/i.test(text)) abbruch(`${datei} enthält <script>; der Brief bringt keine Skripte mit`);
  if (/<[a-z][^>]*\son[a-z]+\s*=/i.test(text)) abbruch(`${datei} enthält ein Ereignis-Attribut (on…=); das verbietet die CSP`);
  if (/(?:href|src|action|xlink:href)\s*=\s*["']?\s*javascript:/i.test(text)) abbruch(`${datei} enthält javascript:; das verbietet die CSP`);
  return text;
}

function seiteLesen(datei) {
  if (!fs.existsSync(datei)) abbruch(`${datei} gibt es nicht`);
  const html = fs.readFileSync(datei, 'utf8');
  const treffer = html.match(GEHEIM) || [];
  if (treffer.length !== 1) {
    abbruch(`${datei}: <script type="application/json" id="brief-geheim"> … </script> steht ${treffer.length}-mal da, nicht genau einmal (das Tag auch nicht in Kommentaren nennen)`);
  }
  return html;
}

const b64 = u => Buffer.from(u).toString('base64');
const aus64 = s => new Uint8Array(Buffer.from(s, 'base64'));

async function schluessel(pw, salz, iter, nutzung) {
  const basis = await subtle.importKey('raw', new TextEncoder().encode(pw), 'PBKDF2', false, ['deriveKey']);
  return subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: salz, iterations: iter }, basis,
    { name: 'AES-GCM', length: 256 }, false, [nutzung]);
}

async function verschluesseln(pw, klartext) {
  const salz = globalThis.crypto.getRandomValues(new Uint8Array(SALZ));
  const iv = globalThis.crypto.getRandomValues(new Uint8Array(IV));
  const k = await schluessel(pw, salz, ITERATIONEN, 'encrypt');
  const daten = new Uint8Array(await subtle.encrypt({ name: 'AES-GCM', iv }, k, new TextEncoder().encode(klartext)));
  return { v: 1, kdf: 'PBKDF2-SHA256', iter: ITERATIONEN, salz: b64(salz), iv: b64(iv), daten: b64(daten) };
}

function geheimLesen(html, datei) {
  GEHEIM.lastIndex = 0;
  const m = GEHEIM.exec(html);
  let g;
  try { g = JSON.parse(m[2]); } catch (e) { abbruch(`${datei}: das JSON in brief-geheim ist ungültig (${e.message})`); }
  const form = g && g.v === 1 && g.kdf === 'PBKDF2-SHA256' && Number.isInteger(g.iter) && g.iter >= ITERATIONEN
    && [g.salz, g.iv, g.daten].every(s => typeof s === 'string' && /^[A-Za-z0-9+/]+=*$/.test(s))
    && aus64(g.salz).length === SALZ && aus64(g.iv).length === IV;
  if (!form) abbruch(`${datei}: brief-geheim hat nicht die Form {"v":1,"kdf":"PBKDF2-SHA256","iter":≥${ITERATIONEN},"salz","iv","daten"}`);
  return g;
}

async function entschluesseln(pw, g) {
  const k = await schluessel(pw, aus64(g.salz), g.iter, 'decrypt');
  try {
    return new TextDecoder('utf-8', { fatal: true }).decode(await subtle.decrypt({ name: 'AES-GCM', iv: aus64(g.iv) }, k, aus64(g.daten)));
  } catch (e) {
    return null;
  }
}

async function main() {
  if (!subtle) abbruch('WebCrypto fehlt (Node 22 oder neuer nötig)');
  const args = process.argv.slice(2);
  const pruefen = args[0] === '--pruefen';
  const rest = pruefen ? args.slice(1) : args;
  if (rest.length !== 2 || rest.some(a => a.startsWith('-'))) {
    abbruch('Aufruf: BRIEF_PASSWORT=… node website-c/werkzeuge/brief-verschluesseln.cjs [--pruefen] <bruchstueck.html> <seite.html>');
  }
  const [bruchDatei, seiteDatei] = rest;
  const pw = passwort();
  const klartext = bruchstueckLesen(bruchDatei);
  let html = seiteLesen(seiteDatei);

  if (!pruefen) {
    const g = await verschluesseln(pw, klartext);
    const json = JSON.stringify(g);
    GEHEIM.lastIndex = 0;
    html = html.replace(GEHEIM, (m, auf, alt, zu) => auf + json + zu);
    fs.writeFileSync(seiteDatei, html, 'utf8');
    html = seiteLesen(seiteDatei);
  }
  const g = geheimLesen(html, seiteDatei);
  const probe = await entschluesseln(pw, g);
  if (probe === null) abbruch(`${seiteDatei}: mit diesem Passwort lässt sich der Brief nicht öffnen`);
  if (probe !== klartext) abbruch(`${seiteDatei}: der entschlüsselte Brief ist nicht das Bruchstück ${bruchDatei}`);
  const groesse = Buffer.byteLength(klartext, 'utf8');
  console.log((pruefen ? 'Geprüft' : 'Verschlüsselt') + `: ${seiteDatei} (brief-geheim, ${g.daten.length} Zeichen Base64 aus ${groesse} Bytes; `
    + `PBKDF2-SHA256 mit ${g.iter} Durchläufen, AES-256-GCM). Probe: entschlüsselt gleich dem Bruchstück.`);
}

main().catch(e => abbruch(e && e.message ? e.message : String(e)));
