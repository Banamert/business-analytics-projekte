"""A/B-Test: Verkauft die neue Seite B wirklich besser als A?"""
from math import sqrt
from statistics import NormalDist
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
from gemeinsam import BLAU, abfragen, komma, plt, speichern  # noqa: E402

df = abfragen(ORDNER)["01_ergebnis"].set_index("variante")
n, k = df["besucher"], df["kaeufe"]
quote = k / n
differenz = quote["B"] - quote["A"]

# Zweiseitiger Zwei-Stichproben-z-Test für Anteile
gesamt = k.sum() / n.sum()
z = differenz / sqrt(gesamt * (1 - gesamt) * (1 / n["A"] + 1 / n["B"]))
p_wert = 2 * (1 - NormalDist().cdf(abs(z)))
fehler = sqrt(sum(quote[v] * (1 - quote[v]) / n[v] for v in "AB"))
unten, oben = differenz - 1.96 * fehler, differenz + 1.96 * fehler
print(f"\nDifferenz: {differenz * 100:.2f} Prozentpunkte, 95-%-Intervall {unten * 100:.2f} bis {oben * 100:.2f}")
print(f"z = {z:.2f}, p {'< 0.0001' if p_wert < 0.0001 else f'= {p_wert:.4f}'}")

fig, ax = plt.subplots(figsize=(8, 2.4))
for i, v in enumerate("BA"):
    breite = 1.96 * sqrt(quote[v] * (1 - quote[v]) / n[v]) * 100
    ax.errorbar(quote[v] * 100, i, xerr=breite, fmt="o", color=BLAU, markersize=9, linewidth=2, capsize=5)
    ax.text(quote[v] * 100, i + .2, komma(quote[v] * 100, 2) + " %", ha="center")
ax.set_yticks([0, 1], ["Variante B (neu)", "Variante A (alt)"])
ax.set_ylim(-.5, 1.6)
ax.xaxis.set_major_formatter(lambda x, _: komma(x) + " %")
speichern(fig, ax, "Kaufquote mit 95-%-Konfidenzintervall (fiktive Daten)", ORDNER)
