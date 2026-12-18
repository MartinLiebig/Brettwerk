# Changelog

Alle nennenswerten Änderungen an **Brettwerk** werden in dieser Datei dokumentiert.  
Das Projekt orientiert sich an [Semantic Versioning](https://semver.org/lang/de/).

---

## [1.2.1] – 2026-12-18

### Dokumentation
- [`README.md`](README.md) vollständig für [`round-robin.html`](round-robin.html) (Rutschsystem, Live-SVG-Schema, Sonneborn-Berger, Kreuztabelle), [`scripts/update-dsb-db.py`](scripts/update-dsb-db.py) (DSB-Datenbank & Autovervollständigung) sowie die lokalisierte Geschlechtsauswahl (`m/w/d` / `m/f/d`) auf Deutsch und Englisch aktualisiert.

---

## [1.2.0] – 2026-12-18

### Hinzugefügt
- **Rundenturnier im Rutschsystem ([`round-robin.html`](round-robin.html)):**
  - Gleiches Design, Zweisprachigkeit (`DE`/`EN`), `HTML speichern` mit Live-Auto-Save, JSON-Backup, `Gender`/`m/w/d`-Auswahl, Bulk-Import sowie DSB-JSON-Spielerdatenbank & Live-Autovervollständigung wie [`swiss.html`](swiss.html).
  - **Live-SVG-Sitzplan & Wechselrichtung oben auf der Seite:** Zeigt vor dem Start eine Vorschau und während des Turniers für jede Runde die echten Spieler, Farben, Brett-Ergebnisse, den fixierten Platz 1 (`📌 BLEIBT`) bei gerader Spielerzahl bzw. den `SPIELFREI`-Platz bei ungerader Spielerzahl sowie alle Wechselpfeile im Uhrzeigersinn.
  - **Rutschsystem-Spielplan:** Einfachrundig (`1×`) und Doppelrundig (`2×` mit Farbwechsel), Plätze mischen, Mini-Matches, `0`-Punkte-Spielfrei, Runden-Tabs inkl. Vorherige/Nächste Runde.
  - **Auswertung:** **Sonneborn-Berger** als Feinwertung, **`N × N`-Kreuztabelle**, Gruppensieger und Top-4-Team-Wertung.

---

## [1.1.1] – 2026-12-15

### Geändert
- **Geschlechtsauswahl (`m/w/d` / `m/f/d`) & englische Bezeichnung:**
  - Auf Englisch heißt das Feld nun durchgängig **`Gender`** mit den Optionen **`m` / `f` / `d`**.
  - Auf Deutsch stehen die Optionen **`m` / `w` / `d`** zur Verfügung.
  - Beim Umschalten zwischen `DE` und `EN` werden Dropdowns, Tabellen, Autovervollständigung und DB-Import live aktualisiert; Bulk-Import und [`scripts/update-dsb-db.py`](scripts/update-dsb-db.py) unterstützen nun ebenfalls `d`.

---

## [1.1.0] – 2026-12-14

### Hinzugefügt
- **DSB-DWZ-Updater-Skript ([`scripts/update-dsb-db.py`](scripts/update-dsb-db.py)):**
  - Lädt den aktuellen DSB-CSV-Export (`LV-0-csv.zip` für ganz Deutschland oder optional einzelne Landesverbände wie `--lv 6` für NRW) ohne externe Python-Abhängigkeiten herunter und kompiliert `spieler.csv` + `vereine.csv` in eine kompakte JSON-Datei (`dsb-players.json`).
  - Unterstützt optionale Filter (`--lv`, `--club`, `--active-only`, `--zip`, `-o`).
- **Spielerdatenbank-Import & Live-Autovervollständigung in [`swiss.html`](swiss.html):**
  - Neuer Button **„Spieler importieren"** (*Import Players*) zum Laden der kompilierten DSB-JSON-Datei (oder eigener Spieler-JSON-Arrays) mit Suche nach Name, Verein oder ZPS, DWZ/FIDE-Elo-Umschaltung, optionaler Gruppenzuweisung, Duplikaterkennung und Einzel- sowie Mehrfachübernahme.
  - **Live-Dropdown direkt im normalen Spieler-Namensfeld** (`↑`/`↓` + `Enter` oder Klick) zum automatischen Ausfüllen von Name, `m/w`, Team/Verein, Wertungszahl und Geburtsjahr.
  - Automatisches Zwischenspeichern der geladenen Datenbank im Browser (`IndexedDB`) inkl. Auto-Load beim Öffnen – ohne die Datenbank in gespeicherte `.html`-Turnierdateien einzubetten.

---

## [1.0.0] – 2026-12-13

Erstes öffentliches Release von **Brettwerk** ([`swiss.html`](swiss.html)).

### Hinzugefügt
- **Single-File Schweizer-System Turniermanager:** Komplett offline-fähige Web-Anwendung in einer einzigen HTML-Datei ohne externe Abhängigkeiten.
- **Direkt teilbare HTML-Speicherung (`HTML speichern`):**
  - Einbettung des gesamten Turnierstands direkt in die `.html`-Datei zum einfachen Weitergeben per E-Mail, Messenger, Cloud oder Webseite – ohne separate JSON-Datei.
  - Live-Auto-Save direkt in die verknüpfte `.html`-Datei in Chromium-Browsern (Chrome, Edge, Brave) über die *File System Access API*; direkter HTML-Download als Fallback in allen anderen Browsern.
  - Isolierte Speicherung pro Turnier-ID zur Vermeidung von `localStorage`-Konflikten beim parallelen Öffnen mehrerer Turnierdateien.
- **FIDE-konforme Paarungs- & Farb-Engine:**
  - Punktgruppenpaarung (FIDE-Dutch-Stil) mit Backtracking-Solver und striktem Wiederholungsverbot.
  - Strikte FIDE-Farbregeln (`|Weiß − Schwarz| ≤ 2` zu jedem Zeitpunkt bzw. garantiert `±1` nach ungerader Partieanzahl, niemals `3×` dieselbe Farbe in Folge, Minimierung von Farbkonflikten innerhalb jeder Punktgruppe, alternierende Brettfarben ab Runde 1).
  - Automatische Spielfrei-Vergabe (*Bye*) an den letztplatzierten aktiven Spieler ohne bisheriges Spielfrei.
  - Manuelles Tauschen von Paarungen per Dropdown inkl. Warn-Badges bei Wiederholungen oder FIDE-Farbverstößen.
- **Spieler- & Rundenverwaltung:**
  - Einzel-Eingabe und kommagetrennter CSV-Bulk-Import (Name, m/w, Wertungszahl, Team, Geburtsjahr, Wettkampfgruppe).
  - Rückzug (*Withdrawn*) und Reaktivierung von Spielern während eines laufenden Turniers unter Beibehaltung bisheriger Ergebnisse.
  - Unterstützung für Einzelpartien sowie Mini-Matches (mehrere Partien pro Paarung mit Brettpunkten als erster Feinwertung).
  - Punkteanzeige (Stand zu Rundenbeginn) direkt hinter den Spielernamen in der Paarungsübersicht.
- **Tabellen & Sonderwertungen:**
  - Einzeltabelle mit Buchholz-Feinwertung (Spielfrei zählt als virtueller Gegner mit der eigenen Punktzahl), S–U–N-Bilanz und alternierender Zeilenfärbung für bessere Lesbarkeit.
  - Automatische Auswertung und farbliche Hervorhebung für *Gesamtsieger(in)* und *Beste Spielerin* pro Wettkampfgruppe.
  - Automatische Team-Wertung über die Punktesumme (und Buchholz-Summe) der Top-4-Spieler je Team.
- **JSON-Backup & Zweisprachigkeit:**
  - Manueller JSON-Export und -Import (Import unterstützt sowohl `.json`- als auch gespeicherte `.html`-Dateien) sowie automatisches JSON-Sicherheitsbackup vor einem Turnier-Reset.
  - Umschaltbare Benutzeroberfläche auf Deutsch (`DE`) und Englisch (`EN`).
  - Versionsanzeige (`v1.0.0`) im Header sowie Schema-Versionierung (`version: 1`) in gespeicherten Turnierdaten.
