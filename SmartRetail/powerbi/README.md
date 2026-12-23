# Power BI — À réaliser dans Fabric
Utiliser le modèle sémantique relié au Lakehouse SmartRetailLakehouse. Ajouter les 3 dimensions et les tables de faits `gold_favorita_daily_sales`, `gold_favorita_future_predictions` et `gold_favorita_backtest_metrics`.

Créer les relations 1:* (filtrage à sens unique, dimension vers fait) pour les deux faits ventes et prévisions :
- dim_date[date] → fact[date]
- dim_store[store_nbr] → fact[store_nbr]
- dim_family[family] → fact[family]

La table de métriques du backtest reste indépendante (grain horizon). Ne pas relier les deux faits entre eux. Vérifier unicité et types des clés. Les agrégats gold_forecast_* peuvent servir aux exports, pas besoin de les sommer avec le fait de prévisions.

Créer les mesures de Mesures_DAX.txt, puis trois pages :
1. Historique : KPI ventes nettes, unités positives, retours ; courbe date ; barres famille ; magasins et filtres.
2. Prévisions : courbe par date et horizon, familles et magasins, marque explicite « quantités nettes prévues août 2017 ».
3. Performance ML : MAE modèle/baseline avec gain et métriques par horizon. Les métriques globales sont pondérées par observations évaluables.

Les chiffres ne sont pas des revenus monétaires. Ne pas comparer directement aux transactions simulées en temps réel de 2026. Le dashboard KQL est un élément séparé.

Aucun fichier PBIX n'est fourni : le modèle sémantique et le rapport doivent être créés et validés sur la capacité Fabric de l'utilisateur.
