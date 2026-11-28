---
name: frontend-delivery
description: Implémenter une fonctionnalité frontend Next.js / React / TypeScript / Tailwind CSS accessible, typée et performante.
---

# Workflow Frontend Delivery

1. **Architecture composants** : privilégier les Server Components par défaut (Next.js App Router) et n'utiliser `"use client"` que pour l'interactivité réelle (état, événements, hooks navigateur).
2. **Typage & Contrats** : TypeScript strict (`zéro any`), validation des formulaires et réponses API aux frontières (Zod).
3. **UX, Accessibilité & Perf** :
   - Gérer explicitement les états `loading`, `error` et `empty`.
   - Respecter l'accessibilité de base (HTML sémantique, `aria-label` sur les boutons icônes, navigation clavier).
   - Éviter les re-renders inutiles et les imports lourds côté client (optimiser images et bundle).
4. **Validation déterministe** :
   - Exécuter `task lint`
   - Exécuter `task typecheck`
   - Exécuter `task test`
