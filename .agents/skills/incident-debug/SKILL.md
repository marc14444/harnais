---
name: incident-debug
description: Diagnostiquer un incident de production ou un échec de déploiement (AWS ECS/CloudWatch, SigNoz, PostgreSQL, NestJS/Go) jusqu'à la cause racine.
---

# Procédure de Diagnostic d'Incident

1. **Collecte des faits** : isoler le message d'erreur exact, le timestamp, le service impacté, le dernier déploiement/migration et le scope (tous les utilisateurs ou un sous-ensemble).
2. **Analyse par couche** :
   - **Infra / Conteneur (ECS, Docker)** : vérifier les healthchecks, OOMKill (exit code 137), variables d'environnement manquantes, Circuit Breaker ou secrets inaccessibles.
   - **Réseau / API** : vérifier les timeouts, codes 4xx/5xx, CORS, rate-limiting ou erreurs de sérialisation.
   - **Base de données (PostgreSQL)** : vérifier les deadlocks, locks de migration, épuisement du pool de connexions ou `Seq Scan` (`EXPLAIN ANALYZE`).
3. **Cause racine & Fix** :
   - Distinguer clairement le symptôme de la cause racine.
   - Proposer un correctif minimal et sûr (ou un rollback si critique).
4. **Prévention** : ajouter un garde-fou durable (test de non-régression, alerte SigNoz, contrainte DB ou règle de lint).
