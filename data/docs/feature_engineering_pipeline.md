# Feature Engineering Pipeline

Le pipeline de feature engineering transforme les données brutes en variables exploitables par les modèles.

## Étapes principales

1. Ingestion des données depuis la Raw Zone
2. Nettoyage :
   - suppression des valeurs nulles
   - gestion des outliers
3. Agrégation temporelle :
   - moyennes glissantes
   - statistiques par utilisateur
4. Encodage :
   - one-hot encoding
   - target encoding
5. Validation :
   - contrôle des distributions
   - détection de dérive

## Orchestration
Le pipeline est exécuté quotidiennement via Airflow.

## Output
Les features validées sont écrites dans le Feature Store avec versioning.
