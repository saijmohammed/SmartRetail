# Eventstream → Eventhouse : reprendre exactement ici

## A. Envoi depuis Windows (seule action immédiate)
1. Dans Fabric, ouvrir SmartRetail_Eventstream (vue en direct).
2. Cliquer sur le bloc source SmartRetail_Sales_Source, pas la destination.
3. En bas : Détails → Event Hub → Authentification par clé SAS (peut apparaître « SAP »).
4. Copier la **chaîne de connexion-clé primaire**, pas uniquement « Clé primaire ». Ne jamais l'envoyer par chat ni la sauvegarder dans un fichier.
5. Extraire le ZIP puis double-cliquer sur DEMARRER_STREAMING.bat. Le lanceur crée un environnement Python local et installe azure-eventhub. Il faut Python et Internet sur le PC.
6. Coller la chaîne dans l'invite masquée (Ctrl+V selon le terminal, sinon clic droit), puis Entrée. Si le programme demande le nom Event Hub, retourner dans les détails de Fabric et copier le nom exact. Ne pas saisir le nom du workspace.
7. Laisser le programme tourner jusqu'à ce qu'il affiche plusieurs lots d'événements envoyés. Ctrl+C arrêtera l'envoi.

Alternative PowerShell, depuis la racine extraite :
```powershell
python -m pip install -r streaming\requirements.txt
python streaming\SmartRetail_Test_Streaming.py
```
Pour un test limité : ajouter `--batches 6`. Pour tester sans serveur : `python streaming\SmartRetail_Test_Streaming.py --dry-run`.
Pour des produits issus du catalogue : copier items.csv et stores.csv dans data/favorita ; le lanceur les détecte. Le simulateur ne prétend pas reproduire la distribution historique des ventes.

## B. Vérifier la réception
Dans Fabric, sélectionner le bloc central, ouvrir Aperçu des données puis Actualiser pendant que le simulateur tourne. Attendre quelques instants. Si le compteur reste à 0, vérifier que la source est active, les erreurs terminal (sans secret), la bonne fenêtre de temps et les métriques de la source. Un envoi SDK confirmé ne prouve pas l'ingestion KQL.

## C. Destination Eventhouse
1. Ouvrir SmartRetail_Eventhouse, puis sa base KQL. Vérifier si RetailSalesEvents existe avec `kql/01_verifier.kql`.
2. Pour finaliser la connexion existante, sélectionner une destination et inspecter le message d'avertissement. Si nécessaire, utiliser « Obtenir des données » → Eventstream existant, sélectionner le workspace SmartRetail_Intelligence, SmartRetail_Eventstream, le flux principal, puis la table RetailSalesEvents. Format JSON ; ingestion directe. Pendant l'écran Inspecter, laisser le simulateur en fonctionnement.
3. Vérifier les champs et types du JSON. Choisir le mapping détecté par le wizard. Si la table n'existe pas et si on veut créer soi-même un schéma, voir kql/02_schema_si_table_absente.kql (optionnel). Ne pas recréer une table existante sans examiner son schéma.
4. Confirmer la connexion, puis exécuter les requêtes `take 10`, `count` et les contrôles de doublons. Un résultat non vide dans la table confirme l'ingestion.
5. Inspecter les deux destinations existantes ; conserver la connexion testée et retirer uniquement la destination redondante confirmée (après vérification de la cible). Ne pas supprimer la base ni la table. Cela évite l'ingestion en double.
6. Créer un Real-Time Dashboard relié à la base et ajouter les requêtes de kql/03_dashboard.kql, une par tuile. Si le schéma a été inféré différemment, adapter les types selon `show table … schema` avant d'utiliser ces requêtes.
7. Utiliser kql/04_qualite_et_alertes.kql pour les contrôles. La dernière requête contient un seuil illustratif à ajuster avec des données réelles ; configurer une règle Fabric Activator si disponible.

## Dépannage
- `python` introuvable : installer Python 3.10+ / activer PATH, ou lancer depuis un terminal Python valide.
- Erreur d'authentification : sélectionner Event Hub et non Kafka, copier la chaîne source, vérifier EntityPath et droits d'envoi. Ne pas partager la chaîne même pour le diagnostic.
- Envoi réussi mais table vide : vérifier la connexion directe, mapping JSON, destination publiée, base et table sélectionnées ; inspecter les erreurs d'ingestion.
- HTTP 430 Spark : ce problème concerne la capacité Spark ; stopper les sessions inutilisées et éviter de relancer les notebooks pour tester le streaming.
- Arrêter le simulateur quand le test est terminé.

Documentation : https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/add-source-custom-app et https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/preview-data
