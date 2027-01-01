-- Wiederkauf in den drei Folgemonaten: erstes Halbjahr gegen Juli bis September
-- Spätere Neukunden fehlen, weil für sie keine drei Folgemonate vorliegen.
WITH erste AS (
    SELECT kunde_id, CAST(strftime('%m', MIN(datum)) AS INTEGER) AS kohorte
    FROM bestellungen
    GROUP BY kunde_id
),
wieder AS (
    SELECT e.kunde_id, e.kohorte,
           MAX(CASE WHEN CAST(strftime('%m', b.datum) AS INTEGER) - e.kohorte
                         BETWEEN 1 AND 3 THEN 1 ELSE 0 END) AS gekauft
    FROM erste e
    JOIN bestellungen b ON b.kunde_id = e.kunde_id
    WHERE e.kohorte <= 9
    GROUP BY e.kunde_id, e.kohorte
)
SELECT CASE WHEN kohorte <= 6 THEN 'Januar bis Juni' ELSE 'Juli bis September' END AS zeitraum,
       COUNT(*) AS neukunden,
       ROUND(100.0 * AVG(gekauft), 1) AS wiederkauf_prozent
FROM wieder
GROUP BY zeitraum
ORDER BY zeitraum;
