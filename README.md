# Business-Analytics-Projekte

Sieben Analysen aus Personal, Marketing, Vertrieb, Preisgestaltung und Logistik mit SQL und Python. Von einfach bis anspruchsvoll.

> **Alle Daten sind frei erfunden** und mit den Skripten in diesem Projekt simuliert.

| Nr. | Projekt | Frage | Methoden |
|---|---|---|---|
| 1 | [Personal](01_personal) | Wo kündigen die meisten? | Rekursive CTE, Fluktuationsquote |
| 2 | [Marketing](02_marketing) | Welcher Kanal lohnt sich? | ROAS, Kosten pro Kunde, LAG |
| 3 | [Kundenbindung](03_kundenbindung) | Wie viele Neukunden kommen wieder? | Kohortenanalyse, Heatmap |
| 4 | [A/B-Test](04_ab_test) | Ist die neue Seite wirklich besser? | z-Test, Konfidenzintervall |
| 5 | [Kündigungsprognose](05_kuendigungsprognose) | Wem lohnt sich ein Angebot? | Maschinelles Lernen, Kreuzvalidierung, Nutzenrechnung |
| 6 | [Preisoptimierung](06_preisoptimierung) | Welcher Preis bringt am meisten Gewinn? | Regression, Elastizität, Bootstrap |
| 7 | [Lieferperformance](07_lieferperformance) | Wie zuverlässig wird geliefert? | OTIF-Kennzahl, gewichtete Quoten, Unit-Tests |

Die Projekte 1 bis 4 und 7 nutzen SQL (SQLite) und Python, die Projekte 5 und 6 nur Python. Jeder Ordner enthält Daten, Code und Ergebnisse.

## Ausgewählte Ergebnisse (simulierte Beispiele)

- **Marketing:** In der Simulation hat die Fachmesse den höchsten ROAS (6,26), der Newsletter die niedrigsten Kosten pro Kunde (62,46 €).
- **A/B-Test:** Variante B erreicht 4,97 % Kaufquote statt 3,06 %; die Differenz beträgt 1,91 Prozentpunkte (95-%-Intervall: 1,21 bis 2,61).
- **Kündigungsprognose:** Die logistische Regression erreicht auf den synthetischen Testdaten eine AUC von 0,777. Das Modell dient der Methodendemonstration, nicht der Prognose realer Kunden.
- **Lieferperformance:** 80,6 % der Lieferungen kommen pünktlich und vollständig an. Am schwächsten ist die Region Ost mit 71,4 %.

## Alle Projekte ausführen

```bash
pip install -r requirements.txt
python daten_erzeugen.py
python 01_personal/analyse.py
python 02_marketing/analyse.py
python 03_kundenbindung/analyse.py
python 04_ab_test/analyse.py
python 05_kuendigungsprognose/daten.py
python 05_kuendigungsprognose/modell.py
python 06_preisoptimierung/daten.py
python 06_preisoptimierung/analyse.py
python 07_lieferperformance/analyse.py
python -m unittest discover -s tests -v
python -m unittest discover -s 07_lieferperformance -v
```

Die fünf Testgruppen prüfen Daten-IDs, acht SQL-Abfragen, A/B-Testergebnisse, Preisoptimierungs-Ausgabe und sechs PNG-Diagramme. Drei weitere Tests prüfen die Lieferperformance. Das sind keine Validierungen für reale Geschäftsentscheidungen.
