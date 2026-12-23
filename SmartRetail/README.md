# SmartRetail Intelligence | CDDA 2026–2027

Prévisions Favorita par jour, magasin et famille et suivi distinct de ventes simulées. Lire docs/Demo.md pour la soutenance et docs/SmartRetail.html pour les chiffres et questions du jury. Les guides initiaux de powerbi/ et docs/STREAMING_PAS_A_PAS.md décrivent une configuration possible. Le rapport technique joint fait foi pour les résultats observés.

## Vérification sans accès au cloud
Depuis la racine avec Python 3.11 ou plus récent, installer pandas pour le test CSV puis exécuter
    python -m unittest discover -s tests -v
    python streaming/SmartRetail_Test_Streaming.py --dry-run
Attendus : trois tests réussis et cinq ventes JSON simulées. Sans pandas, le contrôle CSV est ignoré. Le prototype application/ est facultatif.

## Reconstruction Fabric sur une copie isolée
1. Préparer SmartRetailLakehouse (dbo), un runtime Spark avec SynapseML LightGBM et MLflow. Placer les CSV Favorita autorisés dans Files/bronze/favorita (train, test, stores, items, transactions, holidays_events, oil). Les sources volumineuses et modèles binaires restent hors Git.
2. Importer les sept fichiers notebooks/ et rattacher le Lakehouse par défaut. Vérifier les chemins et paramètres avant exécution. Enchaîner 01 ingestion, 02 audit, 03 transformation, 04 exploration, 05 variables, 06 apprentissage puis 07 prévision. Certaines écritures remplacent des tables. Ne pas pointer une reconstruction vers le stockage validé.
3. Pour reconstruire le pipeline, créer un paramètre booléen ExecutionComplete par défaut faux. Dans If Condition utiliser @pipeline().parameters.ExecutionComplete. Branche fausse : attente 1 s. Branche vraie : les sept activités Notebook avec dépendance Succeeded, délai 12 h et zéro relance. orchestration.example.json documente les valeurs, sans identifiants de déploiement.
4. Contrôler les tables avec sql/ puis les mesures dans powerbi/. Relier dim_date, dim_store, dim_family aux trois faits par date, store_nbr et family. Les deux tables de scores restent indépendantes. Contrôler 11 676 clés uniques et la ventilation par methode_prediction.
5. Configurer la source personnalisée Eventstream vers la table RetailSalesEvents dans Eventhouse. Comparer le schéma avec kql/01 puis 02 uniquement en cas de table absente. Pour le mode connecté, installer les dépendances de streaming/requirements.txt et utiliser DEMARRER_STREAMING.bat avec saisie masquée. Exécuter les blocs 03, 04 et 05 séparément. Arrêter le producteur après la démo.
6. Le rapport Power BI exporté et le dossier HTML assurent le secours hors ligne. Les contrôles cloud restant ouverts figurent dans le rapport technique. Les notebooks sont des copies locales sans sorties ni rattachement Fabric.

## Historique
Le fichier SmartRetail.bundle livré séparément permet de restaurer les commits avec git clone SmartRetail.bundle SmartRetail-restaure. Aucune publication distante n’est nécessaire pour lire les sources.
