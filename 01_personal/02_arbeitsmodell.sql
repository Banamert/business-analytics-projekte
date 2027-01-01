-- Anteil der Beschäftigten vom 1. Januar, die 2026 gegangen sind, nach Arbeitsmodell
SELECT arbeitsmodell,
       COUNT(*) AS am_1_januar,
       COUNT(austritt) AS davon_ausgetreten,
       ROUND(100.0 * COUNT(austritt) / COUNT(*), 1) AS anteil_prozent
FROM mitarbeiter
WHERE eintritt < '2026-01-01'
GROUP BY arbeitsmodell
ORDER BY anteil_prozent DESC;
