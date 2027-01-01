"""Sagt Kündigungen vorher und bestimmt, welche Kunden ein Angebot bekommen sollten."""
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.compose import ColumnTransformer  # noqa: E402
from sklearn.ensemble import RandomForestClassifier  # noqa: E402
from sklearn.impute import SimpleImputer  # noqa: E402
from sklearn.inspection import permutation_importance  # noqa: E402
from sklearn.linear_model import LogisticRegression  # noqa: E402
from sklearn.metrics import brier_score_loss, roc_auc_score  # noqa: E402
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split  # noqa: E402
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.preprocessing import OneHotEncoder, StandardScaler  # noqa: E402

from gemeinsam import BLAU, GITTER, GRAU, plt, speichern  # noqa: E402

# Annahmen: Kosten des Angebots, Erfolgsquote bei Kündigungswilligen, Wert eines gehaltenen Kunden
KOSTEN, ERFOLG, WERT = 40, .30, 600
SCHWELLE = KOSTEN / (ERFOLG * WERT)  # ab hier lohnt sich das Angebot rechnerisch

df = pd.read_csv(ORDNER / "kunden.csv")
X, y = df.drop(columns=["kunde_id", "gekuendigt"]), df["gekuendigt"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, stratify=y, random_state=1)
texte = ["vertrag", "branche"]
zahlen = [s for s in X if s not in texte]


def vorbereitung():
    return ColumnTransformer([
        ("zahlen", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), zahlen),
        ("texte", OneHotEncoder(handle_unknown="ignore"), texte)])


modelle = {
    "Logistische Regression": make_pipeline(vorbereitung(), LogisticRegression(max_iter=1000)),
    "Random Forest": make_pipeline(vorbereitung(), RandomForestClassifier(
        n_estimators=300, min_samples_leaf=15, random_state=1, n_jobs=-1)),
}
# Modellwahl nur mit Trainingsdaten, der Testdatensatz bleibt unberührt
falten = StratifiedKFold(5, shuffle=True, random_state=1)
werte = {n: cross_val_score(m, X_train, y_train, cv=falten, scoring="roc_auc") for n, m in modelle.items()}
for name, w in werte.items():
    print(f"{name}: AUC in der Kreuzvalidierung {w.mean():.3f} (Streuung {w.std():.3f})")
bestes = max(werte, key=lambda n: werte[n].mean())
modell = modelle[bestes].fit(X_train, y_train)
p = modell.predict_proba(X_test)[:, 1]
print(f"\nGewählt: {bestes}\nTest: AUC {roc_auc_score(y_test, p):.3f}, Brier-Score {brier_score_loss(y_test, p):.3f}, "
      f"Kündigungsquote {y_test.mean():.1%}, vorhergesagt {p.mean():.1%}")


def nutzen(auswahl):
    """Erwarteter Nutzen, wenn die ausgewählten Testkunden ein Angebot bekommen."""
    return y_test[auswahl].sum() * ERFOLG * WERT - auswahl.sum() * KOSTEN


print(f"\nSchwelle {SCHWELLE:.1%}")
for name, auswahl in [("Alle anschreiben", p >= 0), ("Nach Modell", p >= SCHWELLE)]:
    print(f"{name}: {auswahl.sum()} Kunden, Nutzen {nutzen(auswahl):,.0f} Euro")
auswahl = p >= SCHWELLE
print(f"Trefferquote {y_test[auswahl].mean():.1%}, erkannte Kündigungen {y_test[auswahl].sum() / y_test.sum():.1%}")

wichtig = permutation_importance(modell, X_test, y_test, scoring="roc_auc", n_repeats=10, random_state=1)
print("\nAUC-Verlust ohne das Merkmal")
print(pd.Series(wichtig.importances_mean, X.columns).sort_values(ascending=False).round(3).to_string())

stufen = np.linspace(0, .8, 81)
fig, ax = plt.subplots(figsize=(8.5, 3.8))
ax.plot(stufen * 100, [nutzen(p >= s) / 1000 for s in stufen], color=BLAU, linewidth=2)
ax.axvline(SCHWELLE * 100, color=GRAU, linewidth=1, linestyle="--")
ax.axhline(0, color=GRAU, linewidth=1)
ax.annotate("Rechnerische\nSchwelle", (SCHWELLE * 100, ax.get_ylim()[0]), xytext=(6, 8), textcoords="offset points")
ax.grid(axis="y", color=GITTER)
ax.set_xlabel("Angebot ab vorhergesagter Kündigungswahrscheinlichkeit in %")
ax.set_ylabel("Nutzen in Tausend Euro")
speichern(fig, ax, "Nutzen der Kampagne im Testdatensatz (fiktive Daten)", ORDNER)
