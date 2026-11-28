---
name: grpc-protobuf
description: Concevoir, modifier et valider des contrats gRPC/Protobuf avec Buf sans introduire de breaking changes.
---

# Workflow gRPC & Protobuf (Buf)

1. **Design du contrat** :
   - Respecter le versionnage de package (ex. `ledger.v1`), le nommage `PascalCase` pour les messages/RPC et `snake_case` pour les champs.
   - Utiliser des entiers (`int64`) pour les montants monétaires et `google.protobuf.Timestamp` pour les dates.
   - Ne jamais réutiliser un numéro de champ supprimé : toujours le marquer `reserved`.
2. **Validation déterministe** :
   - Exécuter `buf format -w`
   - Exécuter `buf lint`
   - Exécuter `buf breaking --against '.git#branch=main'` (si le dépôt a une branche `main`)
   - Régénérer le code avec `buf generate`
3. **Vérification** : confirmer que les serveurs/clients Go ou TypeScript compilent toujours (`task typecheck` / `go vet ./...`) et que les tests passent.
