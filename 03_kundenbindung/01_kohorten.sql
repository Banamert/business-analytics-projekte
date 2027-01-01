-- Anteil der Neukunden eines Monats, die n Monate später wieder bestellt haben
WITH erste AS (
    SELECT kunde_id, CAST(strftime('%m', MIN(datum)) AS INTEGER) AS kohorte
    FROM bestellungen
    GROUP BY kunde_id
),
groesse AS (
    SELECT kohorte, COUNT(*) AS kunden FROM erste GROUP BY kohorte
),
aktiv AS (
    SELECT DISTINCT e.kohorte, b.kunde_id,
           CAST(strftime('%m', b.datum) AS INTEGER) - e.kohorte AS monate_spaeter
    FROM bestellungen b
    JOIN erste e ON e.kunde_id = b.kunde_id
)
SELECT a.kohorte, g.kunden, a.monate_spaeter,
       ROUND(100.0 * COUNT(*) / g.kunden, 1) AS aktiv_prozent
FROM aktiv a
JOIN groesse g ON g.kohorte = a.kohorte
GROUP BY a.kohorte, g.kunden, a.monate_spaeter
ORDER BY a.kohorte, a.monate_spaeter;
