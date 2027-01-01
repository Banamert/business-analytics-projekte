-- Entwicklung pro Quartal mit Veränderung zum Vorquartal
WITH quartale AS (
    SELECT (CAST(strftime('%m', datum) AS INTEGER) + 2) / 3 AS quartal,
           SUM(umsatz) AS umsatz, SUM(umsatz) / SUM(kosten) AS roas
    FROM kampagnen
    GROUP BY quartal
)
SELECT quartal, ROUND(umsatz) AS umsatz, ROUND(roas, 2) AS roas,
       ROUND(100.0 * (umsatz / LAG(umsatz) OVER (ORDER BY quartal) - 1), 1) AS veraenderung_prozent
FROM quartale
ORDER BY quartal;
