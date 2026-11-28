---
name: infra-terraform
description: Modifier et valider l'infrastructure Terraform (AWS/Hetzner/Cloudflare) en toute sécurité sans jamais exécuter d'apply destructif.
---

# Workflow Terraform

1. Éditer les modules ou ressources demandés en respectant le nommage et le tagging existants.
2. Exécuter dans l'ordre :
   - `terraform fmt -check -recursive`
   - `terraform validate`
   - `terraform plan -out=tfplan` (lecture/planification uniquement)
3. **Interdiction stricte** : ne jamais lancer `terraform apply` ou `terraform destroy`. Présenter le résumé du `plan` (add / change / destroy) à l'humain pour validation.
