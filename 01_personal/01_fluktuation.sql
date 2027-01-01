-- Fluktuation 2026: Austritte geteilt durch durchschnittlichen Personalbestand
WITH RECURSIVE kalender(tag) AS (
    SELECT '2026-01-01'
    UNION ALL
    SELECT date(tag, '+1 day') FROM kalender WHERE tag < '2026-12-31'
),
bestand AS (
    SELECT m.abteilung, COUNT(*) / 365.0 AS durchschnitt
    FROM kalender k
    JOIN mitarbeiter m ON m.eintritt <= k.tag
                      AND (m.austritt IS NULL OR m.austritt > k.tag)
    GROUP BY m.abteilung
),
austritte AS (
    SELECT abteilung, COUNT(austritt) AS anzahl
    FROM mitarbeiter
    GROUP BY abteilung
)
SELECT b.abteilung,
       ROUND(b.durchschnitt, 1) AS bestand,
       a.anzahl AS austritte,
       ROUND(100.0 * a.anzahl / b.durchschnitt, 1) AS fluktuation_prozent
FROM bestand b
JOIN austritte a ON a.abteilung = b.abteilung
ORDER BY fluktuation_prozent DESC;
