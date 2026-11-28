# Harnais Google Antigravity — Template Backend & Cloud

Template de configuration réutilisable pour encadrer **Google Antigravity** (IDE, CLI `agy`, App) avec des règles persistantes, des compétences chargées à la demande, des hooks de sécurité déterministes et un workflow `Taskfile`.

## Architecture du harnais

```text
.
├── AGENTS.md                           # Invariants et contexte spécifique au projet
├── Taskfile.yml                        # Interface de commandes unifiée (lint, typecheck, test, worktrees)
└── .agents/
    ├── hooks.json                      # Déclencheurs PreToolUse & PostToolUse
    ├── rules/                          # Règles découpées par domaine
    │   ├── architecture.md             # DDD, Hexagonal, TypeScript strict / Go, idempotence
    │   └── security-data.md            # PostgreSQL, zéro hard-delete, secrets, S3 presigned URLs
    ├── scripts/                        # Garde-fous déterministes en boîte noire
    │   ├── safety_gate.py              # Bloque commandes destructrices et lecture de secrets
    │   └── post_edit_check.py          # Lint / gofmt / terraform fmt automatique après édition
    └── skills/                         # Compétences chargées à la demande (lazy-loading)
        ├── feature-delivery/SKILL.md   # Implémentation feature backend de bout en bout
        ├── db-migration/SKILL.md       # Migrations PostgreSQL zero-downtime
        ├── pr-review/SKILL.md          # Revue de code orientée sécurité, SQL & architecture
        └── infra-terraform/SKILL.md    # Plan/validate Terraform sans apply autonome
