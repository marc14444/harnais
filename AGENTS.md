# Project Harness — Invariants

## Contexte du projet
> À compléter : décrire brièvement le domaine métier, la stack exacte et les services externes.

## Règles de fonctionnement
- Lire les règles pertinentes dans `.agents/rules/` avant toute modification structurelle.
- Proposer un plan concis (fichiers impactés + stratégie de test) avant d'écrire du code.
- Utiliser exclusivement les commandes définies dans `Taskfile.yml` pour build, lint et test.
- Ne jamais contourner un échec de test ou de linter avec `@ts-ignore`, `// nolint`, ou `any`.

## Interdictions absolues
- **Zéro hard-delete** sur les données métier/utilisateurs en base (`deleted_at` obligatoire).
- **Zéro lecture/écriture** de `.env*`, clés privées (`~/.ssh`, `*.pem`) ou secrets en clair.
- **Zéro transit de médias lourds** via les serveurs applicatifs (utiliser des URLs pré-signées S3/R2).
- **Zéro commande destructive** (`terraform destroy`, `git push --force`, `DROP TABLE`).
