# Architecture & Code Style

## Backend (TypeScript / NestJS & Go)
- **Séparation stricte** : `domain/` (zéro dépendance framework) -> `application/` (use-cases, ports) -> `infrastructure/` (controllers, repositories, gRPC/REST adapters).
- **TypeScript** : `strict: true`, pas de `any`, DTOs validés aux frontières.
- **Go** : gestion explicite de chaque `error` (wrapping avec `%w`), pas de `panic` en logique métier, `context.Context` en premier paramètre.
- **Fintech & Systèmes distribués** :
  - Toute opération financière ou mutation critique doit être **idempotente** (clé d'idempotence vérifiée en base ou Redis).
  - Les montants monétaires sont stockés en entiers (`int64` / plus petite unité), jamais en `float`.
