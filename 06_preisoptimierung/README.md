# Preisoptimierung

**Frage:** Wie stark reagieren Kunden auf den Preis, und welcher Preis bringt am meisten Gewinn?

**Vorgehen:** Log-Log-Regression über 156 Wochen mit Kontrolle für Werbung, Saison und Trend. Unsicherheit aus 1.000 Bootstrap-Stichproben.

| Produkt | Elastizität (95-%-Intervall) | Preis heute | Bester Preis (95-%-Intervall) | Gewinn |
|---|---|---|---|---|
| Kaffeemaschine | -2,51 (-2,83 bis -2,20) | 91,07 € | 79,87 € (74,28 bis 88,05) | +2,8 % |
| Toaster | -3,25 (-3,63 bis -2,95) | 45,51 € | 38,37 € (38,37 bis 39,36) | +10,4 % |
| Wasserkocher | -1,79 (-2,05 bis -1,52) | 38,80 € | 43,08 € (37,11 bis 43,62) | +0,9 % |

![Gewinnkurven](diagramm.png)

- **Werbung verfälscht:** Ohne Kontrolle wirkt die Kaffeemaschine mit -3,54 viel preisempfindlicher, weil Aktionen und niedrige Preise zusammenfallen.
- **Toaster:** Preissenkung testen. Der beste Preis liegt am Rand der beobachteten Preise, das wahre Optimum kann noch niedriger sein.
- **Wasserkocher:** Preis lassen. Der mögliche Gewinn ist klein und die Unsicherheit groß.

**Grenzen:** Reaktionen der Konkurrenz und Wechsel zwischen den Produkten sind nicht enthalten.
