#!/usr/bin/env python3
"""Download the latest DSB DWZ CSV archive and compile it into a compact JSON
player database for Brettwerk (swiss.html).

Usage:
    python3 scripts/update-dsb-db.py                     # All of Germany (LV-0) -> dsb-players.json
    python3 scripts/update-dsb-db.py --lv 6              # Only NRW (LV-6)
    python3 scripts/update-dsb-db.py --club "Bottrop"    # Filter by club name substring
    python3 scripts/update-dsb-db.py --active-only       # Only active members (Status == A)
    python3 scripts/update-dsb-db.py -o players.json     # Custom output path
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

DSB_URL_TEMPLATE = (
    "https://www.schachbund.de/download-dwz-daten.html"
    "?file=files/wertungsportal/downloads/export/csv/LV-{lv}-csv.zip"
)


def parse_int(value: str | None) -> int | None:
    if not value:
        return None
    s = value.strip()
    if not s or not s.isdigit():
        return None
    n = int(s)
    return n if n > 0 else None


def decode_dsb_csv(raw: bytes) -> str:
    # DSB CSV exports use Windows-1252 / Latin-1; try UTF-8 first just in case.
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1", errors="replace")


def download_zip(lv: str) -> bytes:
    url = DSB_URL_TEMPLATE.format(lv=lv)
    print(f"Downloading {url} ...", file=sys.stderr)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Brettwerk-DSB-Updater/1.0 (+https://www.schachbund.de)"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    if not data.startswith(b"PK"):
        raise RuntimeError(
            f"Downloaded content from {url} is not a ZIP archive "
            f"(received {len(data)} bytes). Check --lv value or DSB download page."
        )
    return data


def compile_dsb_zip(
    zip_bytes: bytes,
    lv: str,
    active_only: bool = False,
    club_filter: str | None = None,
) -> dict:
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        vereine_text = decode_dsb_csv(zf.read("vereine.csv"))
        spieler_text = decode_dsb_csv(zf.read("spieler.csv"))

    all_clubs: dict[str, str] = {}
    for row in csv.DictReader(io.StringIO(vereine_text)):
        zps = (row.get("ZPS-Nummer") or "").strip()
        name = (row.get("Vereinsname") or "").strip()
        if zps and name:
            all_clubs[zps] = name

    club_filter_lc = club_filter.strip().lower() if club_filter else None
    used_clubs: dict[str, str] = {}
    players: list[dict] = []

    for row in csv.DictReader(io.StringIO(spieler_text)):
        status = (row.get("Status") or "").strip().upper()
        if active_only and status != "A":
            continue

        zps = (row.get("ZPS") or "").strip()
        club_name = all_clubs.get(zps, "")
        if club_filter_lc and club_filter_lc not in club_name.lower() and club_filter_lc not in zps.lower():
            continue

        vorname = (row.get("Vorname") or "").strip()
        nachname = (row.get("Nachname") or "").strip()
        if vorname or nachname:
            full_name = f"{vorname} {nachname}".strip()
        else:
            raw_name = (row.get("Name,Vorname") or "").strip()
            if "," in raw_name:
                last, first = [p.strip() for p in raw_name.split(",", 1)]
                full_name = f"{first} {last}".strip()
            else:
                full_name = raw_name

        if not full_name:
            continue

        raw_gender = (row.get("Geschlecht") or "").strip().lower()
        if raw_gender in ("w", "f"):
            gender = "w"
        elif raw_gender in ("m", "d"):
            gender = raw_gender
        else:
            gender = None

        dwz = parse_int(row.get("DWZ"))
        elo = parse_int(row.get("FIDE-Elozahl"))
        birth_year = parse_int(row.get("Geburtsjahr"))
        title = (row.get("FIDE-Titel") or "").strip() or None

        entry: dict = {"n": full_name}
        if gender:
            entry["g"] = gender
        if dwz is not None:
            entry["r"] = dwz
        if elo is not None:
            entry["e"] = elo
        if birth_year is not None:
            entry["y"] = birth_year
        if zps:
            entry["c"] = zps
            if club_name:
                used_clubs[zps] = club_name
        if title:
            entry["t"] = title

        players.append(entry)

    # Sort by highest rating descending, then alphabetically by name
    players.sort(key=lambda p: (-(p.get("r") or p.get("e") or 0), p["n"].lower()))

    return {
        "schema": "brettwerk-player-db-v1",
        "source": f"DSB DWZ (LV-{lv})",
        "updatedAt": dt.date.today().isoformat(),
        "count": len(players),
        "clubs": used_clubs,
        "players": players,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download the latest DSB DWZ database and compile it into JSON for Brettwerk."
    )
    parser.add_argument(
        "--lv",
        default="0",
        help="DSB Landesverband code (default: 0 = all of Germany; e.g. 6 = NRW).",
    )
    parser.add_argument(
        "--active-only",
        action="store_true",
        help="Include only active players (Status == A).",
    )
    parser.add_argument(
        "--club",
        default=None,
        help="Optional substring filter on club name or ZPS (e.g. 'Bottrop').",
    )
    parser.add_argument(
        "--zip",
        dest="zip_path",
        default=None,
        help="Use a local DSB CSV ZIP file instead of downloading.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=str(Path(__file__).resolve().parent.parent / "dsb-players.json"),
        help="Output JSON file path (default: ./dsb-players.json).",
    )
    args = parser.parse_args()

    lv = args.lv.strip().upper()
    if args.zip_path:
        zip_bytes = Path(args.zip_path).read_bytes()
    else:
        zip_bytes = download_zip(lv)

    db = compile_dsb_zip(
        zip_bytes=zip_bytes,
        lv=lv,
        active_only=args.active_only,
        club_filter=args.club,
    )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(db, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    size_mb = out_path.stat().st_size / (1024 * 1024)
    print(
        f"Wrote {db['count']} players ({len(db['clubs'])} clubs) to {out_path} ({size_mb:.2f} MB)",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
