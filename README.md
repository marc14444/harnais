# Harnais Google Antigravity — Template Fullstack, Backend & Cloud

[![Validate Harness](https://github.com/marc14444/harnais/actions/workflows/ci.yml/badge.svg)](https://github.com/marc14444/harnais/actions/workflows/ci.yml)

Template de configuration réutilisable pour encadrer **Google Antigravity** (IDE, CLI `agy`, App) avec des règles persistantes, des compétences chargées à la demande, des hooks de sécurité déterministes et un workflow `Taskfile`.

## Architecture du harnais

~~~text
.
├── AGENTS.md                           # Invariants et contexte spécifique au projet
├── Taskfile.yml                        # Interface de commandes unifiée (lint, typecheck, test, worktrees)
├── .agents/
│   ├── hooks.json                      # Déclencheurs PreToolUse & PostToolUse
│   ├── rules/                          # Règles découpées par domaine
│   │   ├── architecture.md             # DDD, Hexagonal, TypeScript strict / Go, idempotence
│   │   └── security-data.md            # PostgreSQL, zéro hard-delete, secrets, S3 presigned URLs
│   ├── scripts/                        # Garde-fous déterministes en boîte noire
│   │   ├── safety_gate.py              # Bloque commandes destructrices et accès aux fichiers secrets
│   │   └── post_edit_check.py          # Lint / gofmt / terraform fmt automatique après édition
│   └── skills/                         # Compétences chargées à la demande (lazy-loading)
│       ├── feature-delivery/SKILL.md   # Implémentation feature backend de bout en bout
│       ├── frontend-delivery/SKILL.md  # Implémentation Next.js / React / TypeScript / Tailwind / a11y
│       ├── db-migration/SKILL.md       # Migrations PostgreSQL zero-downtime
│       ├── pr-review/SKILL.md          # Revue de code orientée sécurité, SQL & architecture
│       ├── infra-terraform/SKILL.md    # Plan/validate Terraform sans apply autonome
│       ├── load-testing-k6/SKILL.md    # Tests de charge/stress k6 (p95/p99, idempotence)
│       ├── grpc-protobuf/SKILL.md      # Contrats gRPC/Protobuf avec Buf sans breaking changes
│       └── incident-debug/SKILL.md     # Diagnostic d'incidents (ECS, SigNoz, PostgreSQL)
├── tests/                              # Tests unitaires des hooks (non copiés dans les projets cibles)
│   ├── test_safety_gate.py
│   └── test_post_edit_check.py
└── .github/workflows/ci.yml            # Validation continue (hooks.json, syntaxe Python, tests)
~~~

## Les 4 piliers

1. **Règles persistantes (`AGENTS.md` & `.agents/rules/`)** : cadrage court injecté dans le contexte (architecture hexagonale, typage strict, zéro hard-delete, montants en entiers).
2. **Compétences modulaires (`.agents/skills/`)** : 8 skills spécialisés chargés uniquement quand la tâche correspond, pour préserver la fenêtre de contexte.
3. **Hooks déterministes (`.agents/hooks.json`)** :
   - `PreToolUse` (`safety_gate.py`) :
     - **Terminal (`run_command`)** : bloque `rm -rf`, `git push --force`, `git reset --hard`, `terraform apply/destroy`, `DROP TABLE`, `DELETE` sans `WHERE` et la lecture shell de secrets.
     - **Fichiers (`view_file`, `read_file`, `write_to_file`, `replace_file_content`)** : bloque la lecture et l'écriture directe sur `.env*` (sauf `.env.example`/`.sample`/`.template`), `.ssh/`, `id_rsa`, `*.pem`/`*.key` et `.aws/credentials`.
   - `PostToolUse` (`post_edit_check.py`) : lance automatiquement `eslint`, `gofmt`/`go vet` ou `terraform fmt` après chaque édition.
4. **Isolation & parallélisme** : conçu pour tourner avec la **sandbox terminal** d'Antigravity activée et des `git worktrees` (`task worktree:new -- feat/ma-branche`).

## Utilisation

### Option A — Sur un projet existant (via `init-harness`)
~~~bash
cd ~/mon-projet
init-harness
~~~
- `init-harness --force` : écrase les fichiers existants avec la dernière version du dépôt.
- `init-harness --global` : synchronise également `~/.gemini/GEMINI.md` (avec sauvegarde `.bak`).

### Option B — Via GitHub Template
1. Cliquer sur **Use this template** sur GitHub pour créer un nouveau dépôt.
2. Compléter la section **Contexte du projet** dans `AGENTS.md`.
3. Activer la **sandbox du terminal** dans les paramètres d'Antigravity.

## Tests & Validation locale

Exécuter la suite de tests complète des hooks (`safety_gate.py` et `post_edit_check.py`) :

~~~bash
python3 -m json.tool .agents/hooks.json > /dev/null
python3 -m unittest discover -s tests -v
~~~

Tester manuellement le blocage d'une commande ou d'un fichier sensible :

~~~bash
echo '{"input":{"command":"cat .env"}}' | python3 .agents/scripts/safety_gate.py
echo '{"input":{"AbsolutePath":"/projet/.env.production"}}' | python3 .agents/scripts/safety_gate.py
~~~

Résultat attendu : sortie JSON avec `"decision": "block"` et code de sortie `2`.

## Personnalisation

- **Ajouter une règle projet** : créer un fichier `.md` dans `.agents/rules/`.
- **Ajouter un skill** : créer `.agents/skills/<nom-du-skill>/SKILL.md` avec un frontmatter `name` et `description`.
- **Bloquer une commande ou un chemin supplémentaire** : ajouter une regex dans `BLOCKED_COMMAND_PATTERNS` ou `BLOCKED_PATH_PATTERNS` dans `.agents/scripts/safety_gate.py`, puis son cas de test dans `tests/test_safety_gate.py`.
