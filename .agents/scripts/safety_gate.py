import json
import os
import re
import sys

BLOCKED_COMMAND_PATTERNS = [
    (r"rm\s+-rf\s+(/|\*|~|\.\.)", "Suppression récursive dangereuse"),
    (r"git\s+push\s+.*(--force|-f)\b", "Force push interdit"),
    (r"git\s+reset\s+--hard", "Reset hard interdit sans validation"),
    (r"terraform\s+(apply|destroy)", "Apply/Destroy Terraform bloqué en autonome"),
    (r"\b(DROP\s+TABLE|DROP\s+DATABASE|TRUNCATE\s+TABLE)\b", "Commande SQL destructive"),
    (r"\bDELETE\s+FROM\s+\w+\s*(;|$)", "DELETE sans clause WHERE ou hard-delete"),
    (r"(cat|less|head|tail|grep|pbcopy)\s+.*(\.env|id_rsa|\.pem|\.aws/credentials)", "Lecture de secrets interdite"),
]

ALLOWED_ENV_FILES = {".env.example", ".env.sample", ".env.template"}

BLOCKED_PATH_PATTERNS = [
    (r"(^|/)\.env(\.[^/]+)?$", "Accès au fichier .env interdit"),
    (r"(^|/)\.ssh(/|$)", "Accès au dossier .ssh interdit"),
    (r"(^|/)id_(rsa|ed25519)(\.pub)?$", "Accès à une clé SSH interdit"),
    (r"\.(pem|key|p12|pfx)$", "Accès à une clé privée / certificat interdit"),
    (r"(^|/)\.aws/credentials$", "Accès aux credentials AWS interdit"),
]


def block(reason: str):
    print(json.dumps({"decision": "block", "reason": f"[SAFETY GATE] {reason}"}))
    sys.exit(2)


def check_file_path(raw_path: str):
    normalized = raw_path.replace("\\", "/").strip()
    if not normalized:
        return
    basename = os.path.basename(normalized).lower()
    if basename in ALLOWED_ENV_FILES:
        return
    for pattern, reason in BLOCKED_PATH_PATTERNS:
        if re.search(pattern, normalized, re.IGNORECASE):
            block(f"{reason} (chemin: {normalized})")


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool_input = payload.get("input", {})
    if not isinstance(tool_input, dict):
        sys.exit(0)

    # 1. Vérification des commandes shell
    command = str(tool_input.get("command", ""))
    if command:
        for pattern, reason in BLOCKED_COMMAND_PATTERNS:
            if re.search(pattern, command, re.IGNORECASE):
                block(f"{reason} (motif: {pattern})")

    # 2. Vérification des chemins de fichiers (lecture / écriture)
    for key in ("AbsolutePath", "TargetFile", "path", "file_path", "DirectoryPath"):
        val = tool_input.get(key)
        if isinstance(val, str) and val:
            check_file_path(val)

    sys.exit(0)


if __name__ == "__main__":
    main()
