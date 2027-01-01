-- Kennzahlen pro Kanal. ROAS = Umsatz pro Euro Werbekosten
SELECT kanal,
       ROUND(SUM(kosten)) AS kosten,
       SUM(kunden) AS kunden,
       ROUND(100.0 * SUM(leads) / SUM(klicks), 1) AS klick_zu_lead_prozent,
       ROUND(100.0 * SUM(kunden) / SUM(leads), 1) AS lead_zu_kunde_prozent,
       ROUND(SUM(kosten) / SUM(kunden), 2) AS kosten_pro_kunde,
       ROUND(SUM(umsatz) / SUM(kosten), 2) AS roas
FROM kampagnen
GROUP BY kanal
ORDER BY roas DESC;
