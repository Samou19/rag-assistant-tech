# ML Training Pipeline

Le pipeline d'entraînement permet de construire et valider les modèles de machine learning.

## Étapes

1. Chargement des features depuis le Feature Store
2. Split train / validation / test
3. Entraînement du modèle
4. Évaluation :
   - AUC
   - F1-score
   - précision
5. Enregistrement du modèle

## Versioning
Les modèles sont versionnés via MLflow avec leurs métriques associées.

## Déploiement
Les modèles validés sont déployés via une API REST.
