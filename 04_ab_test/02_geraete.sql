-- Kaufquote pro Variante und Gerät
SELECT geraet, variante, COUNT(*) AS besucher,
       ROUND(100.0 * AVG(gekauft), 2) AS kaufquote_prozent
FROM besucher
GROUP BY geraet, variante
ORDER BY geraet, variante;
