"""Hilfsfunktionen für alle Projekte: Daten laden, SQL ausführen, Diagramme speichern."""
import sqlite3

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BLAU, GRAU, GITTER = "#257de0", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": GITTER, "xtick.color": GRAU, "ytick.color": GRAU,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True,
})


def komma(wert, stellen=1):
    return f"{wert:.{stellen}f}".replace(".", ",")


def abfragen(ordner):
    """Lädt alle CSV-Dateien des Projekts in SQLite und führt alle SQL-Dateien aus."""
    con = sqlite3.connect(":memory:")
    for datei in ordner.glob("*.csv"):
        pd.read_csv(datei).to_sql(datei.stem, con, index=False)
    ergebnisse = {}
    for datei in sorted(ordner.glob("*.sql")):
        ergebnisse[datei.stem] = pd.read_sql(datei.read_text(encoding="utf-8"), con)
        print(f"\n{datei.name}\n{ergebnisse[datei.stem].to_string(index=False)}")
    return ergebnisse


def balken(ordner, namen, werte, titel, einheit, stellen=1):
    """Waagerechte Balken mit Werten, größter Wert oben."""
    fig, ax = plt.subplots(figsize=(8, 0.5 * len(namen) + 1))
    ax.barh(list(namen)[::-1], list(werte)[::-1], color=BLAU, height=0.6)
    for i, wert in enumerate(list(werte)[::-1]):
        ax.text(wert + max(werte) * 0.01, i, komma(wert, stellen) + einheit, va="center")
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    speichern(fig, ax, titel, ordner)


def speichern(fig, ax, titel, ordner):
    ax.set_title(titel, loc="left", fontsize=12, fontweight="bold", pad=12)
    fig.savefig(ordner / "diagramm.png", dpi=150, facecolor="white", bbox_inches="tight")
    plt.close(fig)
