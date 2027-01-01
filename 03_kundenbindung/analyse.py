"""Kohortenanalyse: Wie viele Neukunden kommen wieder?"""
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from gemeinsam import abfragen, komma, plt, speichern  # noqa: E402

MONATE = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
df = abfragen(ORDNER)["01_kohorten"]
tabelle = df[df["monate_spaeter"] > 0].pivot(index="kohorte", columns="monate_spaeter", values="aktiv_prozent")
fig, ax = plt.subplots(figsize=(9, 5))
farben = LinearSegmentedColormap.from_list("blau", ["#cce3fd", "#257de0", "#0e3d7e"])
ax.pcolormesh(tabelle.to_numpy(), cmap=farben, edgecolors="white", linewidth=2)
mitte = (tabelle.min().min() + tabelle.max().max()) / 2
for i, zeile in enumerate(tabelle.to_numpy()):
    for j, wert in enumerate(zeile):
        if wert == wert:  # leere Felder (NaN) überspringen
            ax.text(j + .5, i + .5, komma(wert, 0), ha="center", va="center",
                    color="white" if wert >= mitte else "#191919")
ax.set_xticks([x + .5 for x in range(len(tabelle.columns))], tabelle.columns)
ax.set_yticks([y + .5 for y in range(len(tabelle))], [MONATE[m - 1] for m in tabelle.index])
ax.invert_yaxis()
ax.set_xlabel("Monate nach der ersten Bestellung")
ax.set_ylabel("Monat der ersten Bestellung")
ax.spines["bottom"].set_visible(False)
speichern(fig, ax, "Anteil aktiver Kunden in % (fiktive Daten)", ORDNER)
