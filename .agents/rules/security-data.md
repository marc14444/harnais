# Sécurité & Base de données

- **PostgreSQL** :
  - Requêtes paramétrées uniquement (zéro concaténation SQL).
  - Vérifier toute requête filtrée sur une table volumineuse avec `EXPLAIN ANALYZE` pour éviter les `Seq Scan` non voulus.
  - Soft-delete par défaut (`deleted_at TIMESTAMPTZ NULL`).
- **Secrets** : utiliser AWS Secrets Manager ou variables d'environnement injectées au runtime. Ne jamais logger de tokens, mots de passe ou PII.
- **Uploads** : générer une URL pré-signée côté backend, laisser le client uploader directement vers le bucket objet.
