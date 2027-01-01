"""Erzeugt fiktive Wochenverkäufe für drei Produkte über drei Jahre."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(6)
# Produkt: (Normalpreis, Stückkosten, wahre Preiselastizität, Grundabsatz)
PRODUKTE = {"Kaffeemaschine": (89, 48, -2.6, 130), "Wasserkocher": (39, 19, -1.8, 260), "Toaster": (45, 26, -3.4, 190)}
zeilen = []
for name, (preis0, kosten, elastizitaet, basis) in PRODUKTE.items():
    for woche in range(156):
        aktion = int(rng.random() < .22)
        preis = round(preis0 * rng.uniform(.9, 1.12) * (rng.uniform(.82, .95) if aktion else 1), 2)
        saison = .18 * np.cos(2 * np.pi * (woche % 52 - 49) / 52)
        menge = basis * np.exp(elastizitaet * np.log(preis / preis0) + .35 * aktion + saison
                               + .001 * woche + rng.normal(0, .13))
        zeilen.append([name, woche + 1, preis, aktion, kosten, int(round(menge))])
pd.DataFrame(zeilen, columns=["produkt", "woche", "preis", "werbeaktion", "stueckkosten", "menge"]
             ).to_csv(Path(__file__).resolve().parent / "verkaeufe.csv", index=False)
