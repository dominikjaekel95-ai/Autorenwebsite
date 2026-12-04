#!/usr/bin/env python3
"""Baut aus website-c/ (Version C) die Fassung für einen eigenen privaten claude.ai-Link (ein Artefakt aus mehreren Dateien).
A und B behalten ihre Links; dies ist die Fassung von werkzeuge/artefakt.py aus Version B für website-c/, ohne den Abgleich
der Daten mit Version A (C hat eigene Textänderungen in daten/inhalt.js und daten/buecher.js und dazu daten/fluesse.js).

Aufruf (aus einem beliebigen Ordner):
  python3 website-c/werkzeuge/artefakt.py <zielordner>

Der Zielordner wird neu angelegt; liegt dort schon ein früherer Bau (ein Ordner mit index.html), wird er ersetzt.

Was der Bau tut:
  - Er kopiert website-c/ in den Zielordner, ohne werkzeuge/, README.md, versteckte Dateien, ohne 404.html und vercel.json (die
    gehören nur zur Veröffentlichung bei Vercel, siehe werkzeuge/veroeffentlichen.py) und ohne Bilder aus bilder/, auf die
    keine Seite, kein Skript und kein Stil verweist (etwa bilder/vorschau.jpg, das erst die Veröffentlichung einträgt). Schriften (schrift/, mit den Lizenzen) und Bibliotheken (lib/)
    gehen mit, die Seiten laden nichts von fremden Servern.
  - Aus HTML, CSS und den eigenen Skripten (nicht aus lib/, dort stehen die Lizenzen) entfernt er alle Kommentare, auch die
    in <script> und <style> der Seiten. Ausgeliefert wird nur, was zur Seite gehört. Die übrigen Dateien bleiben Byte für Byte
    gleich.
  - Die Hauptseite (index.html; mit --hauptseite die dort genannte Seite, unten) bettet claude.ai selbst in ein Gerüst aus
    <!doctype html>, <head> und <body> mit
    Zeichensatz und Viewport. Sie verliert deshalb ihr eigenes Gerüst: <!doctype>, <html>, <head>, <meta charset>, </head>,
    <body>, </body> und </html> fallen weg. Oben stehen danach nur Titel, Meta-Angaben, Links und Stil, dann der Inhalt
    und die Skripte, in derselben Reihenfolge wie vorher.
  - Was am <html> und am <body> stand, setzt ein kleines Skript: ganz oben die Sprache (document.documentElement.lang,
    davon hängt die Silbentrennung ab), an der Stelle des alten <body> dessen Klassen (mit-globus; ohne das Gerüst von
    claude.ai bekommt sie <html>).
  - Die übrigen Seiten liefert claude.ai unverändert aus; sie behalten ihr Gerüst.
  - Im Datenschutz steht der Absatz zur Auftragsverarbeitung in der Fassung, die TARIF in werkzeuge/veroeffentlichen.py wählt
    (Runde 6, S8), wie in der Veröffentlichung; solange TARIF None ist, beide Fassungen mit der Markierung davor. Die Verweise
    behalten .html (nur die Veröffentlichung bei Vercel hat Adressen ohne Endung), strukturierte Daten, Canonical und Open
    Graph schreibt nur die Veröffentlichung.

Zwei Ausgaben (27. Oktober), wie in der Veröffentlichung (werkzeuge/veroeffentlichen.py, AUSGABE; dort steht, was jede enthält):
  python3 website-c/werkzeuge/artefakt.py <zielordner>                 die Ausgabe, die AUSGABE in veroeffentlichen.py nennt
                                                                        (seit dem 27. Oktober 'platzhalter', solange die Website
                                                                        offline ist)
  python3 website-c/werkzeuge/artefakt.py --platzhalter <zielordner>   der Platzhalter: index.html mit den Markierungen der
                                                                        Platzhalter-Ausgabe als Hauptseite, dazu satoshi.html als
                                                                        digitales Exposé, vita.html (seit dem 6. November
                                                                        öffentlich, von der Hauptseite und vom Exposé aus
                                                                        verwiesen), Impressum, Datenschutz
  python3 website-c/werkzeuge/artefakt.py --website <zielordner>       die volle Website, gleich, was AUSGABE sagt
  python3 website-c/werkzeuge/artefakt.py --hauptseite briefe-an-juliet.html <zielordner>
                                                                        die Briefe an Juliet als Hauptseite (unten)
Den Zusatz --schluss v1|v2 (die Fassung des Schlusses „Seite im Aufbau.“ am Desktop, nach SCHLUSS in veroeffentlichen.py) gibt es
seit dem 7. November nicht mehr, mit dem Schluss selbst (Dominik: „Um ehrlich zu sein ist das Seite im Aufbau jetzt blöd und kann
weg.“); die Fassung mit beiden: Commit a782659.
In beiden Ausgaben setzt der Bau die Markierungen data-nur und data-verweis um (ausgabe_umsetzen unten) und lässt keine stehen.
Im Platzhalter trägt das <html> der Hauptseite dazu data-ausgabe="platzhalter" (das Skript ganz oben setzt es, wie die Sprache;
bis zum 7. November kam data-schluss dazu); danach richten sich die Skripte und Stile der Seite. Im Platzhalter fehlen die übrigen
Seiten und aus daten/ und bilder/, worauf keine ausgelieferte Datei verweist, und kein Verweis zeigt auf eine Datei, die nicht
mitgeht; daten/buecher.js und daten/leseliste.js gehen nur mit den Büchern mit, die Zeitband und Regal der Startseite zeigen
(buecher_platzhalter unten; seit dem 6. November steht das Bücherregal wieder auf der Startseite, ohne „Die ganze Bibliothek“), und
in seite.js behalten die Tabellen NACHNAMEN und BERICHTIGT nur, was diese Bücher brauchen (buch_tabellen_platzhalter). Wohin jede
Seite dort verweisen darf, steht in VERWEISE_PLATZHALTER in veroeffentlichen.py (die Hauptseite nur auf die Vita, Impressum,
Datenschutz, Anker, die Adresse für Anfragen und nach außen; auf das Exposé keine Seite, auch die Vita nicht); auch das prüft der
Bau, die Kandidaten eines srcset eingeschlossen.

Die private Seite (2. Dezember 2026; PRIVATE_SEITEN in veroeffentlichen.py, dort beschrieben). Dominik: „Ich würde gerne ene neue
Subseite machen, die nicht öffentlich ist ... https://dominikjaekel.de/briefe-an-juliet“ und „Es soll ähnlich wie die Satoshi
Unterseite sein ... "Bitte den Link nur mit Zustimmung des Autors teilen."“ briefe-an-juliet.html geht in beiden Ausgaben mit, wie
in der Veröffentlichung; fehlt sie in website-c/, baut er nicht (dieselbe Meldung). Sie verweist in beiden Ausgaben nur auf Anker,
Impressum und Datenschutz (VERWEISE_PLATZHALTER), und keine andere Datei, die mitgeht, verweist auf sie oder nennt ihren Namen oder
Titel (geprüft, wie in der Veröffentlichung). Ihr Vorschaubild geht nicht mit (Open Graph schreibt nur die Veröffentlichung).
Ein Testlink, dessen Hauptseite die Briefe sind:
  python3 website-c/werkzeuge/artefakt.py --hauptseite briefe-an-juliet.html <zielordner>
Die Briefe verlieren dann ihr Gerüst wie sonst index.html und stehen im Zielordner als index.html, denn auf claude.ai heißt die
Hauptseite immer so: veröffentlicht wird wie bisher index.html als Seite und alles andere als Dateien. Mit ihr gehen Impressum und
Datenschutz als Dateien mit, wie im Platzhalter (ohne Navigation; ihr Name im Kopf führt auf index.html, hier also zu den Briefen),
dazu Stil, Skripte, Kern, Bibliotheken, Schriften und Icons und aus daten/ und bilder/, worauf eine dieser Dateien verweist; keine
andere Seite. Dieser Bau folgt immer den Regeln des Platzhalters, auch wenn AUSGABE 'website' sagt (mit --website bricht er ab).

Teil I (4. Dezember 2026; briefe-an-juliet-teil-1.html, der erste Brief, verschlüsselt mit Passwort; in veroeffentlichen.py
beschrieben) ist die zweite private Seite. Die privaten Seiten verweisen aufeinander und gehen darum immer zusammen mit: mit
--hauptseite eine von ihnen als Hauptseite (index.html), die übrigen als Dateien; ihr Verweis auf die Hauptseite wird dort
„index.html“ (wie der Name im Kopf von Impressum und Datenschutz). Auch Teil I kann Hauptseite sein:
  python3 website-c/werkzeuge/artefakt.py --hauptseite briefe-an-juliet-teil-1.html <zielordner>

Zum Schluss prüft der Bau, dass jede unveränderte Kopie der Quelle gleicht, dass in keiner ausgelieferten Text-Datei ein
Kommentar übrig ist, und nennt Zahl und Größe der Dateien.
"""
import filecmp
import json
import os
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1]
HAUPTSEITE = 'index.html'
# 404.html und vercel.json gehören nur zur Veröffentlichung bei Vercel (werkzeuge/veroeffentlichen.py): die Fehlerseite verweist vom
# Wurzelordner aus (/stil.css), was unter claude.ai ins Leere ginge
AUSLASSEN = {'werkzeuge', 'README.md', '404.html', 'vercel.json'}
TEXTDATEIEN = ('.html', '.css', '.js')


def fehler(text):
    sys.exit('artefakt.py: ' + text)


def attribute(roh, tag):
    """Die Attribute eines Tags als dict; nur doppelt gequotete Werte, wie sie auf diesen Seiten stehen."""
    rest = re.sub(r'\s+([\w-]+)="([^"]*)"', '', roh)
    if rest.strip():
        fehler(f'<{tag}> hat Attribute, die der Bau nicht versteht: {roh!r}')
    return dict(re.findall(r'([\w-]+)="([^"]*)"', roh))


def js_text(wert):
    return "'" + wert.replace('\\', '\\\\').replace("'", "\\'") + "'"


# ---------- Kommentare entfernen ----------
# Ein kleiner Zerleger für JavaScript: er kennt Zeichenketten, Vorlagen mit ${…}, reguläre Ausdrücke und Kommentare.
# Reguläre Ausdrücke erkennt er am Zeichen davor (wie ein Parser es täte, für den Code dieser Website ausreichend).
REGEX_VOR = set('(,=:[!&|?{};+-*%<>~^') | {''}
REGEX_WOERTER = ('return', 'typeof', 'case', 'in', 'of', 'delete', 'void', 'throw', 'new', 'else', 'do', 'yield', 'await')


def js_ohne_kommentare(t):
    aus, i, n = [], 0, len(t)

    def vorher():
        k = ''.join(aus).rstrip()
        if not k:
            return ''
        for w in REGEX_WOERTER:
            if k.endswith(w) and (len(k) == len(w) or not (k[-len(w) - 1].isalnum() or k[-len(w) - 1] in '_$')):
                return '('
        return k[-1]

    def zeichenkette(i, q):
        j = i + 1
        while j < n:
            if t[j] == '\\':
                j += 2
                continue
            if t[j] == q:
                return j + 1
            if t[j] == '\n':
                fehler('Zeilenende in einer Zeichenkette')
            j += 1
        fehler('Zeichenkette ohne Ende')

    def vorlage(i):
        # i steht auf `; zurück kommt das Ende und der Text mit bereinigten ${…}
        teile, j = ['`'], i + 1
        while j < n:
            c = t[j]
            if c == '\\':
                teile.append(t[j:j + 2]); j += 2; continue
            if c == '`':
                teile.append('`'); return j + 1, ''.join(teile)
            if c == '$' and j + 1 < n and t[j + 1] == '{':
                ende, innen = code(j + 2, bis_klammer=True)
                teile.append('${' + innen + '}'); j = ende; continue
            teile.append(c); j += 1
        fehler('Vorlage ohne Ende')

    def code(i, bis_klammer=False):
        nonlocal aus
        alt, aus = aus, []
        tiefe = 0
        while i < n:
            c = t[i]
            if bis_klammer and c == '}' and tiefe == 0:
                innen = ''.join(aus); aus = alt
                return i + 1, innen
            if c in '"\'':
                j = zeichenkette(i, c); aus.append(t[i:j]); i = j; continue
            if c == '`':
                i, txt = vorlage(i); aus.append(txt); continue
            if c == '/' and i + 1 < n and t[i + 1] == '/':
                j = t.find('\n', i)
                i = n if j < 0 else j
                continue
            if c == '/' and i + 1 < n and t[i + 1] == '*':
                j = t.find('*/', i + 2)
                if j < 0:
                    fehler('Kommentar ohne Ende')
                i = j + 2
                if aus and not aus[-1][-1:].isspace() and i < n and not t[i].isspace():
                    aus.append(' ')
                continue
            if c == '/' and vorher() in REGEX_VOR | {'('}:
                j, klasse = i + 1, False
                while j < n:
                    if t[j] == '\\':
                        j += 2; continue
                    if t[j] == '[':
                        klasse = True
                    elif t[j] == ']':
                        klasse = False
                    elif t[j] == '/' and not klasse:
                        break
                    elif t[j] == '\n':
                        fehler('Zeilenende in einem regulären Ausdruck')
                    j += 1
                j += 1
                while j < n and (t[j].isalpha()):
                    j += 1
                aus.append(t[i:j]); i = j; continue
            if c == '{':
                tiefe += 1
            elif c == '}':
                tiefe -= 1
            aus.append(c); i += 1
        if bis_klammer:
            fehler('${ ohne Ende')
        fertig = ''.join(aus); aus = alt
        return i, fertig

    _, ergebnis = code(0)
    return leerzeilen(ergebnis)


def leerzeilen(t):
    """Zeilen, die nach dem Entfernen nur noch Leerraum tragen, fallen weg; am Zeilenende kein Leerraum."""
    zeilen = [z.rstrip() for z in t.split('\n')]
    return '\n'.join(z for z in zeilen if z.strip()) + '\n'


def css_ohne_kommentare(t):
    if re.search(r'url\(\s*[^"\')]*/\*', t):
        fehler('/* in einer url() ohne Anführungszeichen')
    return leerzeilen(re.sub(r'/\*.*?\*/', '', t, flags=re.S))


def html_ohne_kommentare(t):
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'(<script\b[^>]*>)(.*?)(</script>)', lambda m: m.group(1) + ('\n' + js_ohne_kommentare(m.group(2)) if m.group(2).strip() else '') + m.group(3), t, flags=re.S | re.I)
    t = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + '\n' + css_ohne_kommentare(m.group(2)) + m.group(3), t, flags=re.S | re.I)
    return t


# ---------- Zwei Ausgaben: die volle Website und der Platzhalter (27. Oktober) ----------
# Dominik: „Können wir sie wieder offline nehmen? Ich würde einfach einen Platzhalter auf der Startseite. […] Dann brauche ich
# getrennt davon eine Seite für Satoshi. Das bleibt. Das ist das sogenannte digitale Exposé. […] Also im Grunde die bestehende
# Seite ohne die Navigationselemente zu den anderen Seiten.“ Beide Ausgaben entstehen aus derselben Quelle; was nur in einer
# steht, ist in den Seiten markiert (erklärt auf satoshi.html), nach dem Entfernen der Kommentare:
#   data-nur="website"      nur in der vollen Website; im Platzhalter fällt das Element weg, allein auf seinen Zeilen mit ihnen
#   data-verweis="website"  ein Verweis, der nur in der vollen Website gilt; im Platzhalter wird das <a> ein <span> mit denselben
#                           übrigen Attributen (href, rel, target, hreflang, aria-current fallen weg), der Text bleibt
#   data-nur="expose"       nur im Platzhalter (dem digitalen Exposé); in der vollen Website fällt das Element weg
#   data-nur="platzhalter"  ebenso, für die Startseite als Platzhalter (ihr Stil und das Skript für die Verweise; bis zum
#                           7. November auch der Schluss „Seite im Aufbau.“ mit Stil und Skript)
# Was bleibt, verliert die Markierung; danach steht keine mehr da. Ein <span>, das nichts als die Markierung trägt, ist nur eine
# Hülle (etwa um einen Satz, der im Platzhalter wegfällt): bleibt sein Inhalt, fallen Start- und Endmarke ganz weg, damit die
# Seite dort Zeichen für Zeichen bleibt, wie sie ohne Hülle war. Zeigt danach ein aria-labelledby, aria-describedby oder
# aria-controls auf eine id, die mit einem weggefallenen Element ging, fällt dieser Verweis weg (und das Attribut, wenn nichts
# bleibt). Gefunden werden die Elemente mit html.parser (Start- und Endmarke mit Verschachtelung), nicht über Textersetzung. Eine
# Seite ohne Markierung bleibt Zeichen für Zeichen, wie sie ist.
AUSGABEN = ('website', 'platzhalter')
NUR_WERTE = ('website', 'expose', 'platzhalter')
LEERE_ELEMENTE = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
MARKIERUNG = re.compile(r'\sdata-(?:nur|verweis)=')
IDREF = ('aria-labelledby', 'aria-describedby', 'aria-controls')
HUELLE = re.compile(r'<span\s+data-nur="[a-z]+"\s*>')


class _Markierte(HTMLParser):
    """Jedes Element mit data-nur oder data-verweis: Name, Attribute, Lage der Start- und der Endmarke im Text."""

    def __init__(self, text, seite):
        super().__init__(convert_charrefs=False)
        self.text, self.seite = text, seite
        self.zeilen = [0] + [m.end() for m in re.finditer('\n', text)]
        self.stapel, self.funde = [], []

    def versatz(self):
        z, s = self.getpos()
        return self.zeilen[z - 1] + s

    def handle_starttag(self, tag, attrs):
        a, roh = self.versatz(), self.get_starttag_text()
        if self.text[a:a + len(roh)] != roh:
            fehler(f'{self.seite}: Startmarke nicht an ihrer Stelle: {roh[:60]!r}')
        e = {'tag': tag, 'attrs': dict(attrs), 'start': (a, a + len(roh)), 'ende': None}
        if tag in LEERE_ELEMENTE:
            e['ende'] = (a + len(roh), a + len(roh))
            self.merken(e)
        else:
            self.stapel.append(e)

    def handle_startendtag(self, tag, attrs):
        a, roh = self.versatz(), self.get_starttag_text()
        self.merken({'tag': tag, 'attrs': dict(attrs), 'start': (a, a + len(roh)), 'ende': (a + len(roh), a + len(roh))})

    def handle_endtag(self, tag):
        a = self.versatz()
        m = re.compile(r'</\s*' + re.escape(tag) + r'\s*>', re.I).match(self.text, a)
        if not m:
            fehler(f'{self.seite}: Endmarke </{tag}> nicht an ihrer Stelle')
        if not any(x['tag'] == tag for x in self.stapel):
            return
        while self.stapel:
            e = self.stapel.pop()
            if e['tag'] == tag:
                e['ende'] = (a, m.end())
                self.merken(e)
                return
            e['ende'] = (a, a)   # ohne eigene Endmarke (li, p): endet mit dem umgebenden Element
            self.merken(e)

    def merken(self, e):
        if 'data-nur' in e['attrs'] or 'data-verweis' in e['attrs']:
            self.funde.append(e)


def _attribut_weg(marke, name, seite):
    neu, n = re.subn(r'\s' + re.escape(name) + r'="[^"]*"', '', marke, count=1)
    if n != 1:
        fehler(f'{seite}: {name} nicht in {marke[:60]!r}')
    return neu


def ausgabe_umsetzen(text, ausgabe, seite='?'):
    """Eine Seite (ohne Kommentare) für die Ausgabe 'website' oder 'platzhalter'; ohne Markierung unverändert."""
    if ausgabe not in AUSGABEN:
        fehler(f'Ausgabe {ausgabe!r}; erlaubt sind {", ".join(AUSGABEN)}')
    if not MARKIERUNG.search(text):
        return text
    p = _Markierte(text, seite)
    p.feed(text)
    p.close()
    offen = [e['tag'] for e in p.stapel if 'data-nur' in e['attrs'] or 'data-verweis' in e['attrs']]
    if offen:
        fehler(f'{seite}: markierte Elemente ohne Ende: {offen}')
    aenderungen = []   # (anfang, ende, ersatz)
    for e in p.funde:
        nur, verweis = e['attrs'].get('data-nur'), e['attrs'].get('data-verweis')
        if (nur is not None and nur not in NUR_WERTE) or verweis not in (None, 'website') or (nur and verweis):
            fehler(f'{seite}: unbekannte Markierung data-nur={nur!r} data-verweis={verweis!r} an <{e["tag"]}>')
        if verweis and e['tag'] != 'a':
            fehler(f'{seite}: data-verweis an <{e["tag"]}>; nur an <a> erlaubt')
        (sa, se), (ea, ee) = e['start'], e['ende']
        if (nur == 'website' and ausgabe == 'platzhalter') or (nur in ('expose', 'platzhalter') and ausgabe == 'website'):
            za, zn = text.rfind('\n', 0, sa) + 1, text.find('\n', ee)
            if zn >= 0 and not text[za:sa].strip() and not text[ee:zn].strip():
                sa, ee = za, zn + 1
            aenderungen.append((sa, ee, ''))
            continue
        if nur and e['tag'] == 'span' and HUELLE.fullmatch(text[sa:se]):
            # Eine Hülle: bleibt ihr Inhalt, fallen Start- und Endmarke weg
            if text[ea:ee].lower() != '</span>':
                fehler(f'{seite}: <span data-nur> ohne eigenes </span>')
            aenderungen += [(sa, se, ''), (ea, ee, '')]
            continue
        marke = _attribut_weg(text[sa:se], 'data-nur' if nur else 'data-verweis', seite)
        if verweis and ausgabe == 'platzhalter':
            for name in ('href', 'rel', 'target', 'hreflang', 'aria-current'):
                marke = re.sub(r'\s' + name + r'="[^"]*"', '', marke)
            marke = re.sub(r'^<a\b', '<span', marke)
            if text[ea:ee].lower() != '</a>':
                fehler(f'{seite}: <a data-verweis> ohne eigenes </a>')
            aenderungen.append((ea, ee, '</span>'))
        aenderungen.append((sa, se, marke))
    # Von vorn nach hinten; was in einem weggefallenen Element liegt, entfällt mit ihm
    aenderungen.sort(key=lambda x: (x[0], -x[1]))
    teile, pos = [], 0
    for a, e, ersatz in aenderungen:
        if a < pos:
            continue
        teile += [text[pos:a], ersatz]
        pos = e
    neu = ''.join(teile) + text[pos:]
    if MARKIERUNG.search(neu):
        fehler(f'{seite}: nach dem Umsetzen der Ausgabe {ausgabe} steht noch eine Markierung data-nur oder data-verweis da')
    # Verweise auf ids, die mit einem weggefallenen Element gingen (etwa aria-labelledby auf eine Überschrift, die es nur in der
    # vollen Website gibt)
    weg = set(re.findall(r'\sid="([^"]+)"', text)) - set(re.findall(r'\sid="([^"]+)"', neu))
    if weg:
        def ohne(m):
            refs = [r for r in m.group(3).split() if r not in weg]
            return f'{m.group(1)}{m.group(2)}="{" ".join(refs)}"' if refs else ''
        neu = re.sub(r'(\s)(' + '|'.join(IDREF) + r')="([^"]*)"', ohne, neu)
    return neu


def bereinigen(p, text):
    if p.parts[0] == 'lib':
        return None
    if p.suffix == '.html':
        return html_ohne_kommentare(text)
    if p.suffix == '.css':
        return css_ohne_kommentare(text)
    if p.suffix == '.js':
        return js_ohne_kommentare(text)
    return None


def veroeffentlichen_laden():
    """werkzeuge/veroeffentlichen.py für TARIF, AUSGABE und den Platzhalter (erst hier geladen: es lädt selbst dieses Werkzeug)."""
    sys.dont_write_bytecode = True   # kein __pycache__ in werkzeuge/
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import veroeffentlichen
    veroeffentlichen.fehler = fehler
    return veroeffentlichen


def tarif_waehlen(text):
    """datenschutz.html mit der Fassung des Absatzes zur Auftragsverarbeitung, die TARIF in veroeffentlichen.py wählt."""
    v = veroeffentlichen_laden()
    return v.tarif_waehlen(text, v.TARIF)


# ---------- Die Bücher im Platzhalter (29. Oktober, 6. November) ----------
# Was Regal und Zeitband der Startseite lesen, und nur das (Dominik, 29. Oktober: „Das mit der Bibliothek soll auch alles raus.“; am
# 6. November, mit dem Bücherregal wieder auf der Startseite: „NUR AUF DER STARTSEITE(!) Nicht die Bibliothek.“). FSeite.buch.alle()
# in seite.js nimmt aus daten/buecher.js die Regale REGALE ohne DRAUSSEN und aus daten/leseliste.js, was noch wartet, ohne was schon
# im Regal steht (titelSchluessel); BERICHTIGT berichtigt Jahr, Untertitel und Verfasser. index.html liest davon im Zeitband die
# Bücher mit Jahr (ZEITBAND, so steht es dort) und im Regal die vom Nachttisch. Was nur die Bibliothek zeigt (Bücher ohne Jahr, was
# wartet und schon im Regal steht), geht nicht mit. Ändert sich, was die Startseite liest, oder die Form der Tabellen und Listen,
# baut der Platzhalter nicht, bis der Filter hier angepasst ist (das Prüfprogramm vergleicht dazu das Zeitband mit der vollen Website)
ZEITBAND = ("const HAUPT = BUECHER.filter(b => (b.r === 'gelesen' || b.r === 'abgebrochen') && b.j != null).sort(ordnung);",
            "const GERADE = BUECHER.filter(b => b.r === 'gerade' && b.j != null).sort(ordnung);",
            "const KIND = BUECHER.filter(b => b.r === 'kindheit' && b.j != null).sort(ordnung);",
            "const WARTE = BUECHER.filter(b => b.r === 'leseliste' && b.j != null).sort(ordnung);",
            "const NACHTTISCH = BUECHER.filter(b => b.r === 'gerade');")
BUCH_REGALE = ['gelesen', 'kindheit', 'gerade', 'abgebrochen']   # REGALE in seite.js; im Zeitband mit Jahr, alle vom Nachttisch im Regal
_S = r"'((?:[^'\\]|\\.)*)'"   # eine Zeichenkette in '…' in seite.js und daten/leseliste.js


def _js(x):
    return re.sub(r'\\(.)', r'\1', x)


def _sauber(x):
    # wie sauber() in seite.js, das Namen und Titel vor dem Vergleich bereinigt
    return re.sub(r'&amp;(amp;)*', '&', '' if x is None else str(x)).replace('‎', '').replace('‏', '').strip()


def _tabelle(text, name, auf, zu, seite):
    """Die Tabelle „const name = auf … zu;“ in seite.js, genau einmal, mit dem Rumpf in group(2)."""
    treffer = list(re.finditer(r'^( *)const ' + name + ' = ' + re.escape(auf) + r'\n(.*?)\n\1' + re.escape(zu) + ';$', text, re.M | re.S))
    if len(treffer) != 1:
        fehler(f'{seite}: „const {name} = {auf} … {zu};“ {len(treffer)}-mal statt einmal')
    return treffer[0]


def _nachnamen_paare(rumpf, seite):
    paar = re.compile(_S + ': ' + _S)
    if not re.fullmatch(r'[\s,]*', paar.sub('', rumpf)):
        fehler(f'{seite}: NACHNAMEN nicht nur aus Paaren \'Name\': \'Nachname\'')
    return paar


_BERICHTIGT_ZEILE = re.compile(r'( *\{ a: ' + _S + ', t: ' + _S + r'(?:, (.*))? \}),?')


def _berichtigt_zeilen(rumpf, seite):
    """Je Zeile von BERICHTIGT: (Zeile, a, t, Jahr oder None, ob die Zeile ein Jahr setzt). Eine Zeile, die nach dem Verlag fragt
    (v: /…/) und das Jahr setzt, kennt der Filter nicht."""
    aus = []
    for z in rumpf.split('\n'):
        m = _BERICHTIGT_ZEILE.fullmatch(z)
        if not m:
            fehler(f'{seite}: BERICHTIGT, Zeile nicht lesbar: {z.strip()}')
        rest = m.group(4) or ''
        j = re.search(r'(?:^|, )j: (null|-?[0-9]+)(?:,|$)', rest)
        if j and re.search(r'(?:^|, )v: /', rest):
            fehler(f'{seite}: BERICHTIGT, Zeile setzt das Jahr nur für einen Verlag; das kennt buecher_platzhalter nicht: {z.strip()}')
        aus.append((m.group(1), _js(m.group(2)), _js(m.group(3)), None if not j or j.group(1) == 'null' else int(j.group(1)), bool(j)))
    return aus


def _satz(s):
    # wie satz() in FSeite.buch: Halbgeviertstrich in Spannen, typografische Anführungszeichen und Apostrophe
    s = re.sub(r'([0-9])-([0-9])', r'\1–\2', s)
    s = re.sub(r'"([^"]*)"', r'“\1”', s)
    return s.replace("'", '’')


def _titel_schluessel(a, t, nachnamen):
    """Wie titelSchluessel in FSeite.buch: Nachname | Titel ohne Artikel, nur Buchstaben und Ziffern."""
    a = _sauber(a)
    if a in nachnamen:
        nn = nachnamen[a]
    elif re.match(r'Die [0-9]', a):
        nn = ''
    else:
        teile = re.sub(r',?\s+(Jr\.|Sr\.)$', '', a).split()
        nn = teile[-1] if teile else ''
    t = re.sub(r'^(der|die|das|the|a|an|ein|eine)\s+', '', _satz(_sauber(t)).lower())
    return _satz(nn) + '|' + ''.join(c for c in t if c.isalpha() or c.isnumeric())


_LESELISTE_ZEILE = re.compile(r"  \{ t: " + _S + ", a: " + _S + r", j: (null|-?[0-9]+), p: [0-9]+(?:, k: true)? \},?")


def buecher_zahl(text):
    """Wie viele Bücher daten/buecher.js oder daten/leseliste.js (ohne Kommentare) nennt: je Buch eine Zeile, die mit { beginnt."""
    return len(re.findall(r'^ *\{', text, re.M))


def buecher_platzhalter(texte, seite='daten/buecher.js', liste_seite='daten/leseliste.js'):
    """daten/buecher.js und daten/leseliste.js (schon ohne Kommentare) für den Platzhalter, zurück als (buecher, leseliste): nur
    die Bücher, die auf der Startseite stehen, im Zeitband (mit Jahr) oder im Regal (vom Nachttisch); aus der Leseliste nur, was im
    Zeitband wartet (mit Jahr und noch nicht im Regal). Jede Zeile bleibt, wie sie war. Ergibt eine Liste neu geschrieben nicht
    Zeichen für Zeichen ihre Datei (ein anderes Format), liest index.html anderes als ZEITBAND, sind REGALE oder DRAUSSEN in seite.js
    anders als hier angenommen oder steht kein Buch auf dem Nachttisch, baut er nicht."""
    index, seite_js = texte[Path(HAUPTSEITE)], texte[Path('seite.js')]
    for z in ZEITBAND:
        if index.count(z) != 1:
            fehler(f'{HAUPTSEITE}: „{z}“ steht nicht genau einmal da; was die Startseite aus den Büchern liest, hat sich geändert '
                   f'(buecher_platzhalter in werkzeuge/artefakt.py anpassen)')
    if seite_js.count("const REGALE = ['gelesen', 'kindheit', 'gerade', 'abgebrochen'];") != 1 or seite_js.count('const DRAUSSEN = [];') != 1:
        fehler('seite.js: REGALE oder DRAUSSEN in FSeite.buch sind nicht mehr, was buecher_platzhalter annimmt')
    m = re.fullmatch(r'\s*window\.BUECHER = (\[.*\]);\s*', texte[Path(seite)], re.S)
    if not m:
        fehler(f'{seite}: „window.BUECHER = [ … ];“ nicht gefunden')
    liste = json.loads(m.group(1))
    zeile = lambda e: json.dumps(e, ensure_ascii=False, separators=(',', ':'))  # noqa: E731
    if 'window.BUECHER = [\n' + ',\n'.join(map(zeile, liste)) + '\n];\n' != texte[Path(seite)]:
        fehler(f'{seite}: neu geschrieben nicht Zeichen für Zeichen gleich')
    lm = re.fullmatch(r'window\.LESELISTE = \[\n(.*)\n\];\n', texte[Path(liste_seite)], re.S)
    if not lm:
        fehler(f'{liste_seite}: „window.LESELISTE = [ … ];“ nicht gefunden')
    lzeilen = lm.group(1).split('\n')
    lesen = []
    for i, z in enumerate(lzeilen):
        lz = _LESELISTE_ZEILE.fullmatch(z)
        if not lz or z.endswith(',') != (i < len(lzeilen) - 1):
            fehler(f'{liste_seite}: Zeile nicht lesbar: {z.strip()}')
        lesen.append((z.rstrip(','), _js(lz.group(2)), _js(lz.group(1)), None if lz.group(3) == 'null' else int(lz.group(3))))   # Zeile, a, t, j
    rumpf = _tabelle(seite_js, 'NACHNAMEN', '{', '}', 'seite.js').group(2)
    nachnamen = {_js(p.group(1)): _js(p.group(2)) for p in _nachnamen_paare(rumpf, 'seite.js').finditer(rumpf)}
    rumpf = _tabelle(seite_js, 'BERICHTIGT', '[', ']', 'seite.js').group(2)
    jahr_neu = {(a, t): j for _, a, t, j, setzt in _berichtigt_zeilen(rumpf, 'seite.js') if setzt}

    def jahr(a, t, j):
        return jahr_neu.get((_sauber(a), _sauber(t)), j)

    regal = [e for e in liste if e.get('r') in BUCH_REGALE]
    buecher = [e for e in regal if e.get('r') == 'gerade' or jahr(e.get('a'), e.get('t'), e.get('j')) is not None]
    if not any(e.get('r') == 'gerade' for e in buecher):
        fehler(f'{seite}: kein Buch auf dem Nachttisch (r „gerade“)')
    im_regal = {_titel_schluessel(e.get('a'), e.get('t'), nachnamen) for e in regal}
    warte = [z for z, a, t, j in lesen if jahr(a, t, j) is not None and _titel_schluessel(a, t, nachnamen) not in im_regal]
    return ('window.BUECHER = [\n' + ',\n'.join(map(zeile, buecher)) + '\n];\n',
            'window.LESELISTE = [\n' + ',\n'.join(warte) + '\n];\n' if warte else 'window.LESELISTE = [];\n')


def buch_tabellen_platzhalter(texte, seite='seite.js'):
    """seite.js für den Platzhalter (aus texte, den Texten des Baus ohne Kommentare, nach buecher_platzhalter): die zwei Tabellen
    in FSeite.buch mit Namen und Titeln aus der Bibliothek, NACHNAMEN und BERICHTIGT, behalten nur, was ein Buch braucht, das
    mitgeht (aus daten/buecher.js und daten/leseliste.js, also aus Zeitband und Regal). Regal und Zeitband sehen so aus und
    verhalten sich, wie sie in der vollen Website sind; sonst bleibt seite.js Zeichen für Zeichen, wie dort (Dominik, 29. Oktober:
    „Das mit der Bibliothek soll auch alles raus.“). Steht eine Tabelle nicht genau einmal da oder eine Zeile nicht in der Form, die
    er lesen kann, baut er nicht."""
    text = texte[Path(seite)]
    liste = json.loads(re.fullmatch(r'\s*window\.BUECHER = (\[.*\]);\s*', texte[Path('daten/buecher.js')], re.S).group(1))
    paare = [(e.get('a'), e.get('t')) for e in liste]
    paare += [(_js(m.group(2)), _js(m.group(1))) for m in re.finditer(r"^  \{ t: " + _S + ", a: " + _S, texte[Path('daten/leseliste.js')], re.M)]
    autoren = {_sauber(a) for a, _ in paare}
    titel = {(_sauber(a), _sauber(t)) for a, t in paare}

    def tabelle(name, auf, zu, umbauen):
        nonlocal text
        m = _tabelle(text, name, auf, zu, seite)
        rumpf = umbauen(m.group(2))
        neu = (m.group(1) + 'const ' + name + ' = ' + auf + '\n' + rumpf + '\n' + m.group(1) + zu + ';' if rumpf
               else m.group(1) + 'const ' + name + ' = ' + auf + zu + ';')
        text = text[:m.start()] + neu + text[m.end():]

    def nachnamen(rumpf):
        einzug = re.match(r' *', rumpf).group(0)
        behalten = [m.group(0) for m in _nachnamen_paare(rumpf, seite).finditer(rumpf) if _js(m.group(1)) in autoren]
        return einzug + ', '.join(behalten) if behalten else ''

    def berichtigt(rumpf):
        return ',\n'.join(z for z, a, t, _, _ in _berichtigt_zeilen(rumpf, seite) if (a, t) in titel)

    tabelle('NACHNAMEN', '{', '}', nachnamen)
    tabelle('BERICHTIGT', '[', ']', berichtigt)
    return text


def ausgabe_kennzeichnen(text, seite=HAUPTSEITE):
    """Die Startseite als Platzhalter: <html lang="de"> bekommt data-ausgabe="platzhalter", den Schalter, nach dem sich ihre Skripte
    und Stile richten (Stil und Skript mit data-nur="platzhalter" in index.html). Bis zum 7. November kam data-schluss dazu (v1 oder
    v2, die Fassung des Schlusses; Commit a782659)."""
    if len(re.findall(r'<html\b', text)) != 1 or text.count('<html lang="de">') != 1:
        fehler(f'{seite}: <html lang="de"> steht nicht genau einmal da (oder trägt schon weitere Attribute)')
    return text.replace('<html lang="de">', '<html lang="de" data-ausgabe="platzhalter">', 1)


def hauptseite_umbauen(text, seite=HAUPTSEITE):
    m = re.match(r'﻿?<!doctype html>[ \t]*\n?', text, re.I)
    if not m:
        fehler(f'{seite} beginnt nicht mit <!doctype html>')
    text = text[m.end():]

    m = re.match(r'<html((?:\s+[\w-]+="[^"]*")*)\s*>[ \t]*\n?', text)
    if not m:
        fehler(f'{seite}: kein <html> nach dem Doctype')
    html_attr = attribute(m.group(1), 'html')
    if set(html_attr) - {'lang', 'data-ausgabe'}:
        fehler(f'<html> trägt mehr als lang und data-ausgabe: {html_attr}')
    text = text[m.end():]

    m = re.match(r'<head>[ \t]*\n?', text)
    if not m:
        fehler(f'{seite}: kein <head> nach <html>')
    text = text[m.end():]

    if text.count('</head>') != 1:
        fehler(f'{seite}: </head> steht nicht genau einmal da')
    kopf, rumpf = text.split('</head>')

    # Den Zeichensatz setzt das Gerüst von claude.ai; im <body> wäre er ohne Wirkung.
    kopf, n = re.subn(r'^[ \t]*<meta charset="[^"]*">[ \t]*\n', '', kopf, count=1, flags=re.M)
    if n != 1:
        fehler(f'{seite}: <meta charset> nicht gefunden')

    # Im Kopf dürfen nur Titel, Meta-Angaben, Links, Stil und Skripte stehen; alles andere gehörte nicht nach oben.
    ohne_bloecke = re.sub(r'<(style|script)\b[^>]*>.*?</\1>', '', kopf, flags=re.S | re.I)
    fremd = set(t.lower() for t in re.findall(r'<([a-zA-Z][\w-]*)', ohne_bloecke)) - {'title', 'meta', 'link'}
    if fremd:
        fehler(f'{seite}: unerwartete Elemente im Kopf: {sorted(fremd)}')
    if '<title>' not in kopf:
        fehler(f'{seite}: kein <title> im Kopf')

    m = re.match(r'\s*<body((?:\s+[\w-]+="[^"]*")*)\s*>[ \t]*\n?', rumpf)
    if not m:
        fehler(f'{seite}: kein <body> nach </head>')
    body_attr = attribute(m.group(1), 'body')
    if set(body_attr) - {'class'}:
        fehler(f'<body> trägt mehr als class: {body_attr}')
    rumpf = rumpf[m.end():]

    m = re.search(r'\s*</body>\s*</html>\s*$', rumpf)
    if not m:
        fehler(f'{seite} endet nicht mit </body></html>')
    rumpf = rumpf[:m.start()]

    oben = []
    if html_attr.get('lang'):
        # Dazu im Platzhalter der Schalter am html (ausgabe_kennzeichnen), bevor ein Stil oder Skript nach ihm fragt
        schalter = ''.join(f" document.documentElement.setAttribute({js_text(k)}, {js_text(html_attr[k])});"
                           for k in ('data-ausgabe',) if k in html_attr)
        oben.append(f"<script>document.documentElement.lang = {js_text(html_attr['lang'])};{schalter}</script>\n")
    elif set(html_attr) - {'lang'}:
        fehler('<html> trägt data-ausgabe, aber keine Sprache')
    klassen = body_attr.get('class', '').split()
    koerper = ''
    if klassen:
        # Im Gerüst von claude.ai steht das Skript im <body>; liest man den Bau ohne Gerüst, steht es noch im Kopf, dann
        # bekommt <html> die Klassen (die Stile fragen nur nach Vorfahren, etwa .mit-globus .kopf)
        koerper = '<script>(document.body || document.documentElement).classList.add(' + ', '.join(js_text(k) for k in klassen) + ');</script>\n'

    neu = ''.join(oben) + kopf + koerper + rumpf + '\n'
    rest = re.findall(r'<(!doctype|/?html|/?head|/?body)\b', neu, re.I)
    if rest:
        fehler(f'{seite}: nach dem Umbau stehen noch Gerüst-Tags da: {rest}')
    return neu


def verwiesene_bilder(dateien):
    """Die Bilder aus bilder/, auf die eine der veröffentlichten Text-Dateien verweist (Pfade relativ zu website-c/)."""
    texte = ''.join((QUELLE / p).read_text(encoding='utf-8') for p in dateien if p.suffix in TEXTDATEIEN)
    return {p for p in dateien if p.parts[0] == 'bilder' and p.as_posix() in texte}


def dateien_sammeln(v, ausgabe='website'):
    """Die Dateien der Ausgabe und die ausgelassenen Bilder. Volle Website: alles, ohne Bilder, auf die nichts verweist. Platzhalter:
    nur die Seiten aus SEITEN_PLATZHALTER; was aus daten/ und bilder/ mitgeht, entscheidet main() nach den bereinigten Texten
    (veroeffentlichen.verwiesen)."""
    alle = []
    for ordner, unterordner, namen in os.walk(QUELLE):
        rel = Path(ordner).relative_to(QUELLE)
        unterordner[:] = sorted(u for u in unterordner if not u.startswith('.') and str(rel / u) not in AUSLASSEN)
        for name in sorted(namen):
            p = rel / name
            if name.startswith('.') or str(p) in AUSLASSEN:
                continue
            alle.append(p)
    # Nur die elf Seiten und die privaten (404.html gehört zur Veröffentlichung); eine weitere Seite (etwa ein alter platzhalter.html)
    # bricht ab, ebenso eine fehlende private Seite (dieselbe Meldung wie in der Veröffentlichung)
    v.seiten_pruefen({p.name for p in alle if p.suffix == '.html' and len(p.parts) == 1})
    if ausgabe == 'platzhalter':
        weg_seiten = {Path(s) for s in v.SEITEN if s not in v.SEITEN_PLATZHALTER}
        return [p for p in alle if p not in weg_seiten], []
    bilder = {p for p in alle if p.parts[0] == 'bilder'}
    weg = sorted(bilder - verwiesene_bilder(alle))
    return [p for p in alle if p not in weg], weg


def verweise_pruefen(texte, dateien, regeln, wo='im Platzhalter', auch=()):
    """Platzhalter: jeder lokale Verweis einer Seite (href, src, jeder Kandidat eines srcset) zeigt auf eine Datei, die mitgeht;
    nach außen nur https. Dazu führen die Verweise jeder Seite (<a href>, <area href>, <form action>) nur dorthin, wohin regeln
    (VERWEISE_PLATZHALTER in veroeffentlichen.py) es erlauben: eigene Seiten und, wenn erlaubt, mailto: und nach außen. Ein Anker
    allein (#globus) bleibt auf der Seite selbst und ist immer erlaubt, wenn es sein Ziel gibt. In der vollen Website prüft der Bau
    so die privaten Seiten (wo: für die Meldung). auch: Namen, die es auf claude.ai gibt, ohne dass die Datei so mitgeht (mit
    --hauptseite steht dort unter index.html die gewählte Seite)."""
    namen = {p.as_posix() for p in dateien} | set(auch)
    probleme = []
    for p, text in texte.items():
        if p.suffix != '.html':
            continue
        if p.as_posix() not in regeln:
            probleme.append(f'{p}: keine Regel in VERWEISE_PLATZHALTER')
        erlaubt, auch_aussen = regeln.get(p.as_posix(), (set(), False))
        html = re.sub(r'(<(script|style)\b[^>]*>).*?(</\2>)', r'\1\3', text, flags=re.S | re.I)
        for tag, attr in re.findall(r'<(a|area|link|script|img|source|iframe|form)\b([^>]*)>', html, re.I):
            paare = re.findall(r'\b(href|src|action)="([^"]*)"', attr)
            paare += [('srcset', k.strip().split()[0]) for w in re.findall(r'\bsrcset="([^"]*)"', attr) for k in w.split(',') if k.strip()]
            for name, ref in paare:
                verweis = tag.lower() in ('a', 'area', 'form')
                if re.match(r'(?:https:)?//|mailto:', ref):
                    if verweis and not auch_aussen:
                        probleme.append(f'{p}: Verweis auf {ref}; diese Seite verweist nur auf {", ".join(sorted(erlaubt))}')
                    continue
                if re.match(r'data:', ref):
                    continue
                if re.match(r'[a-z]+:', ref, re.I):
                    probleme.append(f'{p}: {name}="{ref}"')
                    continue
                pfad = ref.split('#')[0].split('?')[0]
                if not pfad:
                    if verweis and ref[1:] and not re.search(r'\sid="' + re.escape(ref[1:]) + '"', text):
                        probleme.append(f'{p}: Anker {ref} ohne Ziel auf der Seite')
                    continue
                z = os.path.normpath((p.parent / pfad).as_posix())
                if z not in namen:
                    probleme.append(f'{p}: Verweis auf {ref}, die Datei geht nicht mit')
                elif verweis and z not in erlaubt:
                    probleme.append(f'{p}: Verweis auf {ref} ({wo} verweist diese Seite nur auf {", ".join(sorted(erlaubt))}'
                                    f'{", mailto: und nach außen" if auch_aussen else ""})')
    if probleme:
        fehler('Verweise ins Leere oder nicht erlaubt:\n  ' + '\n  '.join(probleme))


def ziel_pruefen(ziel):
    if ziel == QUELLE or QUELLE in ziel.parents or ziel in QUELLE.parents or ziel == Path.home() or ziel == Path(ziel.anchor):
        fehler(f'{ziel} ist kein geeigneter Zielordner (Quelle, darüber oder darin)')
    if ziel.exists():
        if not ziel.is_dir():
            fehler(f'{ziel} ist eine Datei')
        inhalt = list(ziel.iterdir())
        if inhalt and not (ziel / HAUPTSEITE).exists():
            fehler(f'{ziel} ist nicht leer und sieht nicht nach einem früheren Bau aus; bitte selbst leeren')
        if (ziel / '.git').exists():
            fehler(f'{ziel} enthält .git')
        shutil.rmtree(ziel)


def main():
    argumente = sys.argv[1:]
    v = veroeffentlichen_laden()
    aufruf = 'Aufruf: python3 website-c/werkzeuge/artefakt.py [--platzhalter | --website | --hauptseite <seite>] <zielordner>'
    if '--platzhalter' in argumente and '--website' in argumente:
        fehler('--platzhalter und --website schließen einander aus')
    # --hauptseite: eine private Seite als Hauptseite statt index.html (2. Dezember 2026, ein Testlink für die Briefe an Juliet);
    # dieser Bau folgt immer den Regeln des Platzhalters (Impressum und Datenschutz ohne Navigation zu Seiten, die nicht mitgehen)
    hauptseite = HAUPTSEITE
    if '--hauptseite' in argumente:
        i = argumente.index('--hauptseite')
        if i + 1 >= len(argumente) or argumente[i + 1].startswith('-'):
            fehler(aufruf)
        hauptseite = argumente[i + 1]
        del argumente[i:i + 2]
        if hauptseite not in [HAUPTSEITE] + v.PRIVATE_SEITEN:
            fehler(f'--hauptseite {hauptseite}: erlaubt sind {HAUPTSEITE} und die privaten Seiten ({", ".join(v.PRIVATE_SEITEN)})')
    eigene = hauptseite != HAUPTSEITE
    if eigene and '--website' in argumente:
        fehler(f'--hauptseite {hauptseite} baut nach den Regeln des Platzhalters (Impressum und Datenschutz ohne Navigation zu '
               f'Seiten, die nicht mitgehen); --website geht damit nicht')
    ausgabe = 'platzhalter' if '--platzhalter' in argumente or eigene else 'website' if '--website' in argumente else v.AUSGABE
    argumente = [a for a in argumente if a not in ('--platzhalter', '--website')]
    if len(argumente) != 1 or argumente[0].startswith('-'):
        fehler(aufruf)
    if ausgabe not in AUSGABEN:
        fehler(f'AUSGABE in veroeffentlichen.py ist {ausgabe!r}; erlaubt sind {", ".join(AUSGABEN)}')
    platz = ausgabe == 'platzhalter'
    ziel = Path(argumente[0]).expanduser().resolve()
    ziel_pruefen(ziel)

    dateien, weg = dateien_sammeln(v, ausgabe)
    if Path(HAUPTSEITE) not in dateien:
        fehler(f'{HAUPTSEITE} fehlt in {QUELLE}')

    # Texte ohne Kommentare, die Seiten mit umgesetzten Markierungen der Ausgabe; im Platzhalter trägt die Startseite die Schalter.
    # Die Hauptseite verliert ihr Gerüst (mit --hauptseite die gewählte Seite; die Startseite geht dann nicht mit, aus ihr lesen
    # nur buecher_platzhalter und die Prüfung, was Zeitband und Regal zeigen)
    texte = {}
    for p in dateien:
        neu = bereinigen(p, (QUELLE / p).read_text(encoding='utf-8')) if p.suffix in TEXTDATEIEN else None
        if neu is not None and p.suffix == '.html':
            neu = ausgabe_umsetzen(neu, ausgabe, p.as_posix())
        if p == Path(HAUPTSEITE) and platz:
            neu = ausgabe_kennzeichnen(neu)
            # Dieselbe Prüfung der Startseite als Platzhalter wie in der Veröffentlichung (ohne den Text der Skripte)
            probleme = []
            v.platzhalter_seite_pruefen(re.sub(r'(<script\b[^>]*>).*?(</script>)', r'\1\2', neu, flags=re.S | re.I), probleme)
            if probleme:
                fehler('Prüfung der Hauptseite fehlgeschlagen:\n  ' + '\n  '.join(probleme))
        if p == Path(hauptseite):
            neu = hauptseite_umbauen(neu, hauptseite)
        if p == Path('datenschutz.html'):
            neu = tarif_waehlen(neu)
        if neu is not None:
            texte[p] = neu
    seiten_weg = sorted(s for s in v.SEITEN if s not in v.SEITEN_PLATZHALTER) if platz else []
    if platz:
        buecher_vorher = {p: buecher_zahl(texte[Path(p)]) for p in ('daten/buecher.js', 'daten/leseliste.js')}
        texte[Path('daten/buecher.js')], texte[Path('daten/leseliste.js')] = buecher_platzhalter(texte)
        texte[Path('seite.js')] = buch_tabellen_platzhalter(texte)
        if eigene:
            # Mit --hauptseite gehen von den Seiten nur sie selbst, die übrigen privaten Seiten (sie verweisen aufeinander), Impressum
            # und Datenschutz mit
            mit = {hauptseite, 'impressum.html', 'datenschutz.html'} | set(v.PRIVATE_SEITEN)
            andere = {p for p in dateien if p.suffix == '.html' and len(p.parts) == 1 and p.name not in mit}
            seiten_weg = sorted(set(seiten_weg) | {p.name + (' (die Startseite)' if p.name == HAUPTSEITE else '') for p in andere})
            dateien = [p for p in dateien if p not in andere]
            texte = {p: t for p, t in texte.items() if p not in andere}
        # Aus daten/ und bilder/ nur, worauf eine ausgelieferte Datei verweist; kein Verweis ins Leere
        drin = v.verwiesen(dateien, texte, [])
        weg = sorted(p for p in dateien if p not in drin)
        dateien = [p for p in dateien if p in drin]
        texte = {p: t for p, t in texte.items() if p in drin}
        verweise_pruefen(texte, dateien, v.VERWEISE_PLATZHALTER, auch=[HAUPTSEITE] if eigene else [])
        if eigene:
            # Die Hauptseite heißt auf claude.ai index.html: Verweise der übrigen Seiten auf sie zeigen dorthin
            for p in texte:
                if p.suffix == '.html' and p != Path(hauptseite):
                    texte[p] = re.sub(r'(\bhref=")' + re.escape(hauptseite) + r'(?=["#])', r'\1index.html', texte[p])
    else:
        # Volle Website: die privaten Seiten verweisen auch hier nur, wohin VERWEISE_PLATZHALTER es ihnen erlaubt
        verweise_pruefen({Path(s): texte[Path(s)] for s in v.PRIVATE_SEITEN}, dateien, v.VERWEISE_PLATZHALTER, 'auch in der vollen Website')
    # In beiden Ausgaben: keine andere Datei, die mitgeht, verweist auf eine private Seite oder nennt sie (wie in der Veröffentlichung)
    probleme = []
    v.privat_pruefen(dateien, lambda p: texte[p].encode('utf-8') if p in texte else (QUELLE / p).read_bytes(), probleme,
                     [s for s in v.PRIVATE_SEITEN if Path(s) in dateien])
    if probleme:
        fehler('Prüfung der privaten Seiten fehlgeschlagen:\n  ' + '\n  '.join(probleme))

    # Die Hauptseite steht im Zielordner als index.html (mit --hauptseite die gewählte Seite: auf claude.ai heißt die Hauptseite so)
    ablage = lambda p: ziel / (HAUPTSEITE if p == Path(hauptseite) else p)  # noqa: E731
    bereinigt = set()
    for p in dateien:
        ablage(p).parent.mkdir(parents=True, exist_ok=True)
        if p in texte:
            ablage(p).write_text(texte[p], encoding='utf-8', newline='\n')
            bereinigt.add(p)
        else:
            shutil.copy2(QUELLE / p, ablage(p))

    for p in dateien:
        if p not in bereinigt and not filecmp.cmp(QUELLE / p, ablage(p), shallow=False):
            fehler(f'{p} weicht von der Quelle ab')
    for p in bereinigt:
        rest = ablage(p).read_text(encoding='utf-8')
        if '<!--' in rest or (p.suffix == '.css' and '/*' in rest):
            fehler(f'{p}: nach dem Bereinigen steht noch ein Kommentar da')
        if p.suffix == '.html' and MARKIERUNG.search(re.sub(r'(<script\b[^>]*>).*?(</script>)', r'\1\2', rest, flags=re.S | re.I)):
            fehler(f'{p}: Markierung data-nur oder data-verweis übrig')

    groesse = sum(ablage(p).stat().st_size for p in dateien)
    print(f'Bau in {ziel}')
    if eigene:
        andere = [s for s in v.PRIVATE_SEITEN if s != hauptseite]
        print(f'Ausgabe: {ausgabe}, Hauptseite {hauptseite} (dazu {", ".join(andere + ["impressum.html", "datenschutz.html"])} wie im '
              f'Platzhalter, keine andere Seite)')
    else:
        print(f'Ausgabe: {ausgabe}' + (f' (Hauptseite: die Startseite als Platzhalter; dazu {", ".join(v.SEITEN_PLATZHALTER[1:])})'
                                       if platz else ' (die volle Website)')
              + f'; privat: {", ".join(v.PRIVATE_SEITEN)} (verweisen aufeinander, sonst nur auf Anker, Impressum und Datenschutz; keine '
                f'andere Datei nennt sie)')
    print(f'{len(dateien)} Dateien, {groesse / 1024:.1f} KB')
    print(f'Hauptseite: {ziel / HAUPTSEITE} (' + (f'{hauptseite} ' if eigene else '') + 'ohne eigenes Gerüst'
          + ('; auf claude.ai heißt die Hauptseite immer index.html, der Name im Kopf von Impressum und Datenschutz führt dort zu ihr'
             if eigene else '') + ')')
    print(f'Ohne Kommentare: {len(bereinigt)} Dateien')
    print('Ausgelassen: ' + ', '.join(sorted(AUSLASSEN) + seiten_weg + [str(p) + ' (nirgends verwiesen)' for p in weg]))
    if platz and all(Path(p) in texte for p in buecher_vorher):
        print('Bücher für Zeitband und Regal: ' + ', '.join(f'{p} {buecher_zahl(texte[Path(p)])} von {n} Einträgen'
                                                             for p, n in buecher_vorher.items()))

if __name__ == '__main__':
    main()
