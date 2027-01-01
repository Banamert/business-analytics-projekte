# Kündigungsprognose mit maschinellem Lernen

**Frage:** Welche Kunden sollten ein Bleibe-Angebot bekommen, damit sich die Kampagne lohnt?

**Vorgehen:** 8.000 Kunden, davon 25 % als Testdaten zurückgelegt. Zwei Modelle in fünffacher Kreuzvalidierung verglichen. Fehlende Werte werden innerhalb der Pipeline ersetzt, damit keine Testdaten ins Training gelangen.

| Modell | AUC in der Kreuzvalidierung |
|---|---|
| Logistische Regression | 0,746 |
| Random Forest | 0,734 |

- Das einfachere Modell gewinnt und erreicht auf den Testdaten eine AUC von 0,777.
- Am wichtigsten sind Laufzeit, Vertragsart und Nutzung.
- Ein Angebot kostet 40 € und hält 30 % der Kündigungswilligen, die je 600 € wert sind. Es lohnt sich damit ab einer Wahrscheinlichkeit von 22,2 %.
- Alle 2.000 Testkunden anzuschreiben brächte 11.600 € Verlust. Die Auswahl nach Modell (674 Kunden) bringt 17.140 € Nutzen.

![Nutzen](diagramm.png)

**Grenzen:** Kosten, Erfolgsquote und Kundenwert sind Annahmen und entscheiden über das Ergebnis. Ob das Angebot wirklich wirkt, müsste ein A/B-Test zeigen.
