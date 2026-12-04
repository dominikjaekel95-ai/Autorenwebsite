#!/usr/bin/env python3
"""Baut aus website-c/ (Version C) den Ordner veroeffentlichung/, den Vercel ausliefert (Root Directory „veroeffentlichung“,
Framework „Other“, kein Build-Schritt; docs/vercel-einrichtung.md). Vercel baut nur neu, wenn sich in veroeffentlichung/ etwas
ändert. Darum entsteht der Ordner nur mit diesem Werkzeug, als bewusster, geprüfter Stand. Von Hand wird darin nichts geändert.

Aufruf (aus einem beliebigen Ordner):
  python3 website-c/werkzeuge/veroeffentlichen.py              die echte Veröffentlichung
  python3 website-c/werkzeuge/veroeffentlichen.py --entwurf    auch mit offenen [[ZU PRÜFEN …]]-Stellen; nennt sie alle
  … --ziel <ordner>                                             woanders hin bauen, etwa zum Ausprobieren
  … --platzhalter                                               für diesen Bau die Platzhalter-Ausgabe, gleich, was AUSGABE sagt
  … --website                                                   für diesen Bau die volle Website, gleich, was AUSGABE sagt

Die Adresse der Website steht an genau einer Stelle: BASIS_URL unten. Aus ihr entstehen Canonical, Open Graph, die
strukturierten Daten, sitemap.xml und robots.txt. Ändert sich die Domain, nur BASIS_URL ändern und neu bauen.

Schalter oben im Werkzeug: TARIF (Tarif bei Vercel, 'pro' oder 'hobby'; None, solange er offen ist) wählt den Absatz zur
Auftragsverarbeitung im Datenschutz (Runde 6, S8). AUSGABE ('website' oder 'platzhalter', 27. Oktober) wählt, was ausgeliefert
wird. Er steht auf 'platzhalter', solange die Website offline ist (Dominik: „Können wir sie wieder offline nehmen?“): so bringt
ein Bau ohne Zusatz nicht aus Versehen die volle Website zurück. Zurück zur vollen Website: AUSGABE = 'website' und neu bauen;
die volle Website bleibt dabei, wie sie vor dem Schalter war (alle Markierungen fallen dort weg). Den Schalter SCHLUSS ('v1' oder
'v2': wie am Desktop der Schluss „Seite im Aufbau.“ kam) gibt es seit dem 7. November nicht mehr, mit dem Schluss selbst (Dominik
zum Testlink: „Um ehrlich zu sein ist das Seite im Aufbau jetzt blöd und kann weg. Sonst okay.“); die Fassung mit beiden, auch mit
--schluss im Aufruf und den Prüfungen dazu: Commit a782659.

Zwei Ausgaben aus derselben Quelle (27. Oktober). Dominik: „Können wir sie wieder offline nehmen? Ich würde einfach einen
Platzhalter auf der Startseite. […] Einfach eine einzelne indizierte Seite ohne Verlinkungen.“, „Dann brauche ich getrennt davon
eine Seite für Satoshi. Das bleibt. Das ist das sogenannte digitale Exposé.“ und zum Platzhalter: „Halte von der Startseite die drei
Elemente. Vita. Globus. Das Regal mit den Projekten und dem Schreibtisch“.
  - 'website': die volle Website mit den elf Seiten, wie unten beschrieben (dazu in beiden Ausgaben die private Seite, unten).
  - 'platzhalter': nur sechs Seiten. Unter / steht die Startseite selbst (index.html) ohne Menü, Werkverzeichnis und „Die ganze
    Bibliothek“, seit dem 6. November mit dem Bücherregal, dem Zeitband (Dominik: „Und ich würde die gelesenen bücher auf der
    Startseite wieder reinnehmen. NUR AUF DER STARTSEITE(!) Nicht die Bibliothek. Nicht die Länder ... Also von der Startseite kann
    man nur zur Vita navigieren. Nicht mehr.“); nach ihm kommt gleich der Fuß (seit dem 7. November ohne den Schluss „Seite im
    Aufbau.“, oben). Das html von / trägt data-ausgabe="platzhalter", nach dem sich Stil und Skript der Seite richten (bis zum
    7. November dazu data-schluss). Unter /satoshi das digitale Exposé, unter /vita die Vita, dazu /impressum, /datenschutz und
    404.html. Indiziert und in der Sitemap sind / und seit dem 6. November /vita
    (Dominik zu seinem neuen Text der Vita: „den kannst du auch auf der Startseite verlinken, der ist sehr bescheiden“; vorher
    sollte man sie „eben nur über Satoshi finden können“); Exposé, Impressum und Datenschutz tragen noindex (auch als X-Robots-Tag
    in vercel.json). Alle übrigen Adressen der elf Seiten, mit und ohne .html, leitet vercel.json mit 307 (nicht dauerhaft, damit
    ein späterer Neustart ohne Altlasten geht) auf / weiter. Strukturierte Daten auf / und /vita: die Person wie in der vollen
    Website (Name, Adresse, Beruf, Kurzvita, Preis, Verein), ohne Werke. Meta-Beschreibung und Open Graph wie auf der
    Startseite. Aus daten/ und bilder/ geht nur mit, worauf eine ausgelieferte Seite, ein Stil oder ein eigenes Skript verweist
    (ohne Kommentare gelesen); Schriften mit Lizenzen, Bibliotheken, Kern und Icons gehen ganz mit. daten/buecher.js und
    daten/leseliste.js gehen nur mit den Büchern mit, die Zeitband und Regal zeigen: im Zeitband die mit Jahr, aus der Leseliste
    nur, was nicht schon im Regal steht, im Regal die vom Nachttisch; was nur die Bibliothek zeigt, bleibt draußen
    (artefakt.buecher_platzhalter; Dominik, 29. Oktober: „Das mit der Bibliothek soll auch alles raus.“); in seite.js behalten die
    Tabellen NACHNAMEN und BERICHTIGT mit Namen und Titeln aus der Bibliothek nur, was diese Bücher brauchen
    (artefakt.buch_tabellen_platzhalter).
    Verweise (Dominik: „ohne Verlinkungen“; Impressum und Datenschutz bleiben, § 5 DDG und DSGVO): Der Bau prüft je Seite, wohin
    ihre Verweise führen dürfen (VERWEISE_PLATZHALTER; ein Anker auf der Seite selbst ist immer erlaubt, wenn es sein Ziel gibt):
    / auf die Vita („Ausführlich in der Vita.“), Impressum, Datenschutz, die Adresse für Anfragen und nach außen; das Exposé auf die
    Vita, Impressum, Datenschutz, Anfragen und nach außen; die Vita auf / (der Name im Kopf), Impressum,
    Datenschutz, Anfragen und nach außen, nicht auf das Exposé („Satoshi“ ist dort Text); Impressum, Datenschutz und 404.html nur
    auf /, Impressum, Datenschutz, Anfragen und nach außen. Auf /satoshi verweist so keine Seite, auch nicht über mehrere Schritte:
    den Link zum Exposé gibt der Autor weiter. Verweise, die erst ein Skript im Browser setzt, sieht der Bau nicht (auf / macht das
    Skript des Platzhalters jeden Verweis auf eine andere eigene Seite außer der Vita zu Text, auch nach Tipps auf Regal und
    Zeitband); darum vor jedem Livegang auch das Prüfprogramm im Browser laufen lassen (docs/todo.md).
  - In beiden setzt der Bau die Markierungen in den Seiten um (artefakt.ausgabe_umsetzen; erklärt auf satoshi.html):
    data-nur="website" nur in der vollen Website, data-nur="expose" und data-nur="platzhalter" nur im Platzhalter,
    data-verweis="website" ein Verweis, der im Platzhalter reiner Text wird. Danach steht keine Markierung mehr da (geprüft), und
    jedes aria-labelledby, aria-describedby und aria-controls zeigt auf eine vorhandene id (geprüft).

Eine private Seite in beiden Ausgaben (2. Dezember 2026, PRIVATE_SEITEN). Dominik: „Ich würde gerne eine neue Subseite machen, die
nicht öffentlich ist ... https://dominikjaekel.de/briefe-an-juliet ... Sie soll nicht öffentlich einsehbar sein ...“ und kurz
darauf: „Es soll ähnlich wie die Satoshi Unterseite sein ... ‚Bitte den Link nur mit Zustimmung des Autors teilen.‘“ Die Seite
briefe-an-juliet.html geht mit, gleich, was AUSGABE sagt, und sieht in beiden Ausgaben gleich aus (sie trägt keine Markierung
data-nur oder data-verweis; geprüft):
  - Unter /briefe-an-juliet (cleanUrls; /briefe-an-juliet.html leitet Vercel mit 308 dorthin), immer mit noindex: im Kopf
    <meta name="robots" content="noindex"> wie auf den übrigen Seiten mit noindex, in vercel.json dazu X-Robots-Tag noindex für
    /briefe-an-juliet, auch in der vollen Website, die sonst keinen X-Robots-Tag kennt (dort als letzte Regel unter headers, im
    Stil der Datei). Nie in der Sitemap, keine strukturierten Daten, keine Weiterleitung.
  - Canonical und Open Graph wie auf den übrigen Seiten, aber mit eigenem Vorschaubild (VORSCHAU, eine Tabelle je Seite mit Bild
    und Alt-Text; ohne Eintrag bilder/vorschau.jpg mit VORSCHAU_ALT), denn der Link wird in WhatsApp und iMessage geteilt, die das
    Bild vor dem Öffnen zeigen. Für die Briefe bilder/vorschau-briefe-an-juliet.jpg, 1200 × 630 wie jedes
    Vorschaubild (geprüft), aus werkzeuge/vorschaubild-briefe-an-juliet.html (node website-c/werkzeuge/bilder.cjs
    briefe-an-juliet rechnet nur dieses Bild): „Briefe an Juliet“ in der Hand der Seite, darunter die Kugel mit dem roten Faden
    von Gran Canaria nach Coburg, links unten die Flaschenpost, das Wichtige im mittigen Quadrat (WhatsApp beschneidet oft so).
    Fehlt das Bild, baut er nicht, mit einer Meldung, die es nennt; steht im Alt-Text in VORSCHAU [[ZU PRÜFEN …]], baut er nur
    als Entwurf (die Meldung nennt die Zeile hier im Werkzeug).
  - Verweise: die Seite nur auf sich selbst (Anker), Impressum und Datenschutz, keine Adresse für Anfragen, nichts nach außen
    (VERWEISE_PLATZHALTER; dieselbe Regel prüft der Bau in der vollen Website). Auf sie verweist keine andere ausgelieferte Datei,
    und keine nennt sie, weder ihren Namen („briefe-an-juliet“, in jeder Schreibung) noch ihren Titel („Briefe an Juliet“): keine
    Seite, kein Stil, kein Skript, keine Daten, nicht sitemap.xml und nicht robots.txt (Bilder und Schriften als Bytes gelesen),
    außer vercel.json mit ihrer Regel. Im Dateinamen trägt ihren Namen nur sie selbst und ihr Vorschaubild. Den Link gibt Dominik
    selbst weiter. Das prüft der Bau in beiden Ausgaben.
  - In der Seite steht „Bitte den Link nur mit Zustimmung des Autors teilen.“ (geprüft), kein Wort vom Testsystem (wie überall)
    und nie Alexa, Amazon oder Echo (geprüft).
  - Ohne die Seite baut er nicht: fehlt website-c/briefe-an-juliet.html, bricht er mit einer Meldung ab, die sie nennt, ehe
    etwas geschrieben ist. Ihre Schrift liegt in schrift/ wie die übrigen und geht wie sie in beiden Ausgaben ganz mit; jede
    Schrift dort braucht ihre Lizenz (OFL-<Name>.txt oder LICENSE-<Name>.txt, deren Name der Anfang des Dateinamens ist), sonst
    baut er nicht.
  - Der Bau für claude.ai (artefakt.py) nimmt die Seite in beiden Ausgaben mit; mit --hauptseite briefe-an-juliet.html baut er
    einen Testlink, dessen Hauptseite die Briefe sind (dort beschrieben).

Teil I, die zweite private Seite (4. Dezember 2026). Dominik: „Kannst du mir eine neue Unterseite für den ersten Brief bauen. Den
man über Briefe an Juliet öffnen kann. Die Seite soll Passwortgeschützt sein“. briefe-an-juliet-teil-1.html, unter
/briefe-an-juliet-teil-1, folgt allen Regeln der privaten Seite oben, mit diesen Unterschieden:
  - Die privaten Seiten dürfen aufeinander verweisen und einander nennen (die Briefe an Juliet mit „Teil I ist angekommen.“ auf
    Teil I, Teil I mit dem Titel zurück); jede andere ausgelieferte Datei nennt keine von ihnen (außer vercel.json mit je einer
    Regel X-Robots-Tag). Teil I zeigt dasselbe Vorschaubild wie die Briefe an Juliet (VORSCHAU).
  - Der Brief steht in Teil I nur verschlüsselt, als JSON in <script type="application/json" id="brief-geheim"> (geschrieben von
    werkzeuge/brief-verschluesseln.cjs, dort beschrieben; Klartext und Passwort nie im Repository). Ein solcher Block wird nicht
    ausgeführt: er bekommt keinen Hash in der CSP. Der Bau prüft seine Form (VERSCHLUESSELT: genau ein gültiger Block mit v 1,
    PBKDF2-SHA256, mindestens 600000 Durchläufen, 16 Byte Salz, 12 Byte IV und Daten in Base64), dass sonst kein
    <script type="application/json"> in einer Seite steht und dass im HTML der Seite (ohne Skripte) nichts vom Brief offen steht
    (keine Anrede, kein Absatz, keine Randzeichnung des Briefs: class="anrede", "absatz", "gruss", "rand", data-anker).

Was der Bau tut:
  - Er kopiert website-c/ ohne werkzeuge/, README.md, versteckte Dateien und ohne Bilder aus bilder/, auf die nichts verweist.
    Alle Seiten behalten ihr Gerüst (<!doctype>, <html>, <head>, <body>), auch index.html.
  - Aus HTML, CSS und den eigenen Skripten (nicht aus lib/) entfernt er alle Kommentare, wie werkzeuge/artefakt.py.
  - Adressen ohne .html (Runde 6, S6): vercel.json hat "cleanUrls": true, Vercel liefert vita.html unter /vita aus und leitet
    /vita.html (auch /vita.html/) mit 308 dorthin weiter, ebenso /index.html auf /. Der Bau schreibt darum jeden internen
    Verweis auf eine der elf Seiten (und die private) um, „vita.html“ und „/vita.html“ auf „/vita“, „index.html“ auf „/“, Anker bleiben
    („bibliothek.html#zeit-1“ wird „/bibliothek#zeit-1“): in href der Seiten und in den Zeichenketten der eigenen Skripte
    (FSeite.SEITEN in seite.js). In website-c/ bleiben die .html-Verweise, der Testlink auf claude.ai braucht sie.
  - Im Datenschutz lässt er nach TARIF eine der beiden Fassungen des Absatzes zur Auftragsverarbeitung stehen
    (data-tarif="pro" oder "hobby") und löscht die andere und die Markierung davor; mit TARIF = None bleiben alle drei.
  - In den Kopf jeder Seite außer 404.html schreibt er Canonical, og:title (der <title>), og:description (die vorhandene
    Meta-Beschreibung), og:url, og:image (bilder/vorschau.jpg, für eine Seite mit eigenem Eintrag in VORSCHAU ihr Bild) mit
    og:image:alt, og:locale de_DE und twitter:card summary_large_image.
  - Strukturierte Daten (Runde 6, S5) als <script type="application/ld+json"> im Kopf, nicht ausführbar, darum ohne Hash in
    der CSP: Person auf der Startseite und der Vita, Book auf Satoshi, BookSeries mit den drei Bänden auf Ursprünge. Alles
    kommt aus den Seiten selbst (Kurzvita, Überschriften, Meta-Beschreibungen) oder aus den festen Angaben unten (PERSON_*),
    nichts Erfundenes, keine Geburtsdaten, keine Anschrift; sameAs aus PROFILE in seite.js, solange es leer ist, ohne.
  - Die Skripte, die in den Seiten stehen (<script> ohne src), bleiben, wo sie sind. Für jedes trägt er den SHA-256-Hash
    seines Texts in script-src der Content-Security-Policy in vercel.json ein (in website-c/vercel.json steht nur 'self').
    So erlaubt die CSP genau diese Skripte und kein anderes, ohne 'unsafe-inline'.
  - Er schreibt sitemap.xml mit den elf Seiten und robots.txt (alles erlaubt, Verweis auf die Sitemap). lastmod ist das Datum
    des Baus, außer eine Seite (mit ihren Skripten und Stilen) ist gleich geblieben: dann bleibt das lastmod des letzten Baus.
    Die private Seite steht nie darin, auch robots.txt nennt sie nicht (ein Disallow verriete die Adresse).
    Seiten mit noindex fehlen in der Sitemap: im Entwurf die mit offenen Stellen, und lesen.html, solange daten/texte.js keinen
    Text hat (Runde 6, S3). Dann trägt lesen.html auch noindex. Ebenso erzaehlungen.html und untertext.html, solange es keinen
    Text ihrer Art gibt (Dominik, 24. Oktober: „Erzählungen und Untertext bis zum ersten Text rausnehmen“). Das prüft der Bau
    jedes Mal selbst; mit dem ersten Text stehen die Seiten wieder in der Sitemap, ohne noindex.
  - vercel.json, 404.html, die Icons und die Vorschaubilder gehen mit.
  - Steht in einer ausgelieferten Datei noch „[[ZU PRÜFEN“, baut er nicht, außer mit --entwurf. Dann nennt er jede Stelle, und
    die Seiten mit offenen Stellen bekommen <meta name="robots" content="noindex">, damit kein Entwurf in Suchmaschinen landet.
  - Ist in seite.js NEWSLETTER = true, aber der Abschnitt „Newsletter“ fehlt im Datenschutz oder der Dank nach dem Eintragen
    (POST_DANKE) ist leer oder spricht vom Testsystem, baut er nicht.

Er baut zuerst in einen versteckten Ordner neben dem Ziel und prüft dort: keine Kommentare, jedes Skript in einer Seite hat
seinen Hash in der CSP (die strukturierten Daten sind gültiges JSON mit Adressen ohne .html), keine Ereignis-Attribute (onclick=) und keine javascript:-Verweise, keine Ressource von fremden
Servern, Verweise nach außen nur aus AUSSEN_ERLAUBT (mit rel="noopener", ohne target), jeder lokale Verweis zeigt auf eine
ausgelieferte Datei und kein interner Verweis endet noch auf .html, jede Seite hat Icons und Vorschau-Angaben, kein Wort vom
Testsystem (auch nicht von claude.ai oder Anthropic) in den Seiten, Stilen und eigenen Skripten, vercel.json hat alle Header, die
private Seite hat noindex, X-Robots-Tag, Dominiks Bitte und nur ihre Verweise, und keine andere Datei nennt sie (oben). Erst wenn
alles stimmt, ersetzt er das Ziel. Ein abgebrochener Bau lässt den alten Stand stehen. Dazu für Teil I: der verschlüsselte Brief
hat seine Form, und nichts vom Brief steht offen in der Seite (oben).
"""
import base64
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True   # kein __pycache__ in werkzeuge/
sys.path.insert(0, str(Path(__file__).resolve().parent))
import artefakt  # noqa: E402  (die Bereinigung der Kommentare ist dieselbe wie für claude.ai)

# ---------- Die eine Stelle für die Adresse ----------
BASIS_URL = 'https://dominikjaekel.de'

# ---------- Schalter: Tarif bei Vercel (Runde 6, S8) ----------
# Vercels Data Processing Addendum nennt nach der Recherche der zweiten Sitzung nur Kunden auf Pro und Enterprise. Auf dem
# Hobby-Tarif ist der Satz „Dafür gilt ein Vertrag zur Auftragsverarbeitung (Art. 28 DSGVO) …“ nicht haltbar. datenschutz.html hat
# darum zwei Fassungen des Absatzes: 'pro' (mit dem Vertrag) und 'hobby' (ohne ihn). None: noch offen, dann bleiben beide und die
# Markierung [[ZU PRÜFEN: Tarif bei Vercel, pro oder hobby]] stehen, und der Bau geht nur als Entwurf. Der Bau für claude.ai
# (artefakt.py) folgt demselben Schalter.
# 24. Oktober 2026: Hobby. Dominik: „Vercel Hobby“; die Zwischenmeldung 2 der Vercel-Sitzung (live gelesen) bestätigt: „Tarif ist
# und bleibt Hobby“, das DPA gilt nur für Pro und Enterprise. Bewirbt die Seite später ein Buch zum Kauf, ist Pro nötig: dann
# TARIF = 'pro' und neu bauen (docs/todo.md).
TARIF = 'hobby'

# ---------- Schalter: Ausgabe (27. Oktober) ----------
# 'website': die volle Website. 'platzhalter': der Platzhalter unter / mit dem digitalen Exposé unter /satoshi (oben im Kopf des
# Werkzeugs beschrieben). --platzhalter oder --website im Aufruf gilt für einen Bau, ohne den Schalter zu ändern. Der Bau für
# claude.ai (artefakt.py) folgt demselben Schalter. Er steht auf 'platzhalter', solange die Website offline ist: dann bringt ein
# Bau ohne Zusatz nicht aus Versehen die volle Website zurück. Zurück zur vollen Website: hier 'website' eintragen und neu bauen
AUSGABE = 'platzhalter'
SEITEN_PLATZHALTER = ['index.html', 'satoshi.html', 'vita.html', 'impressum.html', 'datenschutz.html']
# Seit dem 6. November ist die Vita öffentlich (Dominik zu seinem neuen Text der Vita: „den kannst du auch auf der Startseite
# verlinken, der ist sehr bescheiden“): indiziert, in der Sitemap, mit der Person in den strukturierten Daten wie in der vollen Website
NOINDEX_PLATZHALTER = {'satoshi.html', 'impressum.html', 'datenschutz.html'}
LD_PLATZHALTER = {'index.html': 'Person', 'vita.html': 'Person'}
# Wohin im Platzhalter jede Seite verweisen darf (<a href>, <area href>, <form action>): die eigenen Seiten und ob dazu mailto: und
# Verweise nach außen (AUSSEN_ERLAUBT) sein dürfen; ein Anker auf der Seite selbst (#globus) ist immer erlaubt. Dominik: „Einfach
# eine einzelne indizierte Seite ohne Verlinkungen.“ Impressum und Datenschutz bleiben (§ 5 DDG, DSGVO). Die Vita ist seit dem
# 6. November öffentlich: / verweist mit „Ausführlich in der Vita.“ auf sie, und nur auf sie (Dominik, 6. November: „Also von der
# Startseite kann man nur zur Vita navigieren. Nicht mehr.“), das Exposé weiter mit „Dominik Jäkel“ in den Eckdaten
# (Dominik, 27. Oktober: „Du sollst von Satoshi auf meine Vita verweisen. Die Vita soll nicht tot sein.“). Auf das Exposé
# (satoshi.html) verweist keine Seite mehr, auch die Vita nicht: so ist es von / aus auch über mehrere Schritte nicht zu erreichen,
# den Link gibt der Autor weiter. Die übrigen Seiten führen zurück auf / (der Name im Kopf, „Zur Startseite“; die Vita bis zum
# 6. November abends auch mit „auf dem Globus“, Dominik: „Nimm den Satz in der Vita nochmal raus“)
VERWEISE_PLATZHALTER = {
    'index.html': ({'vita.html', 'impressum.html', 'datenschutz.html'}, True),
    'satoshi.html': ({'satoshi.html', 'vita.html', 'impressum.html', 'datenschutz.html'}, True),
    'vita.html': ({'index.html', 'vita.html', 'impressum.html', 'datenschutz.html'}, True),
    'impressum.html': ({'index.html', 'impressum.html', 'datenschutz.html'}, True),
    'datenschutz.html': ({'index.html', 'impressum.html', 'datenschutz.html'}, True),
    '404.html': ({'index.html', 'impressum.html', 'datenschutz.html'}, True),
    # Die Briefe an Juliet (2. Dezember 2026; Dominik: „die nicht öffentlich ist“): nur Anker auf der Seite selbst, Impressum und
    # Datenschutz (§ 5 DDG, DSGVO); keine Adresse für Anfragen, nichts nach außen, keine andere eigene Seite. Dieselbe Regel gilt
    # in der vollen Website (pruefen). Seit dem 4. Dezember verweisen die beiden privaten Seiten aufeinander: die Briefe an Juliet
    # auf Teil I („Teil I ist angekommen.“), Teil I mit dem Titel zurück
    'briefe-an-juliet.html': ({'briefe-an-juliet-teil-1.html', 'impressum.html', 'datenschutz.html'}, False),
    'briefe-an-juliet-teil-1.html': ({'briefe-an-juliet.html', 'impressum.html', 'datenschutz.html'}, False),
}

# ---------- Private Seiten (2. Dezember 2026) ----------
# Dominik: „Ich würde gerne eine neue Subseite machen, die nicht öffentlich ist ... https://dominikjaekel.de/briefe-an-juliet ...
# Sie soll nicht öffentlich einsehbar sein ...“, kurz darauf: „Es soll ähnlich wie die Satoshi Unterseite sein ... ‚Bitte den Link
# nur mit Zustimmung des Autors teilen.‘“
# Eine private Seite geht in beiden Ausgaben mit, gleich, was AUSGABE sagt (oben im Kopf des Werkzeugs beschrieben): immer noindex
# (im Kopf und als X-Robots-Tag), nie in der Sitemap, keine strukturierten Daten, keine Weiterleitung; sie verweist nur auf sich
# selbst (Anker), Impressum und Datenschutz (VERWEISE_PLATZHALTER), und keine andere ausgelieferte Datei verweist auf sie oder nennt
# sie (außer vercel.json). Den Link gibt Dominik selbst weiter. Sie steht nicht in FSeite.SEITEN (seite.js) und nicht in SEITEN.
# Seit dem 4. Dezember zwei: die Briefe an Juliet und Teil I (Dominik: „Kannst du mir eine neue Unterseite für den ersten Brief bauen.
# Den man über Briefe an Juliet öffnen kann. Die Seite soll Passwortgeschützt sein“). Die privaten Seiten dürfen aufeinander verweisen
# und einander nennen; alle übrigen Regeln gelten für jede
PRIVATE_SEITEN = ['briefe-an-juliet.html', 'briefe-an-juliet-teil-1.html']
# Seiten, in denen ein Brief verschlüsselt steht (werkzeuge/brief-verschluesseln.cjs): genau ein JSON-Block mit der id GEHEIM_ID in
# der Form von GEHEIM_FORM; im HTML ohne Skripte nichts vom Brief (BRIEF_OFFEN). Sonst steht in keiner Seite ein JSON-Block
VERSCHLUESSELT = {'briefe-an-juliet-teil-1.html'}
GEHEIM_ID = 'brief-geheim'
GEHEIM_ITER = 600000
BRIEF_OFFEN = re.compile(r'class="(?:[^"]*\s)?(?:anrede|absatz|gruss|rand)(?:\s[^"]*)?"|\sdata-anker=|\sdata-zu=')
# Was in jeder privaten Seite stehen muss, in Dominiks Wortlaut, und was nie (dazu wie überall kein Wort vom Testsystem)
PRIVAT_BITTE = 'Bitte den Link nur mit Zustimmung des Autors teilen.'
PRIVAT_NIE = re.compile(r'\b(?:Alexa|Amazon|Echo)\b', re.I)

# ---------- Der Schalter für den Schluss des Platzhalters ist weg (7. November) ----------
# SCHLUSS wählte vom 27. Oktober an, wie am Desktop nach dem Rollen „Seite im Aufbau.“ kam: 'v1' „Alles verblasst“ (die Vorgabe) oder
# 'v2' „Der Globus bleibt“; --schluss v1|v2 im Aufruf galt für einen Bau, artefakt.py folgte ihm. Dominik am 7. November zum Testlink:
# „Um ehrlich zu sein ist das Seite im Aufbau jetzt blöd und kann weg. Sonst okay.“ Seitdem gibt es weder den Schluss noch den
# Schalter; nach dem Bücherregal folgt der Fuß. Die Fassung mit beiden: Commit a782659

QUELLE = Path(__file__).resolve().parents[1]
ZIEL = QUELLE.parent / 'veroeffentlichung'
AUSLASSEN = {'werkzeuge', 'README.md'}
TEXTDATEIEN = ('.html', '.css', '.js')
FEHLERSEITE = '404.html'
VORSCHAUBILD = 'bilder/vorschau.jpg'
# Die Rolle wie im Kopf der Seiten und auf dem Bild (Dominik, 29. Oktober: „Und schreib nur noch schrifsteller. Nicht mehr
# schrifsteller und Reisender“), dann der erste Satz der Startseite, wie er auf dem Bild steht (seit dem 6. November abends:
# „Dominik Jäkel schreibt seit Jahren unter fremden Namen. Sein Debütroman trägt den berühmtesten.“; am Nachmittag „Dominik Jäkel,
# Jahrgang 1995, schreibt seit vielen Jahren über Geld und Technologie – meist unter den Namen anderer Leute.“, davor „Dominik Jäkel
# schreibt tagsüber unter fremden Namen und abends unter seinem eigenen.“)
VORSCHAU_ALT = ('Dominik Jäkel, Schriftsteller. Dominik Jäkel schreibt seit Jahren unter fremden Namen. Sein Debütroman trägt den '
                'berühmtesten. Rechts ein Globus mit Europa und Afrika.')
# Das Vorschaubild für geteilte Links je Seite: (Bild, Alt-Text), ein JPEG mit 1200 × 630 (so steht es in og:image:width und
# :height; geprüft). Eine Seite ohne eigenen Eintrag zeigt VORSCHAUBILD mit VORSCHAU_ALT. Die Briefe an Juliet bekommen ein eigenes
# (2. Dezember 2026; WhatsApp und iMessage zeigen es vor dem Öffnen des Links), gerechnet
# aus werkzeuge/vorschaubild-briefe-an-juliet.html (node website-c/werkzeuge/bilder.cjs briefe-an-juliet); fehlt es in website-c/,
# baut er nicht. Der Alt-Text beschreibt nur, was zu sehen ist. Steht der Faden auf der Seite in Tinte (--faden: var(--tinte) in
# briefe-an-juliet.html, ebenso in der Vorlage, dann das Bild neu rechnen), heißt es hier „ein Faden“ statt „ein roter Faden“
VORSCHAU_BRIEFE = ('bilder/vorschau-briefe-an-juliet.jpg',
                   'Briefe an Juliet, mit der Hand geschrieben. Darunter ein Globus mit einem roten Faden von Gran Canaria '
                   'nach Coburg, links unten eine Flaschenpost.')
# Teil I zeigt dasselbe Bild wie die Briefe an Juliet (4. Dezember 2026)
VORSCHAU = {
    'briefe-an-juliet.html': VORSCHAU_BRIEFE,
    'briefe-an-juliet-teil-1.html': VORSCHAU_BRIEFE,
}
# Die Seiten in der Reihenfolge von FSeite.SEITEN (seite.js); die Startseite steht unter „/“
SEITEN = ['index.html', 'satoshi.html', 'ursprung.html', 'erzaehlungen.html', 'untertext.html', 'laender.html', 'bibliothek.html',
          'vita.html', 'lesen.html', 'impressum.html', 'datenschutz.html']
PFLICHT = ['vercel.json', FEHLERSEITE, 'favicon.svg', 'favicon-32.png', 'apple-touch-icon.png', 'icon-512.png', VORSCHAUBILD]
MARKER = re.compile(r'\[\[ZU PRÜFEN[^\]]*\]\]|\[\[ZU PRÜFEN')
TESTSYSTEM = re.compile(r'Testsystem|Testseite|Testphase|claude\.ai|Anthropic', re.I)
# Verweise nach außen, die sein dürfen, und nur diese (Runde 5, R4; vorher nur das Autorenforum). Jeder ist ein <a href> mit
# rel="noopener" und ohne target und lädt nichts, bevor man ihn anklickt. In Daten (daten/inhalt.js) steht ein solcher Verweis als
# href: '…' und wird von FSeite.textMitVerweis gesetzt. Ein neuer Verweis nach außen kommt zuerst hier hinein
AUSSEN_ERLAUBT = {
    'https://autorenforum-berlin.de/',
    # Die Vita (Dominiks Bio vom 6. November): die Strategieberatung, für die er arbeitet, und sein berufliches Profil (die Adresse
    # genau so, wie er sie geschickt hat, prozentkodiert; nur im Hinweis auf das Profil, nicht in PROFILE in seite.js)
    'https://www.simon-kucher.com/de',
    'https://www.linkedin.com/in/dominik-j%C3%A4kel-3b861615a/',
    'https://www.a-e-johann.de/der-a-e-johann-preis',
    'https://de.wikipedia.org/wiki/Byzantinischer_Fehler',
    'https://satoshi.nakamotoinstitute.org/',
    # Datenschutz, Hosting: die Datenschutzerklärung von Vercel und das Data Processing Addendum (nur in der Fassung für Pro)
    # (Zwischenmeldung 2 der Vercel-Sitzung, 24.10.2026)
    'https://vercel.com/legal/privacy-policy',
    'https://vercel.com/legal/dpa',
}
# Was die Content-Security-Policy mindestens sagen muss (script-src bekommt dazu die Hashes)
CSP_SOLL = {
    'default-src': ["'self'"], 'script-src': ["'self'"], 'style-src': ["'self'", "'unsafe-inline'"], 'img-src': ["'self'", 'data:'],
    'font-src': ["'self'"], 'connect-src': ["'self'"], 'frame-ancestors': ["'none'"], 'base-uri': ["'self'"],
    'form-action': ["'self'"], 'object-src': ["'none'"],
}
# Strukturierte Daten (Runde 6, S5). Was nicht aus den Seiten kommt, steht hier: Name, Beruf, Preis, Verein (höchstens das
# Autorenforum, mit seiner Adresse aus AUSSEN_ERLAUBT). Keine Geburtsdaten, keine Anschrift, kein Verlag, kein Datum (Satoshi ist
# noch nicht erschienen). sameAs kommt aus PROFILE in seite.js, sobald dort Profile stehen (LinkedIn nicht: das steht seit dem
# 6. November nur im Hinweis auf das Profil in der Vita)
PERSON_NAME = 'Dominik Jäkel'
PERSON_BERUF = 'Schriftsteller'
PERSON_PREIS = 'A.-E.-Johann-Preis (2022)'
PERSON_VEREIN = {'@type': 'Organization', 'name': 'Autorenforum Berlin e. V.', 'url': 'https://autorenforum-berlin.de/'}
LD_SEITEN = {'index.html': 'Person', 'vita.html': 'Person', 'satoshi.html': 'Book', 'ursprung.html': 'BookSeries'}
LD_VERBOTEN = {'birthDate', 'birthPlace', 'address', 'homeLocation', 'telephone', 'email', 'publisher', 'datePublished',
               'isbn', 'gender', 'nationality'}
# lesen.html steht nur in der Sitemap und ohne noindex, wenn daten/texte.js mindestens einen Text hat (Runde 6, S3)
LESESEITE = 'lesen.html'
# erzaehlungen.html und untertext.html ebenso, solange es keinen Text ihrer Art gibt (Dominik, 24. Oktober: „Erzählungen und
# Untertext bis zum ersten Text rausnehmen“); die Seiten bleiben in der Navigation und sagen „Die ersten … folgen.“
LISTENSEITEN = {'erzaehlungen.html': 'erzaehlung', 'untertext.html': 'untertext'}
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
SLUG_BELEGT = {'inhalt', 'kontakt', 'kontakt-titel', 'nav-liste', 'lesen'}   # wie BELEGT in FSeite.texte (seite.js)
HEADER_SOLL = {
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'strict-origin-when-cross-origin',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), interest-cohort=()',
}


def fehler(text):
    sys.exit('veroeffentlichen.py: ' + text)


artefakt.fehler = fehler


def adresse(seite):
    """Die Adresse einer Seite bei Vercel mit cleanUrls: index.html ist /, vita.html ist /vita."""
    return '/' if seite == 'index.html' else '/' + seite.removesuffix('.html')


def url_fuer(seite):
    return BASIS_URL + adresse(seite)


def vorschau(seite):
    """Bild und Alt-Text der Vorschau für geteilte Links (og:image) einer Seite: aus VORSCHAU, sonst VORSCHAUBILD und VORSCHAU_ALT."""
    return VORSCHAU.get(seite, (VORSCHAUBILD, VORSCHAU_ALT))


def jpeg_groesse(datei):
    """(Breite, Höhe) eines JPEG aus seinem ersten SOF-Block; None, wenn die Datei kein JPEG ist oder keinen hat."""
    d = Path(datei).read_bytes()
    if d[:2] != b'\xff\xd8':
        return None
    i = 2
    while i + 9 <= len(d):
        if d[i] != 0xff:
            return None
        marke = d[i + 1]
        if marke == 0xff:                                   # Füllbyte
            i += 1
            continue
        if marke == 0x01 or 0xd0 <= marke <= 0xd8:          # Marken ohne Länge
            i += 2
            continue
        if 0xc0 <= marke <= 0xcf and marke not in (0xc4, 0xc8, 0xcc):
            return int.from_bytes(d[i + 7:i + 9], 'big'), int.from_bytes(d[i + 5:i + 7], 'big')
        i += 2 + int.from_bytes(d[i + 2:i + 4], 'big')
    return None


SEITENVERWEIS = re.compile(r'(?:\./|/)?([a-z0-9-]+\.html)(#[^"\'\s]*)?')


def sauberer_verweis(ref):
    """„vita.html“, „./vita.html“ oder „/vita.html“ (mit Anker) als „/vita“ (mit Anker); None, wenn ref keine der elf Seiten und keine
    private Seite ist."""
    m = SEITENVERWEIS.fullmatch(ref)
    if not m or m.group(1) not in SEITEN + PRIVATE_SEITEN:
        return None
    return adresse(m.group(1)) + (m.group(2) or '')


JS_SEITE = re.compile(r'([\'"])([a-z0-9-]+\.html(?:#[^\'"\s]*)?)\1')


def js_verweise(js):
    """Zeichenketten in Skripten, die genau eine Seite nennen ('vita.html'), werden ihre Adresse ('/vita')."""
    return JS_SEITE.sub(lambda m: m.group(1) + (sauberer_verweis(m.group(2)) or m.group(2)) + m.group(1), js)


def verweise_umschreiben(p, text):
    """Interne Verweise ohne .html (cleanUrls, Runde 6, S6): in href der Seiten und in den Zeichenketten der eigenen Skripte und
    der Skripte in den Seiten. Anker bleiben, Verweise nach außen und auf andere Dateien bleiben unberührt."""
    if p.parts[0] == 'lib':
        return text
    if p.suffix == '.js':
        return js_verweise(text)
    if p.suffix != '.html':
        return text
    text = re.sub(r'(\bhref=")([^"]*)"', lambda m: m.group(1) + (sauberer_verweis(m.group(2)) or m.group(2)) + '"', text)
    return re.sub(r'(<script>)(.*?)(</script>)', lambda m: m.group(1) + js_verweise(m.group(2)) + m.group(3), text, flags=re.S)


# ---------- Dateien ----------
def dateien_sammeln():
    alle = []
    for ordner, unterordner, namen in os.walk(QUELLE):
        rel = Path(ordner).relative_to(QUELLE)
        unterordner[:] = sorted(u for u in unterordner if not u.startswith('.') and (rel / u).as_posix() not in AUSLASSEN)
        for name in sorted(namen):
            p = rel / name
            if not name.startswith('.') and p.as_posix() not in AUSLASSEN:
                alle.append(p)
    return alle


def seiten_pruefen(seiten):
    """Die Seiten in website-c/ (ohne 404.html) sind die elf aus SEITEN und die privaten aus PRIVATE_SEITEN. Fehlt eine private
    Seite, bricht der Bau mit einer Meldung ab, die sie nennt (auch artefakt.py prüft so)."""
    for s in PRIVATE_SEITEN:
        if s not in seiten:
            fehler(f'website-c/{s} fehlt: die private Seite (PRIVATE_SEITEN in werkzeuge/veroeffentlichen.py) gehört zu jedem Bau, '
                   f'in beiden Ausgaben. Ohne sie baut das Werkzeug nicht; erst die Seite nach website-c/ legen, dann bauen')
    if seiten != set(SEITEN) | set(PRIVATE_SEITEN):
        fehler(f'Die Seiten in website-c/ sind nicht die elf aus SEITEN und die privaten aus PRIVATE_SEITEN: zu viel '
               f'{sorted(seiten - set(SEITEN) - set(PRIVATE_SEITEN))}, es fehlt {sorted(set(SEITEN) - seiten)}')


def vorher_pruefen(dateien, ausgabe='website'):
    namen = {p.as_posix() for p in dateien}
    for p in PFLICHT:
        if p not in namen:
            fehler(f'{p} fehlt in {QUELLE} (Icons und Vorschaubild: werkzeuge/favicon.py, dann werkzeuge/bilder.cjs)')
    for p in ('robots.txt', 'sitemap.xml'):
        if p in namen:
            fehler(f'website-c/{p} gibt es; beide schreibt nur der Bau (aus BASIS_URL). Bitte die Datei entfernen')
    if ausgabe not in artefakt.AUSGABEN:
        fehler(f'AUSGABE ist {ausgabe!r}; erlaubt sind {", ".join(artefakt.AUSGABEN)}')
    seiten_pruefen({p.name for p in dateien if p.suffix == '.html' and len(p.parts) == 1} - {FEHLERSEITE})
    # Jedes Vorschaubild (VORSCHAU, sonst VORSCHAUBILD) liegt in website-c/, als JPEG mit 1200 × 630 wie in og:image:width und :height
    for seite in SEITEN + PRIVATE_SEITEN:
        bild, alt = vorschau(seite)
        if bild not in namen:
            fehler(f'{bild} fehlt in website-c/: das Vorschaubild von {seite} für geteilte Links (og:image, JPEG mit 1200 × 630; '
                   f'VORSCHAU in werkzeuge/veroeffentlichen.py). Ohne das Bild baut das Werkzeug nicht')
        if jpeg_groesse(QUELLE / bild) != (1200, 630):
            fehler(f'website-c/{bild} (Vorschaubild von {seite}) ist kein JPEG mit 1200 × 630, sondern '
                   f'{" × ".join(map(str, jpeg_groesse(QUELLE / bild) or ())) or "kein lesbares JPEG"}')
        if not alt.strip():
            fehler(f'VORSCHAU: das Vorschaubild von {seite} hat keinen Alt-Text')
    # Eine private Seite sieht in beiden Ausgaben gleich aus: keine Markierung data-nur oder data-verweis (ohne Kommentare und
    # ohne den Text ihrer Skripte gelesen)
    for s in PRIVATE_SEITEN:
        text = artefakt.html_ohne_kommentare((QUELLE / s).read_text(encoding='utf-8'))
        if artefakt.MARKIERUNG.search(re.sub(r'(<script\b[^>]*>).*?(</script>)', r'\1\2', text, flags=re.S | re.I)):
            fehler(f'{s}: Markierung data-nur oder data-verweis; die private Seite zeigt in beiden Ausgaben dasselbe')
    # Jede Schrift in schrift/ mit ihrer Lizenz (2. Dezember 2026, für die Schrift der Briefe an Juliet): OFL-<Name>.txt oder
    # LICENSE-<Name>.txt, deren Name, klein geschrieben, der Dateiname der Schrift ist oder sein Anfang vor einem Bindestrich
    # (OFL-Vollkorn.txt für vollkorn.woff2 und vollkorn-kursiv.woff2, OFL-IM-Fell-French-Canon.txt für im-fell-french-canon.woff2)
    lizenzen = [re.fullmatch(r'(?:OFL|LICENSE)-(.+)\.txt', p.name).group(1).lower() for p in dateien
                if p.parts[0] == 'schrift' and re.fullmatch(r'(?:OFL|LICENSE)-.+\.txt', p.name)]
    for p in dateien:
        if p.parts[0] == 'schrift' and p.suffix in ('.woff2', '.woff', '.ttf', '.otf') \
                and not any(p.stem == n or p.stem.startswith(n + '-') for n in lizenzen):
            fehler(f'website-c/{p.as_posix()}: keine Lizenz in schrift/ (OFL-<Name>.txt oder LICENSE-<Name>.txt, etwa '
                   f'OFL-Vollkorn.txt für vollkorn.woff2); jede Schrift geht mit ihrer Lizenz')
    js = (QUELLE / 'seite.js').read_text(encoding='utf-8')
    m = re.search(r'^\s*const NEWSLETTER = (true|false);', js, re.M)
    if not m:
        fehler('seite.js: „const NEWSLETTER = true|false;“ nicht gefunden')
    if m.group(1) == 'true':
        if 'id="d-newsletter"' not in (QUELLE / 'datenschutz.html').read_text(encoding='utf-8'):
            fehler('NEWSLETTER ist true, aber im Datenschutz fehlt der Abschnitt „Newsletter“ (docs/newsletter-datenschutz-entwurf.md)')
        dank = re.search(r"^\s*const POST_DANKE = '([^']*)';", js, re.M)
        if not dank or not dank.group(1).strip() or TESTSYSTEM.search(dank.group(1)):
            fehler('NEWSLETTER ist true, aber POST_DANKE in seite.js ist leer oder spricht vom Testsystem (Dank passend zum Dienst eintragen)')
    try:
        json.loads((QUELLE / 'vercel.json').read_text(encoding='utf-8'))
    except ValueError as e:
        fehler(f'vercel.json ist kein gültiges JSON: {e}')
    if not re.fullmatch(r'https://[a-z0-9.-]+\.[a-z]{2,}', BASIS_URL):
        fehler(f'BASIS_URL {BASIS_URL!r} hat nicht die Form https://name.tld (ohne Schrägstrich am Ende)')


# ---------- Texte zum Lesen (Runde 6, S3) ----------
def texte_zaehlen():
    """Wie viele Texte daten/texte.js hat: die Einträge in window.TEXTE mit einem gültigen slug, ohne Kommentare gelesen (das
    Beispiel im Kommentar zählt nicht). seite.js prüft dazu art und titel; hier zählt, ob überhaupt ein Text eingetragen ist."""
    js = artefakt.js_ohne_kommentare((QUELLE / 'daten' / 'texte.js').read_text(encoding='utf-8'))
    m = re.search(r'window\.TEXTE\s*=\s*\[(.*)\]\s*;?\s*$', js, re.S)
    if not m:
        fehler('daten/texte.js: „window.TEXTE = [ … ];“ nicht gefunden')
    innen = m.group(1).strip()
    slugs = [s for s in re.findall(r'\bslug\s*:\s*[\'"]([^\'"]*)[\'"]', innen) if SLUG.match(s) and s not in SLUG_BELEGT]
    if innen and not slugs:
        fehler('daten/texte.js: window.TEXTE hat Einträge, aber keinen mit gültigem slug (Kleinbuchstaben, Ziffern, Bindestriche)')
    return len(slugs), texte_arten(innen)


def eintraege(innen):
    """Die Einträge der Liste window.TEXTE als Quelltext, je ein { … } auf oberster Ebene (Zeichenketten übersprungen)."""
    teile, tiefe, anfang, zeichen, i = [], 0, 0, None, 0
    while i < len(innen):
        c = innen[i]
        if zeichen:
            if c == '\\':
                i += 1
            elif c == zeichen:
                zeichen = None
        elif c in '\'"`':
            zeichen = c
        elif c == '{':
            if tiefe == 0:
                anfang = i
            tiefe += 1
        elif c == '}':
            tiefe -= 1
            if tiefe == 0:
                teile.append(innen[anfang:i + 1])
        i += 1
    return teile


def texte_arten(innen):
    """Die Arten ('erzaehlung', 'untertext', 'laenderguide'), von denen es mindestens einen Text mit gültigem slug gibt."""
    arten = set()
    for e in eintraege(innen):
        slug = re.search(r'(?:^|[{,\s])slug\s*:\s*[\'"]([^\'"]*)[\'"]', e)
        art = re.search(r'(?:^|[{,\s])art\s*:\s*[\'"]([^\'"]*)[\'"]', e)
        if slug and art and SLUG.match(slug.group(1)) and slug.group(1) not in SLUG_BELEGT:
            arten.add(art.group(1))
    return arten


# ---------- Datenschutz: Tarif bei Vercel (Runde 6, S8) ----------
TARIF_ABSATZ = re.compile(r'[ \t]*<p data-tarif="(offen|pro|hobby)">.*?</p>\n', re.S)


def tarif_waehlen(text, tarif):
    """datenschutz.html mit der Fassung für tarif ('pro' oder 'hobby'); None lässt beide und die Markierung davor stehen."""
    funde = [m.group(1) for m in TARIF_ABSATZ.finditer(text)]
    if sorted(funde) != ['hobby', 'offen', 'pro']:
        fehler(f'datenschutz.html: die Absätze data-tarif="offen", "pro" und "hobby" stehen nicht je einmal da ({funde})')
    if tarif is None:
        return text
    neu = TARIF_ABSATZ.sub(lambda m: m.group(0).replace(f' data-tarif="{tarif}"', '', 1) if m.group(1) == tarif else '', text)
    if 'data-tarif' in neu:
        fehler('datenschutz.html: nach der Wahl des Tarifs steht noch data-tarif da')
    return neu


# ---------- Strukturierte Daten (Runde 6, S5) ----------
def nur_text(teil):
    """Text aus einem Stück HTML: ohne Tags und weiche Trennungen, Leerzeichen jeder Art als ein Leerzeichen."""
    t = html.unescape(re.sub(r'<[^>]+>', '', teil)).replace('\u00ad', '')
    return re.sub(r'\s+', ' ', t.replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def stueck(text, muster, was, seite):
    m = re.search(muster, text, re.S)
    if not m:
        fehler(f'{seite}: {was} nicht gefunden (für die strukturierten Daten)')
    return m.group(1)


def kurzvita(index_html):
    """Die Kurzvita der Startseite (p.vita) als Beschreibung der Person: ohne „Ausführlich in der Vita.“ und ohne Geburtsjahr und
    -ort. Aus „Er wurde 1995 in Dortmund geboren, studierte …“ wird „Dominik Jäkel studierte …“; der Rest bleibt Wort für Wort."""
    t = nur_text(stueck(index_html, r'<p class="vita">(.*?)</p>', 'die Kurzvita (p.vita)', 'index.html'))
    t = re.sub(r'\s*Ausführlich in der Vita\.$', '', t)
    t, n = re.subn(r'^Er wurde \d{4} in [^,;]+ geboren, ', PERSON_NAME + ' ', t)
    if n != 1 or re.search(r'geboren|\b1[89]\d\d\b', t):
        fehler(f'index.html: die Kurzvita beginnt nicht mehr mit „Er wurde … geboren, “ oder nennt noch ein Geburtsjahr; '
               f'die Beschreibung der Person (kurzvita in veroeffentlichen.py) bitte anpassen: {t[:80]!r}')
    return t


def profile_lesen(seite_js):
    """Die Adressen aus PROFILE in seite.js (sameAs), nur https; leer, solange PROFILE leer ist."""
    m = re.search(r'\bconst PROFILE = \[(.*?)\];', seite_js, re.S)
    if not m:
        fehler('seite.js: „const PROFILE = [ … ];“ nicht gefunden')
    return re.findall(r'\burl\s*:\s*[\'"](https://[^\'"\s]+)[\'"]', m.group(1))


def person_daten(texte):
    """Die Person (Startseite und Vita, in beiden Ausgaben): Name, Adresse der Startseite, Beruf, Kurzvita, Preis, Verein; sameAs
    aus PROFILE, sobald es dort steht. Keine Werke, keine Adresse der Vita."""
    person = {'@context': 'https://schema.org', '@type': 'Person', '@id': BASIS_URL + '/#person', 'name': PERSON_NAME,
              'url': url_fuer('index.html'), 'jobTitle': PERSON_BERUF, 'description': kurzvita(texte[Path('index.html')]),
              'award': PERSON_PREIS, 'affiliation': PERSON_VEREIN}
    profile = profile_lesen(texte[Path('seite.js')])
    if profile:
        person['sameAs'] = profile
    return person


def strukturierte_daten(texte):
    """Je Seite aus LD_SEITEN das Objekt für <script type="application/ld+json">, aus den Seiten selbst gelesen."""
    person_id = BASIS_URL + '/#person'
    autor = {'@type': 'Person', '@id': person_id, 'name': PERSON_NAME, 'url': url_fuer('index.html')}
    person = person_daten(texte)
    s = texte[Path('satoshi.html')]
    buch = {'@context': 'https://schema.org', '@type': 'Book', '@id': url_fuer('satoshi.html') + '#buch',
            'name': nur_text(stueck(s, r'<h1\b[^>]*>(.*?)</h1>', '<h1>', 'satoshi.html')), 'url': url_fuer('satoshi.html'),
            'author': autor, 'inLanguage': 'de', 'genre': 'Roman',
            'description': nur_text(stueck(s, r'<meta name="description" content="([^"]*)">', 'Meta-Beschreibung', 'satoshi.html'))}
    u = texte[Path('ursprung.html')]
    baende = []
    for i, nr in enumerate(('i', 'ii', 'iii'), 1):
        titel = stueck(u, rf'<h2\b[^>]*\bid="band-{nr}-titel"[^>]*>(.*?)</h2>', f'die Überschrift von Band {nr.upper()}', 'ursprung.html')
        titel = nur_text(re.sub(r'<span class="(?:band-nr[^"]*|arbeitstitel)">.*?</span>', '', titel))
        if not titel:
            fehler(f'ursprung.html: Band {nr.upper()} ohne Titel')
        baende.append({'@type': 'Book', 'name': titel, 'position': i, 'url': url_fuer('ursprung.html') + f'#band-{nr}',
                       'author': {'@id': person_id}, 'inLanguage': 'de', 'genre': 'Roman'})
    reihe = {'@context': 'https://schema.org', '@type': 'BookSeries', '@id': url_fuer('ursprung.html') + '#reihe',
             'name': nur_text(stueck(u, r'<h1\b[^>]*>(.*?)</h1>', '<h1>', 'ursprung.html')), 'url': url_fuer('ursprung.html'),
             'author': autor, 'inLanguage': 'de',
             'description': nur_text(stueck(u, r'<meta name="description" content="([^"]*)">', 'Meta-Beschreibung', 'ursprung.html')),
             'hasPart': baende}
    return {'index.html': person, 'vita.html': person, 'satoshi.html': buch, 'ursprung.html': reihe}


def verwiesen(dateien, texte, immer):
    """Für den Platzhalter: alle Dateien außer daten/ und bilder/, dazu immer (die Pflichtdateien) und aus daten/ und bilder/ nur,
    worauf eine schon gewählte Datei verweist, bis nichts mehr dazukommt. Ein Verweis ist der Pfad als ganze Zeichenkette in ihrem
    Text ohne Kommentare: in Anführungszeichen oder url( ), auch mit / oder ./ davor und mit Anker oder Abfrage danach (eine
    Meldung wie 'daten/texte.js: Eintrag übersprungen' in seite.js zählt nicht), oder als Kandidat in einem srcset (das Bild der
    Vita in drei Breiten, 6. November)."""
    drin = {p for p in dateien if p.parts[0] not in ('daten', 'bilder')} | {Path(p) for p in immer}
    while True:
        alles = ''.join(texte[p] for p in drin if p in texte)
        kandidaten = {k.strip().split()[0].lstrip('/').removeprefix('./') for wert in re.findall(r'\ssrcset="([^"]*)"', alles)
                      for k in wert.split(',') if k.strip()}
        neu = {p for p in dateien if p not in drin
               and (re.search(r'[\'"`(/]' + re.escape(p.as_posix()) + r'[\'"`)#?]', alles) or p.as_posix() in kandidaten)}
        if not neu:
            return drin
        drin |= neu


def vercel_platzhalter(roh, umleiten, noindex):
    """vercel.json des Platzhalters: dazu die Weiterleitungen der übrigen Seiten auf / (307, permanent false; jede mit und ohne
    .html) und X-Robots-Tag noindex für die Seiten mit noindex, zuletzt die privaten (PRIVATE_SEITEN). Gebaut als JSON, nicht als
    Text; sonst bleibt alles, wie es ist.
    Die Einträge mit .html erreicht Vercel nicht: cleanUrls leitet /vita.html vorher mit 308 auf /vita, dann führt /vita mit 307
    auf / (Reihenfolge laut vercel build 48.12.1). Sie stehen da, falls cleanUrls einmal fällt."""
    konfig = json.loads(roh)
    if 'redirects' in konfig:
        fehler('website-c/vercel.json hat schon redirects; die Weiterleitungen des Platzhalters schreibt der Bau')
    neu = {}
    for k, v in konfig.items():
        if k == 'headers':
            neu['redirects'] = ([{'source': adresse(s), 'destination': '/', 'permanent': False} for s in umleiten]
                                + [{'source': '/' + s, 'destination': '/', 'permanent': False} for s in umleiten])
            v = v + [{'source': adresse(s), 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex'}]}
                     for s in SEITEN + PRIVATE_SEITEN if s in noindex]
        neu[k] = v
    return json.dumps(neu, ensure_ascii=False, indent=2) + '\n'


def vercel_privat(roh):
    """vercel.json der vollen Website (mit den Hashes): dazu je private Seite X-Robots-Tag noindex für ihre Adresse, als letzte Regel
    unter headers. Angehängt im Stil der Datei, die sonst Zeichen für Zeichen bleibt, wie sie ist; geht das nicht (headers steht
    nicht am Ende), wird sie als JSON neu geschrieben. Geprüft wird das Ergebnis als JSON."""
    konfig = json.loads(roh)
    regeln = [{'source': adresse(s), 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex'}]} for s in PRIVATE_SEITEN]
    soll = dict(konfig, headers=konfig.get('headers', []) + regeln)
    zusatz = ''.join(',\n    {\n      "source": ' + json.dumps(r['source']) + ',\n      "headers": [{ "key": "X-Robots-Tag", "value": "noindex" }]\n    }'
                     for r in regeln)
    m = re.search(r'\n    \}\n  \]\n\}\n?\Z', roh)
    neu = roh[:m.start()] + '\n    }' + zusatz + roh[m.start() + len('\n    }'):] if m else None
    try:
        if neu is not None and json.loads(neu) == soll:
            return neu
    except ValueError:
        pass
    return json.dumps(soll, ensure_ascii=False, indent=2) + '\n'


def ld_skript(objekt):
    return ('<script type="application/ld+json">' + json.dumps(objekt, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
            + '</script>')


def ld_pruefen(seite, roh, probleme, namen, ld_seiten=LD_SEITEN):
    """Die strukturierten Daten einer Seite: gültiges JSON, der erwartete Typ, jede Adresse ohne .html auf eine ausgelieferte
    Seite unter BASIS_URL oder aus AUSSEN_ERLAUBT, keine verbotenen Angaben."""
    try:
        d = json.loads(roh)
    except ValueError as e:
        probleme.append(f'{seite}: strukturierte Daten sind kein gültiges JSON: {e}')
        return
    if d.get('@context') != 'https://schema.org' or d.get('@type') != ld_seiten.get(seite):
        probleme.append(f'{seite}: strukturierte Daten mit @type {d.get("@type")!r} statt {ld_seiten.get(seite)!r}')

    def lauf(x, weg):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in LD_VERBOTEN:
                    probleme.append(f'{seite}: strukturierte Daten mit {k} ({weg})')
                if k in ('url', '@id', 'sameAs') and v:
                    for u in (v if isinstance(v, list) else [v]):
                        if not isinstance(u, str):
                            probleme.append(f'{seite}: {weg}.{k} ist kein Text')
                        elif u.startswith(BASIS_URL + '/'):
                            pfad = u[len(BASIS_URL):].split('#')[0]
                            if '.html' in u or not (ziel_von('index.html', pfad) or Path('')).as_posix() in namen:
                                probleme.append(f'{seite}: {weg}.{k} {u} ist keine Adresse einer ausgelieferten Seite (ohne .html)')
                        elif u not in AUSSEN_ERLAUBT and not (k == 'sameAs' and u.startswith('https://')):
                            probleme.append(f'{seite}: {weg}.{k} {u} zeigt nach außen und steht nicht in AUSSEN_ERLAUBT')
                lauf(v, weg + '.' + k)
        elif isinstance(x, list):
            for i, v in enumerate(x):
                lauf(v, f'{weg}[{i}]')
        elif isinstance(x, str) and re.search(r'Stresemann|\b10963\b|geboren', x):
            probleme.append(f'{seite}: strukturierte Daten nennen Anschrift oder Geburt ({weg})')
    lauf(d, d.get('@type', '?'))
    if seite == 'ursprung.html' and len(d.get('hasPart', [])) != 3:
        probleme.append(f'{seite}: die Reihe hat nicht drei Bände')


# ---------- Seiten ----------
SKRIPT_IN_SEITE = re.compile(r'<script\b([^>]*)>(.*?)</script>', re.S | re.I)
LD_TYP = ' type="application/ld+json"'
# Ein JSON-Block mit Daten für ein Skript der Seite (der verschlüsselte Brief in Teil I): wird nicht ausgeführt, kein Hash in der CSP
JSON_TYP = re.compile(r'\s+type="application/json"\s+id="([a-z0-9-]+)"')


def skript_hash(inhalt):
    """Der Hash, mit dem eine CSP ein Skript in der Seite erlaubt: SHA-256 über den Text zwischen <script> und </script>."""
    return "'sha256-" + base64.b64encode(hashlib.sha256(inhalt.encode('utf-8')).digest()).decode('ascii') + "'"


def skripte_in_seite(seite, text):
    """Die Hashes aller <script> ohne src einer Seite."""
    hashes = []
    for m in SKRIPT_IN_SEITE.finditer(text):
        attr, inhalt = m.group(1), m.group(2)
        if 'src=' in attr:
            if inhalt.strip():
                fehler(f'{seite}: <script src> mit Inhalt')
            continue
        if attr == LD_TYP or JSON_TYP.fullmatch(attr):
            continue   # strukturierte Daten und JSON-Blöcke: kein Skript, das läuft, darum kein Hash in der CSP
        if attr.strip():
            fehler(f'{seite}: <script{attr}> ohne src, aber mit Attributen; der Bau kennt nur schlichte Skripte')
        hashes.append(skript_hash(inhalt))
    return hashes


def csp_zerlegen(wert):
    return {t.split()[0]: t.split()[1:] for t in wert.split(';') if t.strip()}


def vercel_mit_hashes(roh, hashes):
    """vercel.json aus website-c/ mit den Hashes in script-src. Sonst bleibt die Datei Zeichen für Zeichen, wie sie ist."""
    konfig = json.loads(roh)
    werte = [h['value'] for r in konfig.get('headers', []) for h in r['headers'] if h['key'].lower() == 'content-security-policy']
    if len(werte) != 1:
        fehler(f'vercel.json: {len(werte)} Content-Security-Policy statt genau einer')
    alt = werte[0]
    teile = [t.strip() for t in alt.split(';') if t.strip()]
    neu = []
    for t in teile:
        name, *quellen = t.split()
        if name == 'script-src':
            if "'unsafe-inline'" in quellen or any(q.startswith("'sha") for q in quellen):
                fehler("website-c/vercel.json: script-src soll nur 'self' sein; die Hashes trägt der Bau ein")
            quellen += hashes
        neu.append(' '.join([name] + quellen))
    neu = '; '.join(neu)
    if roh.count(json.dumps(alt)) != 1:
        fehler('vercel.json: die Content-Security-Policy steht nicht genau einmal wörtlich in der Datei')
    aus = roh.replace(json.dumps(alt), json.dumps(neu))
    if [h['value'] for r in json.loads(aus)['headers'] for h in r['headers'] if h['key'] == 'Content-Security-Policy'] != [neu]:
        fehler('vercel.json: Einsetzen der Hashes ging schief')
    return aus


def attribut(text, muster, was, seite):
    m = re.search(muster, text, re.S)
    if not m:
        fehler(f'{seite}: {was} nicht gefunden')
    return html.escape(html.unescape(m.group(1).strip()), quote=True)


def kopf_ergaenzen(seite, text, noindex, ld=None):
    titel = attribut(text, r'<title>(.*?)</title>', '<title>', seite)
    beschreibung = attribut(text, r'<meta name="description" content="([^"]*)">', 'Meta-Beschreibung', seite)
    url = url_fuer(seite)
    bild_pfad, bild_alt = vorschau(seite)
    bild = BASIS_URL + '/' + bild_pfad
    zeilen = [
        f'<link rel="canonical" href="{url}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Dominik Jäkel">',
        '<meta property="og:locale" content="de_DE">',
        f'<meta property="og:title" content="{titel}">',
        f'<meta property="og:description" content="{beschreibung}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{bild}">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{html.escape(bild_alt, quote=True)}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    if noindex:
        zeilen.insert(0, '<meta name="robots" content="noindex">')
    if ld is not None:
        zeilen.append(ld_skript(ld))
    if re.search(r'rel="canonical"|property="og:|name="twitter:|application/ld\+json|name="robots"', text):
        fehler(f'{seite}: hat schon Canonical, Open Graph, robots oder strukturierte Daten; die schreibt nur der Bau (aus BASIS_URL)')
    m = re.search(r'<meta name="description" content="[^"]*">\n', text)
    return text[:m.end()] + '\n'.join(zeilen) + '\n' + text[m.end():]


# ---------- Sitemap und robots.txt ----------
VERWEIS = re.compile(r'<(?:script|link)\b[^>]*?\b(?:src|href)="([^"]+)"', re.I)


def fingerabdruck(ordner, seite):
    """Prüfsumme einer Seite mit den Skripten und Stilen, die sie lädt (für lastmod)."""
    datei = ordner / seite
    if not datei.is_file():
        return None
    text = datei.read_bytes()
    h = hashlib.sha256(text)
    for ref in VERWEIS.findall(text.decode('utf-8')):
        if re.match(r'[a-z]+:|//|#', ref):
            continue
        teil = ordner / ref.split('#')[0].split('?')[0].lstrip('/')
        h.update(ref.encode() + b'\0' + (teil.read_bytes() if teil.is_file() else b''))
    return h.hexdigest()


def alte_lastmods(ziel):
    datei = ziel / 'sitemap.xml'
    if not datei.is_file():
        return {}
    return dict(re.findall(r'<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>', datei.read_text(encoding='utf-8')))


def sitemap(neu, ziel, heute, ohne, seiten=SEITEN):
    """sitemap.xml und robots.txt. Seiten aus ohne (im Entwurf die mit noindex) stehen nicht in der Sitemap: Suchmaschinen sollen
    keine Adresse gemeldet bekommen, die sie nicht aufnehmen dürfen. seiten: die Seiten der Ausgabe (im Platzhalter nur fünf)."""
    alt = alte_lastmods(ziel)
    eintraege = []
    for seite in seiten:
        if seite in ohne:
            continue
        url = url_fuer(seite)
        gleich = fingerabdruck(neu, seite) == fingerabdruck(ziel, seite) and url in alt
        eintraege.append((url, alt[url] if gleich else heute))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>' for u, d in eintraege]
    xml.append('</urlset>')
    (neu / 'sitemap.xml').write_text('\n'.join(xml) + '\n', encoding='utf-8')
    (neu / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASIS_URL}/sitemap.xml\n', encoding='utf-8')
    return eintraege


# ---------- Prüfen ----------
def marker_suchen(ordner, dateien):
    """Jede offene Stelle in den ausgelieferten Dateien, mit Zeile in der Quelle (website-c/), wo man sie behebt. Steht sie nicht in
    der Quelle, sondern kommt aus diesem Werkzeug (etwa ein offener Alt-Text in VORSCHAU), die Zeile hier."""
    funde = []
    werkzeug = Path(__file__).resolve().read_text(encoding='utf-8').split('\n')
    for p in dateien:
        if p.suffix not in TEXTDATEIEN + ('.txt', '.xml', '.json', '.svg'):
            continue
        quelle = QUELLE / p
        quellzeilen = quelle.read_text(encoding='utf-8').split('\n') if quelle.is_file() else []
        gesehen = {}
        for nr, zeile in enumerate((ordner / p).read_text(encoding='utf-8').split('\n'), 1):
            for m in MARKER.finditer(zeile):
                n = gesehen[m.group(0)] = gesehen.get(m.group(0), 0) + 1
                treffer = [i for i, z in enumerate(quellzeilen, 1) for _ in range(z.count(m.group(0)))]
                eigen = [i for i, z in enumerate(werkzeug, 1) if m.group(0) in z]
                ort = (f'website-c/{p.as_posix()}:{treffer[n - 1]}' if len(treffer) >= n
                       else f'website-c/werkzeuge/{Path(__file__).name}:{eigen[0]} (eingesetzt in {p.as_posix()})' if eigen
                       else f'{p.as_posix()} (im Bau), Zeile {nr}')
                funde.append((ort, m.group(0)))
    return funde


def ziel_von(seite, ref):
    ref = html.unescape(ref).split('#')[0].split('?')[0]
    if not ref:
        return None
    if ref == '/':
        return Path('index.html')
    z = Path(ref.lstrip('/')) if ref.startswith('/') else Path(os.path.normpath((Path(seite).parent / ref).as_posix()))
    # Saubere Adresse (cleanUrls): /vita ist vita.html
    return Path(z.as_posix() + '.html') if not z.suffix and len(z.parts) == 1 else z


def umleitungen_pruefen(konfig, umleiten, noindex, namen, probleme):
    """Platzhalter: jede übrige Seite mit und ohne .html per 307 (permanent false) auf /, keine Weiterleitung sonst, keine auf eine
    ausgelieferte Seite; X-Robots-Tag noindex genau für die Seiten mit noindex."""
    soll = sorted([adresse(s) for s in umleiten] + ['/' + s for s in umleiten])
    ist = konfig.get('redirects', [])
    for r in ist:
        if r.get('destination') != '/' or r.get('permanent') is not False or 'statusCode' in r:
            probleme.append(f'vercel.json: Weiterleitung {r} soll nicht dauerhaft (307) auf / führen')
        ziel = ziel_von('index.html', r.get('source', ''))
        if ziel is not None and ziel.as_posix() in namen:
            probleme.append(f'vercel.json: {r.get("source")} wird weitergeleitet, die Seite wird aber ausgeliefert')
    if sorted(r.get('source') for r in ist) != soll:
        probleme.append(f'vercel.json: Weiterleitungen {sorted(r.get("source") for r in ist)} statt {soll}')
    robots = sorted(r['source'] for r in konfig.get('headers', []) for h in r['headers'] if h['key'] == 'X-Robots-Tag' and h['value'] == 'noindex')
    if robots != sorted(adresse(s) for s in noindex if s in namen):
        probleme.append(f'vercel.json: X-Robots-Tag noindex für {robots}, soll {sorted(adresse(s) for s in noindex if s in namen)}')


def verweise_platzhalter(seite, text, probleme, wo='im Platzhalter'):
    """Platzhalter: wohin die Verweise einer Seite führen (<a href>, <area href>, <form action>), nach VERWEISE_PLATZHALTER. text ist
    das HTML der Seite ohne den Text ihrer Skripte. Ein Anker allein (#globus) bleibt auf der Seite selbst und ist erlaubt, wenn
    es sein Ziel gibt. In der vollen Website prüft der Bau so die privaten Seiten (wo: für die Meldung)."""
    erlaubt, auch_aussen = VERWEISE_PLATZHALTER.get(seite, (set(), False))
    if seite not in VERWEISE_PLATZHALTER:
        probleme.append(f'{seite}: keine Regel in VERWEISE_PLATZHALTER')
    for tag in re.finditer(r'<(a|area|form)\b([^>]*)>', text, re.I):
        for ref in re.findall(r'\b(?:href|action)="([^"]*)"', tag.group(2)):
            ref = html.unescape(ref).strip()
            if re.match(r'(?:https?:)?//|mailto:', ref, re.I):
                if not auch_aussen:
                    probleme.append(f'{seite}: Verweis auf {ref}; diese Seite verweist nur auf {", ".join(sorted(adresse(s) for s in erlaubt))}')
                continue
            if re.match(r'[a-z][a-z0-9+.-]*:', ref, re.I):
                probleme.append(f'{seite}: Verweis auf {ref}')
                continue
            z = ziel_von(seite, ref)
            if z is None:
                if ref[1:] and not re.search(r'\sid="' + re.escape(ref[1:]) + '"', text):
                    probleme.append(f'{seite}: Anker {ref} ohne Ziel auf der Seite')
                continue
            ziel = z.as_posix()
            if ziel not in erlaubt:
                probleme.append(f'{seite}: Verweis auf {ref} ({wo} verweist diese Seite nur auf '
                                f'{", ".join(sorted(adresse(s) for s in erlaubt))}{", mailto: und nach außen" if auch_aussen else ""})')


def platzhalter_seite_pruefen(text, probleme):
    """Platzhalter, /: die Startseite ohne Menü, Werkverzeichnis und „Die ganze Bibliothek“, mit dem Bücherregal (seit dem
    6. November: das Zeitband mit seinen drei Reglern und daten/leseliste.js) und seit dem 7. November ohne den Schluss „Seite im
    Aufbau.“ (text ohne den Text der Skripte). Dominik: „Halte von der Startseite die drei Elemente. Vita. Globus. Das Regal mit den
    Projekten und dem Schreibtisch“, am 6. November: „Und ich würde die gelesenen bücher auf der Startseite wieder reinnehmen. NUR
    AUF DER STARTSEITE(!) Nicht die Bibliothek.“, und am 7. November: „Um ehrlich zu sein ist das Seite im Aufbau jetzt blöd und kann
    weg.“ (bis dahin verlangte die Prüfung den Schluss genau einmal, Commit a782659). Am Ende der Kurzvita genau einmal „Ausführlich
    in der Vita.“ mit dem Verweis auf die Vita (seit dem 6. November; mit vita.html vor dem Umschreiben der Verweise, /vita danach)"""
    if re.search(r'Seite im Aufbau|id="schluss"|class="schluss"|class="aufbau"', text):
        probleme.append('index.html: im Platzhalter steht noch der Schluss „Seite im Aufbau.“ (p.aufbau in #schluss)')
    for was, muster in (('ein Menü', r'<nav\b'), ('das Werkverzeichnis', r'class="verzeichnis"'), ('„Die ganze Bibliothek“', r'class="ganze"'),
                        ('„Was ich schreibe“', r'id="schreiben-titel"'), ('der Sprung „Zum Inhalt“', r'class="sprung"')):
        if re.search(muster, text):
            probleme.append(f'index.html: im Platzhalter steht noch {was}')
    if len(re.findall(r'<p class="vita">[^<]*(?:<(?!/p>)[^<]*)*Ausführlich in der <a href="(?:vita\.html|/vita)">Vita</a>\.</p>', text)) != 1 \
            or text.count('Ausführlich in der') != 1:
        probleme.append('index.html: „Ausführlich in der Vita.“ mit dem Verweis auf die Vita steht nicht genau einmal am Ende der Kurzvita')
    for was, muster in (('der Kopf', r'<h1 class="briefkopf">'), ('der erste Satz', r'id="einstieg"'), ('die Kurzvita', r'<p class="vita">'),
                        ('der Globus', r'id="globus"'), ('das Regal', r'id="regalbild"'), ('die Tafel', r'id="tafel"'),
                        ('das Bücherregal', r'<section class="abschnitt" id="gelesen"'), ('das Zeitband', r'id="zeitband"'),
                        ('der Regler von „gelesen“', r'id="regler"'), ('der Regler „die wichtigsten aus Kindheit und Jugend“', r'id="regler-kind"'),
                        ('der Regler „was noch wartet“', r'id="regler-warte"'), ('daten/leseliste.js', r'<script src="daten/leseliste\.js"></script>')):
        if not re.search(muster, text):
            probleme.append(f'index.html: im Platzhalter fehlt {was}')


def privat_seite_pruefen(seite, text, probleme):
    """Eine private Seite (text ohne den Text ihrer Skripte): Dominiks Bitte steht im sichtbaren Text („Es soll ähnlich wie die Satoshi
    Unterseite sein ... "Bitte den Link nur mit Zustimmung des Autors teilen."“), nirgends Alexa, Amazon oder Echo."""
    ohne = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', text, flags=re.S | re.I)
    if PRIVAT_BITTE not in nur_text(ohne.split('</head>', 1)[-1]):
        probleme.append(f'{seite}: „{PRIVAT_BITTE}“ steht nicht im Text der Seite (Dominiks Wortlaut)')
    funde = [m.group(0) for m in PRIVAT_NIE.finditer(ohne)]
    for wort in sorted({f.lower() for f in funde}):
        gleich = [f for f in funde if f.lower() == wort]
        probleme.append(f'{seite}: „{gleich[0]}“ in der privaten Seite ({len(gleich)}-mal)')


def geheim_pruefen(seite, text, probleme):
    """Die JSON-Blöcke einer Seite (4. Dezember 2026, der verschlüsselte Brief in Teil I): nur in den Seiten aus VERSCHLUESSELT, dort
    genau einer mit der id GEHEIM_ID, gültiges JSON in der Form, die werkzeuge/brief-verschluesseln.cjs schreibt ({"v":1,"kdf":
    "PBKDF2-SHA256","iter":≥GEHEIM_ITER,"salz":16 Byte,"iv":12 Byte,"daten"}, Base64), und im HTML der Seite ohne Skripte, Stile und
    Kommentare nichts vom Brief (BRIEF_OFFEN). text: die Seite, wie sie ausgeliefert wird."""
    bloecke = [(JSON_TYP.fullmatch(m.group(1)).group(1), m.group(2)) for m in SKRIPT_IN_SEITE.finditer(text)
               if JSON_TYP.fullmatch(m.group(1))]
    if seite not in VERSCHLUESSELT:
        if bloecke:
            probleme.append(f'{seite}: JSON-Block {", ".join(i for i, _ in bloecke)}; den gibt es nur in {", ".join(sorted(VERSCHLUESSELT))}')
        return
    if [i for i, _ in bloecke] != [GEHEIM_ID]:
        probleme.append(f'{seite}: JSON-Blöcke {[i for i, _ in bloecke]}, soll genau einer mit der id {GEHEIM_ID} sein (der Brief)')
        return
    try:
        g = json.loads(bloecke[0][1])
    except ValueError as e:
        probleme.append(f'{seite}: {GEHEIM_ID} ist kein gültiges JSON: {e}')
        return

    def b64(s, laenge=None):
        if not isinstance(s, str) or not re.fullmatch(r'[A-Za-z0-9+/]+=*', s):
            return False
        try:
            roh = base64.b64decode(s, validate=True)
        except ValueError:
            return False
        return laenge is None or len(roh) == laenge
    if not (isinstance(g, dict) and g.get('v') == 1 and g.get('kdf') == 'PBKDF2-SHA256' and isinstance(g.get('iter'), int)
            and g['iter'] >= GEHEIM_ITER and b64(g.get('salz'), 16) and b64(g.get('iv'), 12) and b64(g.get('daten'))
            and len(base64.b64decode(g['daten'])) > 16):
        probleme.append(f'{seite}: {GEHEIM_ID} hat nicht die Form {{"v":1,"kdf":"PBKDF2-SHA256","iter":≥{GEHEIM_ITER},"salz","iv","daten"}} '
                        f'(werkzeuge/brief-verschluesseln.cjs); ist der Brief verschlüsselt?')
    offen = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', re.sub(r'<!--.*?-->', '', text, flags=re.S), flags=re.S | re.I)
    m = BRIEF_OFFEN.search(offen)
    if m:
        probleme.append(f'{seite}: „{m.group(0).strip()}“ steht offen in der Seite; der Brief steht nur verschlüsselt darin')


def privat_pruefen(dateien, lesen, probleme, seiten=None):
    """Auf eine private Seite verweist keine andere ausgelieferte Datei, und keine nennt sie (2. Dezember 2026; Dominik: „Sie soll
    nicht öffentlich einsehbar sein“): weder ihren Namen (die Adresse ohne .html in jeder Schreibung, so auch in briefe-an-juliet.html
    und /briefe-an-juliet) noch ihren Titel (aus <title> vor „ – “, mit jeder Art Leerzeichen dazwischen). Ausgenommen sind nur sie
    selbst und vercel.json (ihre Regel X-Robots-Tag), und seit dem 4. Dezember die übrigen privaten Seiten (sie dürfen aufeinander
    verweisen: die Briefe an Juliet und Teil I). Textdateien werden als Text gelesen, Bilder und Schriften als Bytes (dort nur
    der Name). Im Dateinamen trägt den Namen nur eine private Seite und ein Vorschaubild einer privaten Seite (der Name von Teil I
    beginnt mit dem der Briefe an Juliet). lesen(p) gibt die Bytes einer Datei, wie sie ausgeliefert wird; seiten: die privaten
    Seiten, die mitgehen müssen (ohne Angabe alle aus PRIVATE_SEITEN)."""
    namen = {p.as_posix() for p in dateien}
    eigene = set(PRIVATE_SEITEN) | {vorschau(s)[0] for s in PRIVATE_SEITEN}
    for seite in PRIVATE_SEITEN if seiten is None else seiten:
        if seite not in namen:
            probleme.append(f'{seite}: die private Seite geht nicht mit')
            continue
        name = seite.removesuffix('.html')
        titel = nur_text(stueck(lesen(Path(seite)).decode('utf-8'), r'<title>(.*?)</title>', '<title>', seite)).split(' – ')[0]
        nennt = [re.compile(re.escape(name), re.I)]
        if titel:
            nennt.append(re.compile(r'(?:\s|&nbsp;|&#160;|&#xa0;|\\u00a0)+'.join(map(re.escape, titel.split())), re.I))
        for p in dateien:
            pfad = p.as_posix()
            if name in pfad.lower() and pfad not in eigene:
                probleme.append(f'{pfad}: der Dateiname trägt „{name}“; so heißen nur die privaten Seiten und ihre Vorschaubilder')
            if pfad in PRIVATE_SEITEN or pfad == 'vercel.json':
                continue
            daten = lesen(p)
            if p.suffix in TEXTDATEIEN + ('.txt', '.xml', '.json', '.svg', '.webmanifest'):
                text = daten.decode('utf-8', errors='replace')
                for muster in nennt:
                    m = muster.search(text)
                    if m:
                        probleme.append(f'{pfad}: nennt die private Seite („{m.group(0)}“); auf {adresse(seite)} verweist keine '
                                        f'andere Datei, und keine nennt sie (außer vercel.json)')
            elif re.search(re.escape(name).encode(), daten, re.I):
                probleme.append(f'{pfad}: enthält „{name}“; auf {adresse(seite)} verweist keine andere Datei')


def vercel_pruefen(konfig, hashes, probleme):
    if konfig.get('cleanUrls') is not True:
        probleme.append('vercel.json: cleanUrls soll true sein (die Verweise im Bau enden nicht auf .html; Runde 6, S6)')
    if konfig.get('trailingSlash') is not False:
        probleme.append('vercel.json: trailingSlash soll false sein')
    alle = {}
    for r in konfig.get('headers', []):
        if r.get('source') == '/(.*)':
            alle.update({h['key']: h['value'] for h in r['headers']})
    for k, v in HEADER_SOLL.items():
        if alle.get(k) != v:
            probleme.append(f'vercel.json: {k} für alle Pfade soll „{v}“ sein, ist „{alle.get(k)}“')
    csp = csp_zerlegen(alle.get('Content-Security-Policy', ''))
    for name, soll in CSP_SOLL.items():
        ist = csp.get(name)
        if ist is None:
            probleme.append(f'vercel.json: CSP ohne {name}')
            continue
        rest = sorted(set(ist) - set(soll) - (set(hashes) if name == 'script-src' else set()))
        if [q for q in soll if q not in ist] or rest:
            probleme.append(f'vercel.json: CSP {name} ist {" ".join(ist)}')
    fehlen = sorted(set(hashes) - set(csp.get('script-src', [])))
    if fehlen:
        probleme.append(f'vercel.json: script-src ohne die Hashes {fehlen}')
    cache = {r['source']: h['value'] for r in konfig.get('headers', []) for h in r['headers'] if h['key'] == 'Cache-Control'}
    for quelle, soll in (('/', 'must-revalidate'), ('/([^/.]+)', 'must-revalidate'), ('/(schrift|lib|daten|bilder)/(.*)', 'max-age=86400')):
        if soll not in cache.get(quelle, '') or 'immutable' in cache.get(quelle, ''):
            probleme.append(f'vercel.json: Cache-Control für {quelle} ist „{cache.get(quelle)}“')


def pruefen(neu, dateien, seiten, noindex, ld_seiten=LD_SEITEN, umleiten=None):
    """Prüft den Bau in neu; umleiten: im Platzhalter die Seiten, die vercel.json auf / weiterleitet (sonst None, keine)."""
    namen = {p.as_posix() for p in dateien}
    probleme, hashes = [], set()
    for p in dateien:
        if p.suffix not in TEXTDATEIEN or p.parts[0] == 'lib':
            continue
        text = (neu / p).read_text(encoding='utf-8')
        if p.suffix == '.html' and '<!--' in text or p.suffix == '.css' and '/*' in text:
            probleme.append(f'{p}: Kommentar übrig')
        if TESTSYSTEM.search(text):
            probleme.append(f'{p}: „{TESTSYSTEM.search(text).group(0)}“ in der ausgelieferten Datei')
        if p.suffix == '.js':
            for ref in re.findall(r'\bhref:\s*[\'"](https?://[^\'"]*)', text):
                if ref not in AUSSEN_ERLAUBT:
                    probleme.append(f'{p}: Verweis nach außen {ref} steht nicht in AUSSEN_ERLAUBT')
        skripte = [text] if p.suffix == '.js' else [m.group(2) for m in SKRIPT_IN_SEITE.finditer(text) if not m.group(1).strip()]
        for js in skripte:
            for m in JS_SEITE.finditer(js):
                if sauberer_verweis(m.group(2)):
                    probleme.append(f'{p}: Zeichenkette {m.group(0)} im Skript endet auf .html (cleanUrls: {sauberer_verweis(m.group(2))})')
    for seite in seiten:
        text = (neu / seite).read_text(encoding='utf-8')
        hashes.update(skripte_in_seite(seite, text))
        ld = [m.group(2) for m in SKRIPT_IN_SEITE.finditer(text) if m.group(1) == LD_TYP]
        if len(ld) != (1 if seite in ld_seiten else 0):
            probleme.append(f'{seite}: {len(ld)} Blöcke strukturierter Daten statt {1 if seite in ld_seiten else 0}')
        for roh in ld:
            ld_pruefen(seite, roh, probleme, namen, ld_seiten)
        geheim_pruefen(seite, text, probleme)
        robots = re.findall(r'<meta name="robots" content="([^"]*)">', text.split('</head>')[0])
        if (robots == ['noindex']) != (seite in noindex or seite == FEHLERSEITE) or len(robots) > 1:
            probleme.append(f'{seite}: robots {robots}, soll {"noindex" if seite in noindex else "keins"}')
        # Für die Prüfung der Tags zählt nur das HTML, nicht der Text der Skripte in der Seite
        text = re.sub(r'(<script\b[^>]*>).*?(</script>)', r'\1\2', text, flags=re.S | re.I)
        for m in re.finditer(r'<[a-zA-Z][^>]*\s(on[a-z]+)\s*=', text):
            probleme.append(f'{seite}: Ereignis-Attribut {m.group(1)}= (verbietet die CSP)')
        if artefakt.MARKIERUNG.search(text):
            probleme.append(f'{seite}: Markierung data-nur oder data-verweis übrig (artefakt.ausgabe_umsetzen)')
        if re.search(r'(?:href|src|action)="\s*javascript:', text, re.I):
            probleme.append(f'{seite}: javascript:-Verweis (verbietet die CSP)')
        # Jeder Verweis auf eine id (aria-labelledby und Verwandte) trifft eine id der Seite (artefakt.ausgabe_umsetzen)
        ids = set(re.findall(r'\sid="([^"]+)"', text))
        for name, refs in re.findall(r'\s(' + '|'.join(artefakt.IDREF) + r')="([^"]*)"', text):
            for r in refs.split() or ['']:
                if r not in ids:
                    probleme.append(f'{seite}: {name}="{refs}" zeigt auf keine id der Seite ({r or "leer"})')
        if umleiten is not None:
            verweise_platzhalter(seite, text, probleme)
            if seite == 'index.html':
                platzhalter_seite_pruefen(text, probleme)
        elif seite in PRIVATE_SEITEN:
            # Die private Seite verweist auch in der vollen Website nur, wohin VERWEISE_PLATZHALTER es ihr erlaubt
            verweise_platzhalter(seite, text, probleme, 'auch in der vollen Website')
        if seite in PRIVATE_SEITEN:
            privat_seite_pruefen(seite, text, probleme)
        sichtbar = re.sub(r'<(script|style)\b.*?</\1>', '', text, flags=re.S | re.I)
        if TESTSYSTEM.search(sichtbar):
            probleme.append(f'{seite}: „{TESTSYSTEM.search(sichtbar).group(0)}“ in der Seite')
        # Ressourcen nur vom eigenen Server; jeder lokale Verweis zeigt auf eine ausgelieferte Datei
        for tag in re.finditer(r'<(a|link|script|img|source|iframe|video|audio|embed|object|form)\b([^>]*)>', text, re.I):
            art, attr = tag.group(1).lower(), tag.group(2)
            for name, wert in re.findall(r'\b(href|src|srcset|action|data)="([^"]*)"', attr):
                for ref in ([w.strip().split(' ')[0] for w in wert.split(',')] if name == 'srcset' else [wert]):
                    if re.match(r'(?:https?:)?//', ref):
                        if art == 'a':
                            if ref not in AUSSEN_ERLAUBT:
                                probleme.append(f'{seite}: Verweis nach außen {ref} steht nicht in AUSSEN_ERLAUBT')
                            elif not re.search(r'\brel="[^"]*\bnoopener\b', attr) or re.search(r'\btarget=', attr):
                                probleme.append(f'{seite}: Verweis nach außen {ref} ohne rel="noopener" oder mit target')
                            continue
                        if art == 'link' and 'rel="canonical"' in attr:
                            continue
                        probleme.append(f'{seite}: <{art}> lädt von einem fremden Server: {ref}')
                        continue
                    if re.match(r'(mailto|tel|data):|#', ref):
                        continue
                    if art == 'a' and sauberer_verweis(ref):
                        probleme.append(f'{seite}: Verweis auf {ref} endet auf .html (cleanUrls: {sauberer_verweis(ref)})')
                    z = ziel_von(seite, ref)
                    if z is not None and z.as_posix() not in namen:
                        probleme.append(f'{seite}: Verweis auf {ref}, die Datei wird nicht ausgeliefert')
        for ref in re.findall(r'url\(\s*["\']?([^"\')]+)', text):
            if not re.match(r'data:|#', ref) and (ziel_von(seite, ref) or Path('')).as_posix() not in namen:
                probleme.append(f'{seite}: url({ref}) zeigt auf keine ausgelieferte Datei')
        kopf = text.split('</head>')[0]
        pflicht = ['rel="icon" href="', 'rel="apple-touch-icon"', '<meta name="theme-color" content="#FFFEFC">']
        if seite == FEHLERSEITE:
            pflicht += ['<meta name="robots" content="noindex">']
        else:
            pflicht += ['rel="canonical"', 'property="og:title"', 'property="og:description"', 'property="og:url"',
                        'property="og:image"', 'property="og:locale" content="de_DE"', 'name="twitter:card" content="summary_large_image"']
        for teil in pflicht:
            if teil not in kopf:
                probleme.append(f'{seite}: im Kopf fehlt {teil}')
        html_soll = '<html lang="de" data-ausgabe="platzhalter">' if umleiten is not None and seite == 'index.html' else '<html lang="de">'
        if not re.match(r'<!doctype html>\s*' + re.escape(html_soll) + r'\s*<head>', text, re.I) or not text.rstrip().endswith('</html>'):
            probleme.append(f'{seite}: Gerüst unvollständig (erwartet {html_soll})')
    for css in [p for p in dateien if p.suffix == '.css']:
        for ref in re.findall(r'url\(\s*["\']?([^"\')]+)', (neu / css).read_text(encoding='utf-8')):
            if not re.match(r'data:|#', ref) and ziel_von(css.as_posix(), ref).as_posix() not in namen:
                probleme.append(f'{css}: url({ref}) zeigt auf keine ausgelieferte Datei')
    konfig = json.loads((neu / 'vercel.json').read_text(encoding='utf-8'))
    vercel_pruefen(konfig, hashes, probleme)
    if umleiten is None:
        if 'redirects' in konfig:
            probleme.append('vercel.json: Weiterleitungen in der vollen Website')
        # In der vollen Website trägt nur die private Seite X-Robots-Tag (im Platzhalter prüft das umleitungen_pruefen)
        robots = sorted(r['source'] for r in konfig.get('headers', []) for h in r['headers'] if h['key'] == 'X-Robots-Tag')
        if robots != sorted(adresse(s) for s in PRIVATE_SEITEN):
            probleme.append(f'vercel.json: X-Robots-Tag für {robots}, soll nur {sorted(adresse(s) for s in PRIVATE_SEITEN)}')
    else:
        umleitungen_pruefen(konfig, umleiten, noindex, namen, probleme)
    # Die privaten Seiten in beiden Ausgaben: noindex im Kopf (oben), X-Robots-Tag noindex für ihre Adresse, keine Weiterleitung von
    # oder zu ihr, nicht in der Sitemap, keine strukturierten Daten (oben); keine andere Datei verweist auf sie oder nennt sie
    for s in PRIVATE_SEITEN:
        if s not in noindex:
            probleme.append(f'{s}: die private Seite ohne noindex')
        if s in ld_seiten:
            probleme.append(f'{s}: die private Seite mit strukturierten Daten')
        regeln = [h for r in konfig.get('headers', []) if r.get('source') == adresse(s) for h in r['headers']]
        if regeln != [{'key': 'X-Robots-Tag', 'value': 'noindex'}]:
            probleme.append(f'vercel.json: für {adresse(s)} {regeln} statt genau X-Robots-Tag noindex')
        for r in konfig.get('redirects', []):
            if adresse(s) in (r.get('source'), r.get('destination')) or s in (r.get('source', '') + r.get('destination', '')):
                probleme.append(f'vercel.json: Weiterleitung {r} betrifft die private Seite')
        if adresse(s) in re.findall(r'<loc>' + re.escape(BASIS_URL) + r'([^<]*)</loc>', (neu / 'sitemap.xml').read_text(encoding='utf-8')):
            probleme.append(f'sitemap.xml: {adresse(s)} steht in der Sitemap')
    privat_pruefen(dateien, lambda p: (neu / p).read_bytes(), probleme)
    if probleme:
        fehler('Prüfung fehlgeschlagen:\n  ' + '\n  '.join(probleme))
    return hashes


# ---------- Ziel ----------
def ziel_pruefen(ziel):
    if ziel == QUELLE or QUELLE in ziel.parents or ziel in QUELLE.parents or ziel == Path.home() or ziel == Path(ziel.anchor):
        fehler(f'{ziel} ist kein geeigneter Zielordner (Quelle, darüber oder darin)')
    if ziel.exists():
        if not ziel.is_dir():
            fehler(f'{ziel} ist eine Datei')
        if (ziel / '.git').exists():
            fehler(f'{ziel} enthält .git')
        if any(ziel.iterdir()) and not ((ziel / 'index.html').exists() and (ziel / 'vercel.json').exists()):
            fehler(f'{ziel} ist nicht leer und sieht nicht nach einer früheren Veröffentlichung aus; bitte selbst leeren')


def main():
    argumente = sys.argv[1:]
    entwurf = '--entwurf' in argumente
    if '--platzhalter' in argumente and '--website' in argumente:
        fehler('--platzhalter und --website schließen einander aus')
    ausgabe = 'platzhalter' if '--platzhalter' in argumente else 'website' if '--website' in argumente else AUSGABE
    argumente = [a for a in argumente if a not in ('--entwurf', '--platzhalter', '--website')]
    ziel = ZIEL
    if argumente[:1] == ['--ziel'] and len(argumente) == 2:
        ziel = Path(argumente[1]).expanduser().resolve()
    elif argumente:
        fehler('Aufruf: python3 website-c/werkzeuge/veroeffentlichen.py [--entwurf] [--platzhalter | --website] [--ziel <ordner>]')
    ziel_pruefen(ziel)
    platz = ausgabe == 'platzhalter'

    dateien = dateien_sammeln()
    vorher_pruefen(dateien, ausgabe)
    heute = datetime.date.today().isoformat()
    if TARIF not in (None, 'pro', 'hobby'):
        fehler(f"TARIF ist {TARIF!r}; erlaubt sind None (noch offen), 'pro' und 'hobby'")
    zahl_texte, arten = texte_zaehlen()

    # Die Seiten der Ausgabe: in der vollen Website die elf, im Platzhalter fünf (dazu jeweils 404.html)
    seiten_liste = SEITEN_PLATZHALTER if platz else SEITEN
    weg_seiten = sorted(Path(s) for s in SEITEN if s not in seiten_liste)
    dateien = [p for p in dateien if p not in weg_seiten]

    # Die Seiten und eigenen Texte ohne Kommentare und mit umgesetzten Markierungen der Ausgabe, die Seiten mit Canonical und
    # Vorschau-Angaben; im Platzhalter trägt das html von / den Schalter für seine Skripte und Stile (data-ausgabe)
    texte = {}
    for p in dateien:
        if p.suffix in TEXTDATEIEN:
            neu = artefakt.bereinigen(p, (QUELLE / p).read_text(encoding='utf-8'))
            if neu is not None:
                texte[p] = artefakt.ausgabe_umsetzen(neu, ausgabe, p.as_posix()) if p.suffix == '.html' else neu
    if platz:
        texte[Path('index.html')] = artefakt.ausgabe_kennzeichnen(texte[Path('index.html')])
        buecher_vorher = {p: artefakt.buecher_zahl(texte[Path(p)]) for p in ('daten/buecher.js', 'daten/leseliste.js')}
        texte[Path('daten/buecher.js')], texte[Path('daten/leseliste.js')] = artefakt.buecher_platzhalter(texte)
        texte[Path('seite.js')] = artefakt.buch_tabellen_platzhalter(texte)
    texte[Path('datenschutz.html')] = tarif_waehlen(texte[Path('datenschutz.html')], TARIF)
    for p in texte:
        texte[p] = verweise_umschreiben(p, texte[p])
    seiten = [p.as_posix() for p in dateien if p.suffix == '.html']
    offen = {s for s in seiten if MARKER.search(texte[Path(s)])}
    if platz:
        # Im Platzhalter sind / und die Vita indiziert: Exposé, Impressum und Datenschutz tragen noindex, die private Seite immer; die
        # übrigen Seiten leitet vercel.json auf / weiter. Strukturierte Daten auf / und der Vita: die Person wie in der vollen Website
        noindex = (offen if entwurf else set()) | NOINDEX_PLATZHALTER | set(PRIVATE_SEITEN)
        person = person_daten(texte)
        ld_seiten, ld = LD_PLATZHALTER, {s: person for s, typ in LD_PLATZHALTER.items() if typ == 'Person'}
        if set(ld) != set(LD_PLATZHALTER):
            fehler(f'LD_PLATZHALTER: nur Person kennt der Platzhalter, nicht {sorted(set(LD_PLATZHALTER) - set(ld))}')
        umleiten = [s for s in SEITEN if s not in seiten_liste]
    else:
        # noindex und nicht in der Sitemap: im Entwurf die Seiten mit offenen Stellen; lesen.html, solange es keinen Text gibt;
        # erzaehlungen.html und untertext.html, solange es keinen Text ihrer Art gibt; die private Seite immer
        noindex = ((offen if entwurf else set()) | (set() if zahl_texte else {LESESEITE})
                   | {s for s, art in LISTENSEITEN.items() if art not in arten} | set(PRIVATE_SEITEN))
        ld_seiten, ld = LD_SEITEN, strukturierte_daten(texte)
        umleiten = None
    for s in seiten:
        if s != FEHLERSEITE:
            texte[Path(s)] = kopf_ergaenzen(s, texte[Path(s)], s in noindex, ld.get(s))

    # vercel.json mit den Hashes der Skripte in den Seiten; im Platzhalter dazu die Weiterleitungen und X-Robots-Tag, in der vollen
    # Website X-Robots-Tag für die private Seite
    hashes = sorted({h for s in seiten for h in skripte_in_seite(s, texte[Path(s)])})
    texte[Path('vercel.json')] = vercel_mit_hashes((QUELLE / 'vercel.json').read_text(encoding='utf-8'), hashes)
    if platz:
        texte[Path('vercel.json')] = vercel_platzhalter(texte[Path('vercel.json')], umleiten, noindex)
    else:
        texte[Path('vercel.json')] = vercel_privat(texte[Path('vercel.json')])

    if platz:
        # Aus daten/ und bilder/ nur, worauf eine ausgelieferte Datei verweist; die Vorschaubilder der Seiten immer
        drin = verwiesen(dateien, texte, PFLICHT + sorted({vorschau(s)[0] for s in seiten if s != FEHLERSEITE}))
        weg = sorted(p for p in dateien if p not in drin)
    else:
        # Bilder, auf die nichts verweist, bleiben weg (das Vorschaubild steht nun im Kopf jeder Seite)
        alles = ''.join(texte.values())
        weg = sorted(p for p in dateien if p.parts[0] == 'bilder' and p.as_posix() not in alles)
    dateien = [p for p in dateien if p not in weg]
    ausgeliefert = sorted(set(dateien) | {Path('sitemap.xml'), Path('robots.txt')})

    ziel.parent.mkdir(parents=True, exist_ok=True)
    neu = Path(tempfile.mkdtemp(prefix='.veroeffentlichung-', dir=ziel.parent))
    try:
        for p in dateien:
            (neu / p).parent.mkdir(parents=True, exist_ok=True)
            if p in texte:
                (neu / p).write_text(texte[p], encoding='utf-8', newline='\n')
            else:
                shutil.copy2(QUELLE / p, neu / p)
        eintraege = sitemap(neu, ziel, heute, noindex, seiten_liste)
        if [u for u, _ in eintraege] != [url_fuer(s) for s in seiten_liste if s not in noindex]:
            fehler('sitemap.xml: die Seiten passen nicht zu den Seiten ohne noindex')
        if pruefen(neu, ausgeliefert, seiten, noindex, ld_seiten, umleiten) != set(hashes):
            fehler('Die Hashes in vercel.json passen nicht zu den Skripten in den Seiten')

        marker = marker_suchen(neu, ausgeliefert)
        if marker:
            liste = '\n'.join(f'  {ort}: {m}' for ort, m in marker)
            if not entwurf:
                fehler(f'{len(marker)} offene Stellen [[ZU PRÜFEN …]]; erst klären oder mit --entwurf bauen:\n{liste}')
            print(f'Entwurf: {len(marker)} offene Stellen [[ZU PRÜFEN …]] (Seiten damit tragen noindex):\n{liste}')

        if ziel.exists():
            alt = Path(tempfile.mkdtemp(prefix='.veroeffentlichung-alt-', dir=ziel.parent))
            alt.rmdir()
            ziel.rename(alt)
            neu.rename(ziel)
            shutil.rmtree(alt)
        else:
            neu.rename(ziel)
    finally:
        if neu.exists():
            shutil.rmtree(neu)

    groesse = sum((ziel / p).stat().st_size for p in ausgeliefert)
    print(f'{"Entwurf" if entwurf else "Veröffentlichung"} in {ziel}, Adresse {BASIS_URL}')
    print(f'Ausgabe: {ausgabe}' + (f' (unter / die Startseite als Platzhalter; dazu {", ".join(seiten_liste[1:])} und '
                                   f'{FEHLERSEITE}; {len(umleiten) * 2} Weiterleitungen mit 307 auf /)' if platz else ' (die volle Website)'))
    print(f'{len(ausgeliefert)} Dateien, {groesse / 1024:.1f} KB; {len(hashes)} Skripte in den Seiten, je mit Hash in script-src')
    print('Sitemap: ' + ', '.join(f'{u.removeprefix(BASIS_URL) or "/"} {d}' for u, d in eintraege))
    if platz:
        print(f'Adressen ohne .html (cleanUrls); noindex: {", ".join(sorted(noindex))}')
    else:
        print(f'Adressen ohne .html (cleanUrls); noindex: {", ".join(sorted(noindex)) or "keine"}; '
              f'Texte in daten/texte.js: {zahl_texte} ({LESESEITE} {"in der Sitemap" if zahl_texte else "mit noindex, nicht in der Sitemap"}'
              + ''.join(f'; {s} {"in der Sitemap" if art in arten else "ohne Text ihrer Art: noindex"}' for s, art in LISTENSEITEN.items()) + ')')
    print('Privat, in beiden Ausgaben (noindex und X-Robots-Tag, nicht in der Sitemap, von keiner anderen Datei genannt): '
          + ', '.join(f'{s} unter {adresse(s)} (Vorschaubild {vorschau(s)[0]}'
                      + ('; der Brief verschlüsselt' if s in VERSCHLUESSELT else '') + ')' for s in PRIVATE_SEITEN)
          + '; sie verweisen aufeinander')
    print('Strukturierte Daten: ' + ', '.join(f'{s} {t}' for s, t in ld_seiten.items())
          + f'; Tarif bei Vercel: {TARIF or "offen (beide Fassungen und die Markierung stehen im Datenschutz)"}')
    print('Ausgelassen: ' + ', '.join(sorted(AUSLASSEN) + [p.as_posix() for p in weg_seiten]
                                      + [p.as_posix() + ' (nirgends verwiesen)' for p in weg]))
    if platz:
        print('Bücher für Zeitband und Regal: ' + ', '.join(f'{p} {artefakt.buecher_zahl(texte[Path(p)])} von {n} Einträgen'
                                                             for p, n in buecher_vorher.items()))


if __name__ == '__main__':
    main()
