# Business-Analytics-Projekte

Sechs Analysen aus Personal, Marketing, Vertrieb und Preisgestaltung mit SQL und Python. Von einfach bis anspruchsvoll.

> **Alle Daten sind frei erfunden** und mit den Skripten in diesem Projekt simuliert.

| Nr. | Projekt | Frage | Methoden |
|---|---|---|---|
| 1 | [Personal](01_personal) | Wo kündigen die meisten? | Rekursive CTE, Fluktuationsquote |
| 2 | [Marketing](02_marketing) | Welcher Kanal lohnt sich? | ROAS, Kosten pro Kunde, LAG |
| 3 | [Kundenbindung](03_kundenbindung) | Wie viele Neukunden kommen wieder? | Kohortenanalyse, Heatmap |
| 4 | [A/B-Test](04_ab_test) | Ist die neue Seite wirklich besser? | z-Test, Konfidenzintervall |
| 5 | [Kündigungsprognose](05_kuendigungsprognose) | Wem lohnt sich ein Angebot? | Maschinelles Lernen, Kreuzvalidierung, Nutzenrechnung |
| 6 | [Preisoptimierung](06_preisoptimierung) | Welcher Preis bringt am meisten Gewinn? | Regression, Elastizität, Bootstrap |

Die Projekte 1 bis 4 nutzen SQL (SQLite) und Python, die Projekte 5 und 6 nur Python. Jeder Ordner enthält Daten, Code und Ergebnisse.

## Ausführen

```bash
pip install -r requirements.txt
python daten_erzeugen.py
python 01_personal/analyse.py

python 05_kuendigungsprognose/daten.py
python 05_kuendigungsprognose/modell.py
```
