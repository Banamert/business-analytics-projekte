"""Schätzt Preiselastizitäten per Regression und leitet gewinnmaximale Preise ab."""
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from gemeinsam import BLAU, GITTER, GRAU, komma, plt  # noqa: E402

rng = np.random.default_rng(1)


def regression(d, kontrolle=True):
    """Log-Log-Regression. Der Koeffizient des Preises ist die Elastizität."""
    spalten = [np.ones(len(d)), np.log(d["preis"])]
    if kontrolle:
        w = 2 * np.pi * d["woche"] / 52
        spalten += [d["werbeaktion"], np.sin(w), np.cos(w), d["woche"]]
    return np.linalg.lstsq(np.column_stack(spalten), np.log(d["menge"]), rcond=None)[0]


def optimum(e, kosten, unten, oben):
    """Gewinnmaximaler Preis bei konstanter Elastizität, begrenzt auf beobachtete Preise."""
    return float(np.clip(kosten * e / (e + 1), unten, oben)) if e < -1 else oben


df = pd.read_csv(ORDNER / "verkaeufe.csv")
fig, achsen = plt.subplots(1, 3, figsize=(11, 3.6))
zeilen = []
for ax, (name, d) in zip(achsen, df.groupby("produkt")):
    kosten, unten, oben = d["stueckkosten"].iloc[0], d["preis"].min(), d["preis"].max()
    e, naiv = regression(d)[1], regression(d, kontrolle=False)[1]
    # Bootstrap: Wochen zufällig mit Zurücklegen ziehen
    proben = [regression(d.sample(len(d), replace=True, random_state=rng.integers(1e9)))[1] for _ in range(1000)]
    preise = [optimum(x, kosten, unten, oben) for x in proben]
    heute = d.loc[d["werbeaktion"] == 0, "preis"].median()
    beste = optimum(e, kosten, unten, oben)

    def gewinn(preis):  # im Verhältnis zum heutigen Preis, heute = 100
        return 100 * (preis - kosten) / (heute - kosten) * (preis / heute) ** e

    zeilen.append([name, naiv, e, *np.percentile(proben, [2.5, 97.5]), heute, beste,
                   *np.percentile(preise, [2.5, 97.5]), gewinn(beste) - 100])
    x = np.linspace(unten, oben, 100)
    ax.plot(x, gewinn(x), color=BLAU, linewidth=2)
    ax.axvline(heute, color=GRAU, linewidth=1, linestyle="--")
    ax.plot(beste, gewinn(beste), "o", color=BLAU, markersize=9, markeredgecolor="white")
    ax.annotate(f"{komma(beste, 0)} €", (beste, gewinn(beste)), xytext=(0, 9), textcoords="offset points", ha="center")
    ax.set_ylim(40, 125)
    ax.set_title(name, loc="left")
    ax.set_xlabel("Preis in Euro")
    ax.grid(axis="y", color=GITTER)
fig.suptitle("Gewinn im Vergleich zu heute = 100, gestrichelt: heutiger Preis (fiktive Daten)",
             x=.06, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(ORDNER / "diagramm.png", dpi=150, facecolor="white", bbox_inches="tight")
erg = pd.DataFrame(zeilen, columns=["produkt", "elastizitaet_naiv", "elastizitaet", "e_unten", "e_oben", "preis_heute",
                                    "preis_optimal", "p_unten", "p_oben", "gewinn_plus_prozent"]).round(2)
erg.to_csv(ORDNER / "ergebnis.csv", index=False)
print(erg.to_string(index=False))
