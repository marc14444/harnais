---
name: load-testing-k6
description: Concevoir, exécuter et analyser des tests de charge et de stress avec k6 (seuils p95/p99, taux d'erreur, idempotence sous concurrence).
---

# Workflow Tests de Charge (k6)

1. **Définir le scénario** : préciser le profil de trafic (smoke, load, stress ou spike), les endpoints ciblés et les payloads réalistes.
2. **Structurer le script k6** :
   - Définir des `thresholds` stricts (ex. `http_req_duration: ['p(95)<300', 'p(99)<800']`, `http_req_failed: ['rate<0.01']`).
   - Ajouter des `checks` sur les codes HTTP et la structure JSON de réponse.
   - Pour les endpoints de mutation/paiement, inclure des tests de concurrence avec clés d'idempotence (même clé en parallèle + clés distinctes).
   - Injecter les URLs et tokens via `__ENV` (jamais en dur).
3. **Exécution & Analyse** :
   - Lancer d'abord un smoke test court (`k6 run --vus 2 --duration 15s <script.js>`).
   - Analyser les goulots d'étranglement (latence p95/p99, timeouts, saturations DB/pool de connexions) avant d'augmenter la charge.
4. **Livrable** : résumer les métriques obtenues (RPS, p95, p99, taux d'erreur) et les optimisations recommandées.
