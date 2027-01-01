# Business-Analytics-Projekte

Vier Analysen aus Personal, Marketing, Onlinehandel und Produkttests mit SQL und Python. Von einfach bis anspruchsvoll.

> **Alle Daten sind frei erfunden** und mit `daten_erzeugen.py` simuliert.

| Nr. | Projekt | Frage | Methoden |
|---|---|---|---|
| 1 | [Personal](01_personal) | Wo kündigen die meisten? | Rekursive CTE, Fluktuationsquote |
| 2 | [Marketing](02_marketing) | Welcher Kanal lohnt sich? | ROAS, Kosten pro Kunde, LAG |
| 3 | [Kundenbindung](03_kundenbindung) | Wie viele Neukunden kommen wieder? | Kohortenanalyse, Heatmap |
| 4 | [A/B-Test](04_ab_test) | Ist die neue Seite wirklich besser? | z-Test, Konfidenzintervall |

Jeder Ordner enthält Daten (CSV), SQL-Abfragen (SQLite), ein Python-Skript und die Ergebnisse.

## Ausführen

```bash
pip install -r requirements.txt
python daten_erzeugen.py
python 01_personal/analyse.py
```
