-- Exécuter après le notebook 07.
SELECT [date], quantite_totale_predite, nombre_magasins, nombre_familles
FROM dbo.gold_forecast_daily ORDER BY [date];

SELECT [date], store_nbr, family, ventes_predites, horizon_jours
FROM dbo.gold_favorita_future_predictions ORDER BY [date], store_nbr, family;

SELECT horizon_jours, predictions, observations_evaluables, mae_modele, mae_baseline, rmse_modele
FROM dbo.gold_favorita_backtest_metrics ORDER BY horizon_jours;
