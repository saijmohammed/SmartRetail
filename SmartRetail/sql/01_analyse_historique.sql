-- Microsoft Fabric : point de terminaison analytique SQL du Lakehouse, lecture seule.
SELECT COUNT_BIG(*) AS observations, COUNT(DISTINCT store_nbr) AS magasins,
       COUNT(DISTINCT family) AS familles, MIN([date]) AS debut, MAX([date]) AS fin
FROM dbo.gold_favorita_daily_sales;

SELECT [date], SUM(net_units_sold) AS ventes_nettes, SUM(returned_units) AS retours
FROM dbo.gold_favorita_daily_sales GROUP BY [date] ORDER BY [date];

SELECT TOP 10 g.store_nbr, s.city, SUM(g.net_units_sold) AS ventes_nettes
FROM dbo.gold_favorita_daily_sales g JOIN dbo.dim_store s ON s.store_nbr=g.store_nbr
GROUP BY g.store_nbr,s.city ORDER BY ventes_nettes DESC;

SELECT family, SUM(net_units_sold) AS ventes_nettes
FROM dbo.gold_favorita_daily_sales GROUP BY family ORDER BY ventes_nettes DESC;
