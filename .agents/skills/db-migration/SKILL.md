---
name: db-migration
description: Créer et auditer une migration PostgreSQL zero-downtime sans verrouillage bloquant ni perte de données.
---

# Procédure Migration PostgreSQL

1. **Règles de sécurité** :
   - Jamais de `DROP COLUMN` ou `RENAME COLUMN` direct en une seule étape (pattern Expand & Contract).
   - Toujours utiliser `CREATE INDEX CONCURRENTLY` sur les tables existantes en production.
   - Ajouter les nouvelles colonnes en `NULL` ou avec une valeur par défaut non bloquante.
2. **Validation** :
   - Fournir systématiquement le script `UP` et le script `DOWN` (rollback).
   - Vérifier l'impact sur les requêtes existantes (`EXPLAIN ANALYZE` si nouvel index).
