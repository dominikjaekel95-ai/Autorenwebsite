# Arbeitsstand 17. Dezember 2026 (nicht live)

Zwischenstand, gesichert vor einer Pause. Nichts davon ist in `website-c/` oder `veroeffentlichung/`;
die Live-Seite ist unverändert (Vercel baut nur neu, wenn sich `veroeffentlichung/` ändert).
Live geht erst etwas, wenn Dominik zugestimmt hat.

## 1. Bitcoin-Münze auf der Satoshi-Seite (Entwurf C, „Genesis-Münze“)
- `muenze/satoshi.html`: fertig gebaut und geprüft (Stand vor der Designprüfung). Patch gegen das Repo: `muenze/gegen-repo.patch`.
- `muenze/satoshi.nach-designpruefung-unabgenommen.html`: mit den Nachbesserungen der Designprüfung, deren Abnahme abgebrochen wurde.
- Desktop unter den Figuren; unter 75rem am Ende des Buchs, nach „Wie er gemacht ist“ (Platz auf dem Handy: Dominik entscheidet).
- Bilder: `bilder/muenze-*.png`.

## 2. Startseite: aufklappbares „Mein digitales Bücherregal“ (Entwurf A, „der Buchrücken“) und Satoshi zeichnet sich selbst (weiß)
- `startseite/index.html`: fertig gebaut und geprüft (Stand vor der Designprüfung), enthält beides. Patch gegen das Repo: `startseite/gegen-repo.patch`.
- `startseite/index.designfix-abgebrochen.html`: Nachbesserung der Designprüfung, mittendrin abgebrochen – nur als Ideenquelle, nicht verwenden.
- Bilder: `bilder/buecherregal-*.png`, `bilder/satoshi-weiss-vorher-nachher.png`.

## 3. Variante „Satoshi am Ende schwarz wie die übrigen Rücken“
- Gebaut und unabhängig geprüft; die Nachbesserung lief noch, als abgebrochen wurde.
- `satoshi-schwarz/schwarz.patch` gilt gegen die weiße Fassung, `gegen-repo.patch` gegen das Repo, `doku.patch` für die Gestaltungsdoku.
- `satoshi-schwarz/index.html` ist die Seite mit der schwarzen Fassung, ohne Zeitband.
- Bild: `bilder/satoshi-live-weiss-schwarz.png` (Live / weiß / schwarz am Ende).

## Befunde
`befunde/*.jsonl` sind die Protokolle der abgebrochenen Prüfläufe, mit den Befunden der Designprüfer (Gestaltung, Bewegung, Technik) und der Prüfung der schwarzen Fassung.

## Fortsetzen
1. Designprüfung von Münze und Bücherregal zu Ende führen: Befunde nachbessern und unabhängig abnehmen.
2. Zwei Designprüfer entscheiden zwischen Satoshi weiß und schwarz am Ende; die gewählte Fassung in `startseite/index.html` einarbeiten.
3. Gemeinsamen Vergleich an Dominik; nach seiner Zustimmung in `website-c/` übernehmen, Doku nachziehen, bauen, alle Prüfprogramme laufen lassen, dann live.
