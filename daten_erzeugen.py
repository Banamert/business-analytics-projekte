"""Erzeugt fiktive Daten für alle vier Projekte. Kein Bezug zu echten Personen oder Firmen."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
ENDE = date(2026, 12, 31)


def personal(rng):
    # Abteilung: (Stellen, Kündigungswahrscheinlichkeit pro Jahr)
    abteilungen = {"Vertrieb": (90, .20), "IT": (70, .12), "Produktion": (140, .09),
                   "Verwaltung": (50, .06), "Kundenservice": (60, .27)}
    zeilen = []
    for abteilung, (stellen, quote) in abteilungen.items():
        for _ in range(stellen):
            eintritt = date(2026, 1, 1) - timedelta(days=int(rng.expovariate(1 / 1500)) + 1)
            while eintritt <= ENDE:
                modell = rng.choices(["Büro", "Hybrid"], [55, 45])[0]
                risiko = quote * (.75 if modell == "Hybrid" else 1.2)
                start = max(eintritt, date(2026, 1, 1))
                austritt = start + timedelta(days=int(rng.expovariate(risiko / 365)) + 1)
                zeilen.append([abteilung, modell, eintritt, austritt if austritt <= ENDE else None])
                eintritt = austritt + timedelta(days=rng.randint(20, 90))  # Nachbesetzung
    df = pd.DataFrame(zeilen, columns=["abteilung", "arbeitsmodell", "eintritt", "austritt"])
    df.insert(0, "mitarbeiter_id", [f"M{i:04d}" for i in range(1, len(df) + 1)])
    df.to_csv(ROOT / "01_personal/mitarbeiter.csv", index=False)


def marketing(rng):
    # Kanal: (Tagesbudget, Kosten pro Klick, Klick zu Lead, Lead zu Kunde, Umsatz pro Kunde)
    kanaele = {"Suchmaschine": (320, 1.60, .070, .16, 420), "Social Media": (260, .70, .022, .09, 310),
               "Newsletter": (45, .25, .030, .15, 290), "Display": (150, .55, .009, .07, 300),
               "Fachmesse": (210, 6.50, .300, .20, 680)}
    zeilen, tag = [], date(2026, 1, 1)
    while tag <= ENDE:
        for kanal, (budget, cpc, zu_lead, zu_kunde, wert) in kanaele.items():
            kosten = round(budget * rng.uniform(.7, 1.3), 2)
            klicks = round(kosten / (cpc * rng.uniform(.85, 1.15)))
            leads = sum(rng.random() < zu_lead for _ in range(klicks))
            kunden = sum(rng.random() < zu_kunde for _ in range(leads))
            umsatz = round(sum(wert * rng.uniform(.5, 1.5) for _ in range(kunden)), 2)
            zeilen.append([tag, kanal, kosten, klicks, leads, kunden, umsatz])
        tag += timedelta(days=1)
    pd.DataFrame(zeilen, columns=["datum", "kanal", "kosten", "klicks", "leads", "kunden", "umsatz"]
                 ).to_csv(ROOT / "02_marketing/kampagnen.csv", index=False)


def kundenbindung(rng):
    zeilen, nr = [], 0
    for monat in range(1, 13):
        for _ in range(rng.randint(140, 220)):
            nr += 1
            treue = rng.betavariate(1.3, 3.2) * (1.25 if monat >= 7 else 1)  # ab Juli Treueprogramm
            zeilen.append([f"K{nr:04d}", date(2026, monat, rng.randint(1, 28)), round(rng.uniform(20, 140), 2)])
            for spaeter in range(monat + 1, 13):
                if rng.random() < treue:
                    zeilen.append([f"K{nr:04d}", date(2026, spaeter, rng.randint(1, 28)),
                                   round(rng.uniform(20, 140), 2)])
    df = pd.DataFrame(zeilen, columns=["kunde_id", "datum", "betrag"]).sort_values(["datum", "kunde_id"])
    df.insert(0, "bestell_id", range(1, len(df) + 1))
    df.to_csv(ROOT / "03_kundenbindung/bestellungen.csv", index=False)


def ab_test(rng):
    zeilen = []
    for i in range(1, 12001):
        variante, geraet = rng.choice("AB"), rng.choices(["Mobil", "Desktop"], [65, 35])[0]
        quote = {"Mobil": .032, "Desktop": .052}[geraet] + (.009 if variante == "B" else 0)
        zeilen.append([i, variante, geraet, int(rng.random() < quote)])
    pd.DataFrame(zeilen, columns=["besucher_id", "variante", "geraet", "gekauft"]
                 ).to_csv(ROOT / "04_ab_test/besucher.csv", index=False)


if __name__ == "__main__":
    for nummer, erzeugen in enumerate((personal, marketing, kundenbindung, ab_test), 1):
        erzeugen(random.Random(nummer))  # fester Startwert: immer dieselben Daten
