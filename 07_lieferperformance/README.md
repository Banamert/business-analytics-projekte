# Lieferperformance (OTIF)

Wie zuverlässig liefert ein fiktiver Händler seine Bestellungen? Dieses Projekt untersucht pünktliche und vollständige Lieferungen nach Dienstleister, Region und Versandmonat.

> Alle 2.400 Lieferungen für das Jahr 2026 sind synthetisch und mit festem Zufallsstartwert erzeugt. Die Ergebnisse sind keine Aussagen über echte Unternehmen.

## Ergebnisse

**80,6 %** der Lieferungen erfüllen beide Kriterien (1.935 von 2.400).

![OTIF nach Dienstleister](diagramm.svg)

| Dienstleister | Versandaufträge | OTIF |
|---|---:|---:|
| A | 788 | 82,61 % |
| B | 832 | 77,40 % |
| C | 780 | 82,05 % |

Ost erreicht 71,36 %, West 85,17 %. In der Simulation sind höhere Verspätungswahrscheinlichkeiten bei B und in Ost als Annahme eingebaut; die Ergebnisse zeigen den Analyseprozess, keine kausale Erkenntnis über reale Dienstleister.

## Definitionen und Methoden

- **On time:** tatsächliches Lieferdatum ≤ zugesagtes Lieferdatum.
- **In full:** gelieferte Menge = bestellte Menge.
- **OTIF:** Anzahl der Lieferungen, die beides erfüllen, geteilt durch alle Lieferungen.
- **Verspätung:** positive Abweichung vom zugesagten Datum, sonst null.
- SQL (SQLite) berechnet die Kennzahlen nach Monat, Dienstleister und Region. Übergreifende Quoten werden aus den absoluten Anzahlen gewichtet, nicht aus gemittelten Prozentwerten.
- Alle Lieferungen sind abgeschlossen; Stornierungen oder offene Lieferungen sind nicht modelliert. Die Gruppierung nutzt den Versandmonat.

## Reproduzieren

Python 3 genügt; keine Drittanbieterbibliotheken.

```bash
cd 07_lieferperformance
python analyse.py
python -m unittest -v
```

Der erste Befehl erzeugt die synthetischen Rohdaten `lieferungen.csv`, die aggregierten Ergebnisse `otif_monat_region.csv` und das Diagramm. Die drei Tests prüfen reproduzierbare Daten, OTIF-Grenzfälle und die Aggregation.

## Nächster Geschäftsschritt

Die größten Abweichungen zuerst nach Region und Dienstleister untersuchen. Für eine reale Entscheidung zusätzlich Sendungsart, zugesagte Laufzeit, Volumen, saisonale Effekte und tatsächliche Verspätungsgründe prüfen.
