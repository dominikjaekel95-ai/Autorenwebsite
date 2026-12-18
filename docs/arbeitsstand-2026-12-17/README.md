# Arbeitsstand 17. Dezember 2026 (nicht live)

Zwischenstand, gesichert vor einer Pause. Nichts davon ist in `website-c/` oder `veroeffentlichung/`;
die Live-Seite ist unverändert (Vercel baut nur neu, wenn sich `veroeffentlichung/` ändert).
Live geht erst etwas, wenn Dominik zugestimmt hat.

## 1. Bitcoin-Münze auf der Satoshi-Seite (Entwurf C, „Genesis-Münze“)
- `muenze/satoshi.html`: nach der Designprüfung nachgebessert und unabhängig **abgenommen** (kein Muss-Befund offen). Patch gegen das Repo: `muenze/gegen-repo.patch`.
- Neu nach der Prüfung: Die Münze zeichnet sich erst, wenn sie ganz im Bild ist und das Rollen ruht. Wer vorher wegrollt, sieht sie beim Zurückkommen von vorn. Das ₿ beginnt am Stamm.
- Offene Kleinigkeiten der Abnahme: erst zurücknehmen, wenn nichts mehr zu sehen ist; aria-label mit der Schlagzeile; Doku (3.8, 04, 7.1, 7.3, 9.2, Anhang A/B) wegen der Kapitälchen-Ausnahme.
- Desktop unter den Figuren; unter 75rem am Ende des Buchs, nach „Wie er gemacht ist“ (Platz auf dem Handy: Dominik entscheidet).
- Bilder: `bilder/muenze-*.png`.

## 2. Startseite: aufklappbares „Mein digitales Bücherregal“ (Entwurf A, „der Buchrücken“) und Satoshi zeichnet sich selbst (weiß)
- `startseite/index.html`: nach der Designprüfung nachgebessert und unabhängig **abgenommen**, enthält beides. Patch gegen das Repo: `startseite/gegen-repo.patch`.
- Neu nach der Prüfung: kein grauer Hof mehr; der Glanz läuft nur dreimal und einmal beim Wiederkommen; Strich an der Überschrift beim Zeigen und Fokus; Doppelklick wirkt wie ein Klick; erster Klick halb so träge; Band fährt am Telefon ruhiger mit; ein durchgehendes Brett; Zeichen etwas kleiner.
- Vor dem Livegang zu entscheiden: Zustand des Regals im Verlaufseintrag (für die Zurück-Taste) – mit der Datenschutzerklärung („speichert nichts in Ihrem Browser“) vereinbar oder weglassen.
- Bilder: `bilder/buecherregal-*.png`, `bilder/satoshi-weiss-vorher-nachher.png`.

## 3. Variante „Satoshi am Ende schwarz wie die übrigen Rücken“
- Gebaut, unabhängig geprüft und nachgebessert: Kommt das Regal spät (langsames Netz), zeichnet sich Satoshi schneller und steht trotzdem vor dem Ende des Globus; ein Klick mitten im Zeichnen beendet es sofort; im Kontrastmodus steht er gleich da. Der Prüfer empfiehlt Schwarz vor Weiß (am Ende pixelgleich wie live, keine Dauer-Ausnahme im Regal).
- `satoshi-schwarz/schwarz.patch` gilt gegen die weiße Fassung, `gegen-repo.patch` gegen das Repo, `doku.patch` für die Gestaltungsdoku.
- `satoshi-schwarz/index.html` ist die Seite mit der schwarzen Fassung, ohne Zeitband.
- Bild: `bilder/satoshi-live-weiss-schwarz.png` (Live / weiß / schwarz am Ende).

## Designprüfung weiß gegen schwarz (18. Dezember)
- Beide Fassungen auf die abgenommene Startseite gebracht, gebaut und geprüft. Die schwarze Fassung mit Bücherregal: `satoshi-schwarz/index-mit-buecherregal.html` (Patch passte sauber).
- Zwei unabhängige Designprüfer empfehlen **Schwarz** (Gestaltung: klar, Bewegung: knapp). Hauptgrund: Zwischen etwa 1000 und 1320 px Breite tragen die Rücken keine Titel, dort wäre ein weißer Satoshi ein leerer Kasten – genau der Platzhalter-Eindruck, wegen dem die eigenen Rücken im Oktober dunkel wurden. Außerdem ist Satoshi auf der Satoshi-Seite und in der Bibliothek dunkel.
- Schwäche von Schwarz: Die steigende Tinte mit weicher 8-px-Kante liest sich etwas wie ein Füllstand und fällt in den Auftritt des Globus. Vorschlag: Kante 2 px, Tinte früher und kürzer.
- Bild: `bilder/satoshi-weiss-schwarz-1440.png`.

### Nachbesserung und Abnahme Schwarz (18. Dezember) – abgenommen
- Geändert nur im Satoshi-Block: Tintenkante 2 px statt 8 px, Tinte ab 0,95 s für 0,6 s (vorher ab 1,05 s für 0,8 s). Satoshi steht bei 1440 × 900 rund 0,57 s vor dem Ende des Globus (vorher 0,27 s), der Globus bleibt das Letzte.
- Endstand: `satoshi-schwarz/index-mit-buecherregal.html` (abgenommene Startseite mit Bücherregal und Satoshi schwarz am Ende), Patch gegen das Repo: `satoshi-schwarz/mit-buecherregal-gegen-repo.patch`. Das Bücherregal ist byte-gleich mit der abgenommenen Fassung.
- Fertiges Regal pixelgleich mit live (1440, 1280, 768, 393, 360 px, DPR 1 und 2). Konsole und CSP leer.
- Unabhängige Abnahme: abgenommen, kein „muss“. Offen als „kann“:
  - Der Name über dem herausgezogenen Rücken überlappt den Kopf um etwa 10 px (gibt es schon live, betrifft alle Rücken; eigener kleiner Auftrag).
  - Auf sehr langsamen Geräten endet Satoshi nur 0,2 s vor dem Globus.
  - Bei der Übernahme das Prüfprogramm (`satoshi-schwarz/pruefen-schwarz-angepasst.cjs`) und gestaltung-website-c.md 7.1 nachziehen.
- Bilder: `bilder/satoshi-schwarz-tinte-1440-vorher-nachher.png`, `bilder/satoshi-schwarz-tinte-393-vorher-nachher.png`, `bilder/satoshi-schwarz-zeitplan-1440.png`, `bilder/satoshi-schwarz-ende-1440-wie-live.png`, `bilder/satoshi-name-herausgezogen-1440.png`.

## Befunde
`befunde/*.jsonl` sind die Protokolle der Prüfläufe, mit den Befunden der Designprüfer (Gestaltung, Bewegung, Technik) und der Prüfung der schwarzen Fassung.

## Fortsetzen
1. (erledigt) Designprüfung von Münze und Bücherregal: nachgebessert und abgenommen.
2. (erledigt) Satoshi weiß gegen schwarz: beide Prüfer für Schwarz, nachgebessert und abgenommen. Endstand in `satoshi-schwarz/index-mit-buecherregal.html`.
3. (erledigt 18. Dezember) Gemeinsamer Vergleich als privates Artefakt an Dominik, mit den echten Seiten zum Anklicken und acht Fragen mit Empfehlung. Offen: seine Antwort; nach seiner Zustimmung in `website-c/` übernehmen, Doku nachziehen, bauen, alle Prüfprogramme laufen lassen, dann live.
