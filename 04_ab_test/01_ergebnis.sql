-- Kaufquote pro Variante
SELECT variante, COUNT(*) AS besucher, SUM(gekauft) AS kaeufe,
       ROUND(100.0 * AVG(gekauft), 2) AS kaufquote_prozent
FROM besucher
GROUP BY variante
ORDER BY variante;
