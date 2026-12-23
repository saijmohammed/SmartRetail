# Application locale optionnelle

Cette interface permet de présenter les vraies prévisions déjà calculées. Elle n'est pas connectée directement à Fabric et ne réalise pas de nouvelles prédictions ni de gestion automatisée des stocks.

1. Depuis Fabric, dans un notebook attaché au Lakehouse, exécuter (11 676 lignes lors de l'exécution précédente, donc export léger) :

```python
(spark.table('dbo.gold_favorita_future_predictions')
 .select('date','store_nbr','family','ventes_predites','horizon_jours')
 .coalesce(1).write.mode('overwrite').option('header',True)
 .csv('Files/exports/smartretail_predictions'))
```

2. Télécharger le fichier `part-*.csv` depuis ce dossier du Lakehouse et l'importer dans l'application.
3. Depuis le dossier racine, exécuter `python -m pip install -r application/requirements.txt`, puis `python -m streamlit run application/streamlit_app.py`.

Ce module est une première application de démonstration, indépendante du futur dashboard Power BI et du streaming. Les dépendances Streamlit ne sont pas nécessaires pour la partie Eventstream.
