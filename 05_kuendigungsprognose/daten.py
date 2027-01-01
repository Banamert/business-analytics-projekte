"""Erzeugt fiktive Vertragsdaten eines erfundenen Software-Anbieters."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(5)
n = 8000
df = pd.DataFrame({
    "kunde_id": np.arange(1, n + 1),
    "laufzeit_monate": np.minimum(rng.exponential(22, n).astype(int) + 1, 84),
    "vertrag": rng.choice(["monatlich", "jährlich"], n, p=[.58, .42]),
    "branche": rng.choice(["Handel", "Industrie", "Beratung", "Bildung"], n),
    "monatsbeitrag": rng.choice([29, 59, 99, 149], n, p=[.35, .35, .2, .1]),
    "nutzung_stunden": rng.gamma(2.2, 9, n).round(1),
    "tickets_90_tage": rng.poisson(1.3, n),
    "tage_seit_login": np.minimum(rng.exponential(9, n).astype(int), 90),
})
# Wahre Zusammenhänge, die das Modell wiederfinden soll
z = (-1.75 + 1.1 * (df["vertrag"] == "monatlich") - .035 * df["laufzeit_monate"]
     - .035 * df["nutzung_stunden"] + .28 * df["tickets_90_tage"] + .045 * df["tage_seit_login"]
     + .9 * ((df["tickets_90_tage"] >= 3) & (df["monatsbeitrag"] >= 99)))
df["gekuendigt"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
df.loc[rng.random(n) < .04, "nutzung_stunden"] = np.nan  # fehlende Werte wie in echten Daten
df.to_csv(Path(__file__).resolve().parent / "kunden.csv", index=False)
