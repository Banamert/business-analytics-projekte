"""Erzeugt fiktive Lieferdaten und berechnet OTIF mit SQLite."""
import csv
import html
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGIONEN = ("Nord", "Ost", "Süd", "West")
DIENSTLEISTER = ("A", "B", "C")


def daten_erzeugen():
    rng = random.Random(2027)
    zeilen = []
    for i in range(1, 2401):
        anbieter = rng.choice(DIENSTLEISTER)
        region = rng.choice(REGIONEN)
        versand = date(2026, 1, 1) + timedelta(days=rng.randrange(365))
        zugesagt = versand + timedelta(days=3)
        risiko = {"A": .08, "B": .18, "C": .12}[anbieter] + (.10 if region == "Ost" else 0)
        verzug = rng.randint(1, 5) if rng.random() < risiko else -rng.randint(0, 2)
        geliefert_am = zugesagt + timedelta(days=verzug)
        bestellt = rng.randint(2, 45)
        geliefert = bestellt - (rng.randint(1, min(4, bestellt)) if rng.random() < .06 else 0)
        zeilen.append((i, anbieter, region, versand.isoformat(), zugesagt.isoformat(),
                       geliefert_am.isoformat(), bestellt, geliefert))
    return zeilen


SPALTEN = ["lieferung_id", "dienstleister", "region", "versanddatum", "zugesagt_am",
           "lieferdatum", "bestellt", "geliefert"]


def auswerten(zeilen):
    with sqlite3.connect(":memory:") as con:
        con.execute("""CREATE TABLE lieferungen (
            lieferung_id INTEGER PRIMARY KEY, dienstleister TEXT, region TEXT,
            versanddatum TEXT, zugesagt_am TEXT, lieferdatum TEXT,
            bestellt INTEGER, geliefert INTEGER)""")
        con.executemany("INSERT INTO lieferungen VALUES (?,?,?,?,?,?,?,?)", zeilen)
        cur = con.execute((ROOT / "otif.sql").read_text(encoding="utf-8"))
        spalten = [d[0] for d in cur.description]
        ergebnis = list(cur)
    return spalten, ergebnis


def schreiben(pfad, spalten, zeilen):
    with pfad.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(spalten)
        writer.writerows(zeilen)


def grafik(ergebnis):
    # Aggregation aus Anzahl, nicht aus ungewichteten Monatsprozenten.
    summen = {a: [0, 0] for a in DIENSTLEISTER}
    for a, _, _, n, _, _, otif, _, _ in ergebnis:
        summen[a][0] += n
        summen[a][1] += otif
    teile = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="300" viewBox="0 0 720 300">',
             '<rect width="720" height="300" fill="#ffffff"/>',
             '<g font-family="Arial,sans-serif" fill="#1e293b">',
             '<text x="32" y="36" font-size="21" font-weight="bold">OTIF nach Dienstleister</text>',
             '<text x="32" y="60" font-size="13">Anteil vollständig und pünktlich gelieferter Aufträge (fiktiv, 2026)</text>']
    for i, (a, (n, otif)) in enumerate(summen.items()):
        y = 90 + i * 58
        pct = 100 * otif / n
        teile.extend([f'<text x="32" y="{y+24}" font-size="15">{html.escape(a)}</text>',
                      f'<rect x="76" y="{y}" width="500" height="28" rx="4" fill="#e2e8f0"/>',
                      f'<rect x="76" y="{y}" width="{pct*5:.1f}" height="28" rx="4" fill="#2563eb"/>',
                      f'<text x="592" y="{y+21}" font-size="15">{pct:.1f} %</text>'])
    teile.append('<text x="32" y="284" font-size="12">0–100 % · gewichtet nach Lieferanzahl</text></g></svg>')
    return "\n".join(teile)


def main():
    zeilen = daten_erzeugen()
    spalten, ergebnis = auswerten(zeilen)
    schreiben(ROOT / "lieferungen.csv", SPALTEN, zeilen)
    schreiben(ROOT / "otif_monat_region.csv", spalten, ergebnis)
    (ROOT / "diagramm.svg").write_text(grafik(ergebnis), encoding="utf-8")
    print(f"{len(zeilen)} Lieferungen, {len(ergebnis)} Gruppen")
    for a in DIENSTLEISTER:
        r = [x for x in ergebnis if x[0] == a]
        n, otif = sum(x[3] for x in r), sum(x[6] for x in r)
        print(f"{a}: {otif}/{n} OTIF ({100*otif/n:.2f} %)")


if __name__ == "__main__":
    main()
