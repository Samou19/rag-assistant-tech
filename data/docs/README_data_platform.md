# Data Platform – Overview

Notre plateforme data est construite autour d'une architecture batch et streaming.

## Sources de données
- Bases transactionnelles (PostgreSQL)
- Logs applicatifs (Kafka)
- APIs externes partenaires

## Stockage
- Raw zone : S3 (données brutes)
- Processed zone : Parquet
- Analytics zone : tables agrégées

## Orchestration
Les pipelines sont orchestrés via Airflow avec une planification quotidienne.

## Feature Store
Les features validées sont stockées dans un Feature Store partagé entre les équipes Data Science et ML Engineering.
