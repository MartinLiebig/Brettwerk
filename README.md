# ♞ Brettwerk `v1.2.1`

Ein schlanker, komplett offline-fähiger **Schachturnier-Manager** in jeweils einer einzigen HTML-Datei – **Schweizer System** ([`swiss.html`](swiss.html)) und **Rundenturnier im Rutschsystem** ([`round-robin.html`](round-robin.html)) – ohne Server, ohne Installation und ohne externe Abhängigkeiten.

Entwickelt für Vereins-, Schulschach- und Open-Turniere.

---

## Features

- **Single-File, 100 % Offline & Direkt Teilbar:**
  - Einfach [`swiss.html`](swiss.html) (Schweizer System) oder [`round-robin.html`](round-robin.html) (Rundenturnier / Rutschsystem) im Browser öffnen – alle Daten bleiben lokal.
  - **HTML-Speicherung zum Teilen:** Über **„HTML speichern“** wird der gesamte aktuelle Turnierstand direkt *in die HTML-Datei selbst* eingebettet. Diese `.html`-Datei lässt sich direkt per E-Mail, Messenger, Cloud oder Webseite teilen – Empfänger öffnen einfach die HTML-Datei und sehen sofort das komplette Turnier (ohne zusätzliche JSON-Datei).
  - **Live-Auto-Save (Chrome / Edge / Brave):** Nach einmaligem Auswählen der Zieldatei über **„HTML speichern“** wird jede Änderung (jedes Ergebnis, jede neue Runde) automatisch direkt in die `.html`-Datei auf der Festplatte geschrieben.
- **Schweizer-System Paarungs-Engine ([`swiss.html`](swiss.html)):**
  - Punktgruppenpaarung (FIDE-Dutch-Stil) mit Backtracking-Solver zur Vermeidung von Wiederholungspaarungen.
  - **Strikte FIDE-Farbregeln:** Maximale Farbdifferenz `|Weiß − Schwarz| ≤ 2` zu jedem Zeitpunkt (damit nach ungerader Partieanzahl wie 5 oder 7 Runden garantiert `4:3` bzw. `3:4` – maximal 1× mehr die eine Farbe als die andere), **niemals 3× dieselbe Farbe in Folge** (`WWW` / `SSS` verboten), Minimierung von Farbkonflikten innerhalb jeder Punktgruppe sowie alternierende Brettfarben ab Runde 1.
  - Faire Spielfrei-Vergabe (*Bye* für den letztplatzierten Spieler ohne bisheriges Spielfrei).
  - **Manuelle Korrektur:** Paarungen und Spielfrei lassen sich bei Bedarf per Dropdown tauschen (inkl. Warnhinweis bei Wiederholungs- oder Farbregelverstoß).
- **Rundenturnier im Rutschsystem ([`round-robin.html`](round-robin.html)):**
  - **Live-Sitzplan- & Wechsel-Schema (SVG) direkt oben auf der Seite:** Zeigt vor dem Start eine Vorschau und während des Turniers für jede Runde alle Bretter, Farben (`Weiß`/`Schwarz`), Live-Ergebnisse sowie die Wechselpfeile im Uhrzeigersinn:
    - **Gerade Spielerzahl:** Platz 1 bleibt an Brett 1 sitzen (`📌 BLEIBT`) – alle anderen rutschen nach jeder Runde 1 Platz im Uhrzeigersinn weiter.
    - **Ungerade Spielerzahl:** Alle Spieler rutschen nach jeder Runde 1 Platz im Uhrzeigersinn weiter – wer gegenüber dem `SPIELFREI`-Platz sitzt, hat spielfrei (`0` Punkte).
  - Unterstützt **Einfachrundig (1×)** und **Doppelrundig (2× mit Farbwechsel)**, **Plätze mischen**, **Sonneborn-Berger-Feinwertung** sowie eine vollständige **`N × N`-Kreuztabelle**.
- **DSB-Spielerdatenbank & Live-Autovervollständigung:**
  - Über [`scripts/update-dsb-db.py`](scripts/update-dsb-db.py) (reine Python-3-Standardbibliothek, keine externen Pakete) lässt sich der tagesaktuelle DSB-DWZ-Datenbestand (inkl. FIDE-Elo, Titel, Verein, Geburtsjahr und Geschlecht) herunterladen und in eine kompakte JSON-Datei (`dsb-players.json`) kompilieren.
  - Einmalig über **„Spieler importieren“** geladen, steht die Datenbank sowohl für die **Live-Autovervollständigung direkt im Namensfeld** (`↑`/`↓` + `Enter` oder Klick) als auch für die Mehrfachauswahl nach Name, Verein oder ZPS bereit – zwischengespeichert im Browser (`IndexedDB`), sodass gespeicherte Turnier-HTML-Dateien klein und datenschutzfreundlich bleiben.
- **Flexibler Turniermodus:**
  - Klassisch (1 Partie pro Runde) oder **Mini-Matches** (mehrere Partien pro Paarung, z. B. Best-of-2 / Best-of-3, mit Brettpunkten als erster Feinwertung).
  - Spieler können während des Turniers **zurückgezogen** (*Withdrawn*) und reaktiviert werden – bisherige Ergebnisse bleiben erhalten.
- **Tabellen & Sonderwertungen:**
  - **Einzelwertung:** Punkte, (optional Brettpunkte), **Buchholz** (`swiss.html`) bzw. **Sonneborn-Berger** (`round-robin.html`), Wertungszahl und S–U–N-Bilanz.
  - **Gruppensieger:** Automatische Auswertung und farbliche Hervorhebung für *Gesamtsieger(in)* und *Beste Spielerin* je Wettkampfgruppe (z. B. `U14`, `Klasse 5-8`).
  - **Team-Wertung:** Automatische Mannschaftstabelle aus der Punktesumme (und Feinwertungssumme) der **Top-4-Spieler** jedes Teams / Vereins / jeder Schule.
- **JSON als zusätzliches Backup:**
  - Jederzeitiger Export und Import des kompletten Turnierstands als `.json` (der Import akzeptiert auch gespeicherte `.html`-Turnierdateien).
  - Automatisches zeitgestempeltes JSON-Sicherheitsbackup vor einem Turnier-Reset.
- **Zweisprachig (`DE` / `EN`):** Vollständig umschaltbar inkl. lokalisierter Geschlechtsauswahl (`m/w/d` auf Deutsch, `Gender` mit `m/f/d` auf Englisch).

---

## Schnellstart

1. [`swiss.html`](swiss.html) (Schweizer System) oder [`round-robin.html`](round-robin.html) (Rundenturnier / Rutschsystem) herunterladen und im Browser öffnen.
2. Turniername, Modus/Rundenanzahl und ggf. Partien pro Runde einstellen.
3. *(Empfohlen)* Oben rechts auf **HTML speichern** klicken und eine Datei (z. B. `Vereinsmeisterschaft-2026.html`) wählen – in Chrome/Edge werden ab dann alle Ergebnisse **automatisch direkt in diese HTML-Datei** gespeichert.
4. Spieler einzeln anlegen (inkl. Live-Autovervollständigung nach Laden der DSB-JSON), über **Spieler importieren** aus der Datenbank auswählen oder per **Mehrere hinzufügen** (*Bulk Add*) kommagetrennt einfügen (alle Felder nach dem Namen sind optional):
   ```text
   Name, m/w/d, Wertungszahl, Team, Geburtsjahr, Wettkampfgruppe
   Clara Bergmann, w, 1350, Schiller-Gymnasium, 2010, Klasse 9-13
   Jonas Weber, m, 1480, SV Musterstadt, 2009, Klasse 9-13
   ```
5. Auf **Turnier starten** klicken und Ergebnisse pro Brett eintragen (`swiss.html`: Folgerunden über **Nächste Runde generieren** auslosen; `round-robin.html`: alle Runden sind sofort über Tabs / **Nächste Runde →** inkl. Sitzplan-Schema abrufbar). Zum Teilen einfach die gespeicherte `.html`-Datei verschicken!

### Optional: Aktuelle DSB-DWZ-Spielerdatenbank erzeugen

```bash
python3 scripts/update-dsb-db.py                  # Ganz Deutschland (LV-0) -> dsb-players.json
python3 scripts/update-dsb-db.py --lv 6           # Nur NRW (LV-6)
python3 scripts/update-dsb-db.py --club "Bottrop" # Nach Verein filtern
python3 scripts/update-dsb-db.py --active-only    # Nur aktive Mitglieder
```

Anschließend in [`swiss.html`](swiss.html) oder [`round-robin.html`](round-robin.html) auf **Spieler importieren** → **JSON laden…** klicken und `dsb-players.json` auswählen.

---

## English Overview

**Brettwerk** is a zero-dependency, offline-first chess tournament manager available as standalone single-file HTML/JS apps for both **Swiss-system** ([`swiss.html`](swiss.html)) and **Round-Robin / Rutschsystem** ([`round-robin.html`](round-robin.html)) tournaments. Open either file in any modern browser to run tournaments completely offline.

- **Self-Contained Shareable HTML:** **Save HTML** embeds the entire tournament state directly inside a standalone `.html` file (with live auto-save to disk in Chromium browsers), alongside JSON export/import backups.
- **Swiss System ([`swiss.html`](swiss.html)):** FIDE-compliant score-group pairing with backtracking, strict color balance, manual pairing swaps, player withdrawals, and Buchholz tiebreaks.
- **Round-Robin / Rutschsystem ([`round-robin.html`](round-robin.html)):** Live SVG seating & clockwise rotation schema on top of the page (Seat 1 pinned for even player counts; rotating Bye chair for odd counts), single (`1×`) & double (`2×`) round-robin modes, seat shuffling, Sonneborn-Berger tiebreaks, and an `N × N` crosstable.
- **DSB Player Database & Autocomplete:** Run [`scripts/update-dsb-db.py`](scripts/update-dsb-db.py) to fetch and compile the latest German Chess Federation (DSB) DWZ/FIDE database into JSON, then load it once via **Import Players** for instant bulk search and live autocomplete in the Player name field (cached in browser `IndexedDB` so saved tournament HTML files stay small and private).
- **Awards & Localization:** Multi-game mini-matches, automatic group & best-woman awards, top-4 team standings, and an instant **EN / DE** toggle (with localized `Gender` `m/f/d` in English and `m/w/d` in German).

---

## Lizenz / License

Veröffentlicht unter der [MIT License](LICENSE).  
**Copyright (c) 2026 Martin Liebig - SV Bottrop 1921**
