---
name: pr-review
description: Réaliser une revue de code approfondie orientée sécurité, concurrence, performance SQL et respect de l'architecture.
---

# Checklist de Revue de PR

Analyser le diff Git selon ces 5 axes par ordre de priorité :
1. **Sécurité & Données** : fuites de secrets, injections SQL, absence de soft-delete, contrôle d'accès manquant.
2. **Fiabilité & Concurrence** : race conditions, absence d'idempotence, transactions DB mal bornées, gestion d'erreurs silencieuse.
3. **Performance** : requêtes N+1, `Seq Scan` potentiels, payloads trop lourds.
4. **Architecture** : couplage du domaine vers l'infrastructure, violation du typage strict.
5. **Tests** : cas limites (edge cases) et chemins d'erreur couverts.

Formater les retours avec : 🔴 Bloquant / 🟡 Important / 🟢 Suggestion.
