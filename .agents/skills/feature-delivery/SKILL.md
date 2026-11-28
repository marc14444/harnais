---
name: feature-delivery
description: Implémenter une fonctionnalité backend complète (domaine, adaptateurs, tests, lint) en respectant l'architecture hexagonale.
---

# Workflow Feature Delivery

1. **Cadrage** : lister les entités, ports, DTOs et contrats API (REST/gRPC/Protobuf) impactés.
2. **Domaine d'abord** : implémenter la logique métier pure et ses tests unitaires sans dépendance infrastructure.
3. **Adaptateurs** : implémenter les repositories PostgreSQL, contrôleurs ou handlers gRPC.
4. **Vérification déterministe** :
   - Exécuter `task lint`
   - Exécuter `task typecheck`
   - Exécuter `task test`
5. **Livrable** : fournir un résumé structuré (fichiers modifiés, couverture de tests, variables d'env ou migrations ajoutées).
