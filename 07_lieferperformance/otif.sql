-- OTIF = vollständig und spätestens am zugesagten Datum geliefert.
WITH basis AS (
    SELECT dienstleister, region, substr(versanddatum, 1, 7) AS monat,
           CASE WHEN lieferdatum <= zugesagt_am THEN 1 ELSE 0 END AS pünktlich,
           CASE WHEN geliefert = bestellt THEN 1 ELSE 0 END AS vollständig,
           max(0, julianday(lieferdatum) - julianday(zugesagt_am)) AS verspätung
    FROM lieferungen
)
SELECT dienstleister, region, monat, count(*) AS lieferungen,
       sum(pünktlich) AS pünktliche_lieferungen,
       sum(vollständig) AS vollständige_lieferungen,
       sum(pünktlich * vollständig) AS otif_lieferungen,
       round(100.0 * sum(pünktlich * vollständig) / count(*), 2) AS otif_prozent,
       round(avg(verspätung), 2) AS verspätung_tage
FROM basis
GROUP BY dienstleister, region, monat
ORDER BY monat, dienstleister, region;
