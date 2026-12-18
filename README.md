# ♞ Brettwerk `v1.2.0`

Ein schlanker, komplett offline-fähiger **Schachturnier-Manager** in jeweils einer einzigen HTML-Datei – **Schweizer System** ([`swiss.html`](swiss.html)) und **Rundenturnier im Rutschsystem** ([`round-robin.html`](round-robin.html)) – ohne Server, ohne Installation und ohne externe Abhängigkeiten.

Entwickelt für Vereins-, Schulschach- und Open-Turniere.

---

## Features

- **Single-File, 100 % Offline & Direkt Teilbar:**
  - Einfach [`swiss.html`](swiss.html) im Browser öffnen – alle Daten bleiben lokal.
  - **HTML-Speicherung zum Teilen:** Über **„HTML speichern"** wird der gesamte aktuelle Turnierstand direkt *in die HTML-Datei selbst* eingebettet. Diese `.html`-Datei lässt sich direkt per E-Mail, Messenger, Cloud oder Webseite teilen – Empfänger öffnen einfach die HTML-Datei und sehen sofort das komplette Turnier (ohne zusätzliche JSON-Datei).
  - **Live-Auto-Save (Chrome / Edge / Brave):** Nach einmaligem Auswählen der Zieldatei über **„HTML speichern"** wird jede Änderung (jedes Ergebnis, jede neue Runde) automatisch direkt in die `.html`-Datei auf der Festplatte geschrieben.
- **Schweizer-System Paarungs-Engine (FIDE-Farbregeln):**
  - Punktgruppenpaarung (FIDE-Dutch-Stil) mit Backtracking-Solver zur Vermeidung von Wiederholungspaarungen.
  - **Strikte FIDE-Farbregeln:** Maximale Farbdifferenz `|Weiß − Schwarz| ≤ 2` zu jedem Zeitpunkt (damit nach ungerader Partieanzahl wie 5 oder 7 Runden garantiert `4:3` bzw. `3:4` – maximal 1× mehr die eine Farbe als die andere), **niemals 3× dieselbe Farbe in Folge** (`WWW` / `SSS` verboten), Minimierung von Farbkonflikten innerhalb jeder Punktgruppe sowie alternierende Brettfarben ab Runde 1.
  - Faire Spielfrei-Vergabe (*Bye* für den letztplatzierten Spieler ohne bisheriges Spielfrei).
  - **Manuelle Korrektur:** Paarungen und Spielfrei lassen sich bei Bedarf per Dropdown tauschen (inkl. Warnhinweis bei Wiederholungs- oder Farbregelverstoß).
- **Flexibler Turniermodus:**
  - Klassisch (1 Partie pro Runde) oder **Mini-Matches** (mehrere Partien pro Paarung, z. B. Best-of-2 / Best-of-3, mit Brettpunkten als erster Feinwertung).
  - Spieler können während des Turniers **zurückgezogen** (*Withdrawn*) und reaktiviert werden – bisherige Ergebnisse bleiben erhalten.
- **Tabellen & Sonderwertungen:**
  - **Einzelwertung:** Punkte, (optional Brettpunkte), **Buchholz-Wertung** (Spielfrei zählt als virtueller Gegner mit der eigenen Punktzahl), Wertungszahl und S–U–N-Bilanz.
  - **Gruppensieger:** Automatische Auswertung und farbliche Hervorhebung für *Gesamtsieger(in)* und *Beste Spielerin* je Wettkampfgruppe (z. B. `U14`, `Klasse 5-8`).
  - **Team-Wertung:** Automatische Mannschaftstabelle aus der Punktesumme (und Buchholz-Summe) der **Top-4-Spieler** jedes Teams / Vereins / jeder Schule.
- **Rundenturnier im Rutschsystem ([`round-robin.html`](round-robin.html)):**
  - **Live-Sitzplan- & Wechsel-Schema (SVG) direkt oben auf der Seite:** Zeigt für jede Runde alle Bretter, Farben (`Weiß`/`Schwarz`), Live-Ergebnisse sowie die Wechselpfeile im Uhrzeigersinn (bei gerader Spielerzahl bleibt Platz 1 an Brett 1 sitzen; bei ungerader Spielerzahl rücken alle Spieler am Spielfrei-Platz vorbei).
  - Unterstützt **Einfachrundig (1×)** und **Doppelrundig (2× mit Farbwechsel)**, Plätze mischen, **Sonneborn-Berger-Feinwertung** sowie eine vollständige **`N × N`-Kreuztabelle**.
- **DSB-Spielerdatenbank & Autovervollständigung:**
  - Über [`scripts/update-dsb-db.py`](scripts/update-dsb-db.py) lässt sich der aktuelle DSB-DWZ-Datenbestand (inkl. FIDE-Elo, Titel, Verein, Geburtsjahr und Geschlecht) herunterladen und in eine kompakte JSON-Datei (`dsb-players.json`) kompilieren.
  - Einmalig über **„Spieler importieren"** geladen, steht die Datenbank sowohl für die **Live-Autovervollständigung direkt im Namensfeld** (mit Tastatursteuerung `↑`/`↓` + `Enter`) als auch für die Mehrfachauswahl nach Name, Verein oder ZPS bereit – zwischengespeichert im Browser (`IndexedDB`), sodass gespeicherte Turnier-HTML-Dateien klein und datenschutzfreundlich bleiben.
- **JSON als zusätzliches Backup:**
  - Jederzeitiger Export und Import des kompletten Turnierstands als `.json` (der Import akzeptiert auch gespeicherte `.html`-Turnierdateien).
  - Automatisches zeitgestempeltes JSON-Sicherheitsbackup vor einem Turnier-Reset.
- **Zweisprachig:** Vollständig auf **Deutsch (`DE`)** und **Englisch (`EN`)** umschaltbar.

---

## Schnellstart

1. [`swiss.html`](swiss.html) herunterladen und im Browser öffnen.
2. Turniername, Rundenanzahl und ggf. Partien pro Runde einstellen.
3. *(Empfohlen)* Oben rechts auf **HTML speichern** klicken und eine Datei (z. B. `Vereinsmeisterschaft-2026.html`) wählen – in Chrome/Edge werden ab dann alle Ergebnisse **automatisch direkt in diese HTML-Datei** gespeichert.
4. Spieler einzeln anlegen oder per **Mehrere hinzufügen** (*Bulk Add*) kommagetrennt einfügen (alle Felder nach dem Namen sind optional):
   ```text
   Name, m/w/d, Wertungszahl, Team, Geburtsjahr, Wettkampfgruppe
   Clara Bergmann, w, 1350, Schiller-Gymnasium, 2010, Klasse 9-13
   Jonas Weber, m, 1480, SV Musterstadt, 2009, Klasse 9-13
   ```
5. Auf **Turnier starten** klicken, Ergebnisse pro Brett auswählen und über **Nächste Runde generieren** die Folgerunden auslosen. Zum Teilen einfach die gespeicherte `.html`-Datei verschicken!

---

## English Overview

**Brettwerk** is a zero-dependency, single-file HTML/JS Swiss-system chess tournament manager ([`swiss.html`](swiss.html)). Just open the file in any modern browser to run tournaments completely offline. Via **Save HTML**, the entire tournament state is embedded directly into a self-contained, shareable `.html` file (with live auto-save to disk in Chromium browsers) so anyone can view or continue the tournament without needing separate JSON files, while JSON export/import remains built in as an additional backup. Includes score-group pairing with backtracking, manual pairing swaps, player withdrawals, Buchholz tiebreaks, multi-game mini-matches, automatic group & best-woman awards, top-4 team standings, and an instant **EN / DE** language toggle.

---

## Lizenz / License

Veröffentlicht unter der [MIT License](LICENSE).  
**Copyright (c) 2026 Martin Liebig - SV Bottrop 1921**
