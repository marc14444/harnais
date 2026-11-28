import json
import re
import sys

BLOCKED_PATTERNS = [
    (r"rm\s+-rf\s+(/|\*|~|\.\.)", "Suppression récursive dangereuse"),
    (r"git\s+push\s+.*(--force|-f)\b", "Force push interdit"),
    (r"git\s+reset\s+--hard", "Reset hard interdit sans validation"),
    (r"terraform\s+(apply|destroy)", "Apply/Destroy Terraform bloqué en autonome"),
    (r"\b(DROP\s+TABLE|DROP\s+DATABASE|TRUNCATE\s+TABLE)\b", "Commande SQL destructive"),
    (r"\bDELETE\s+FROM\s+\w+\s*(;|$)", "DELETE sans clause WHERE ou hard-delete"),
    (r"(cat|less|head|tail|grep|pbcopy)\s+.*(\.env|id_rsa|\.pem|\.aws/credentials)", "Lecture de secrets interdite"),
]

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    command = str(payload.get("input", {}).get("command", ""))

    for pattern, reason in BLOCKED_PATTERNS:
        if re.search(pattern, command, re.IGNORECASE):
            print(json.dumps({
                "decision": "block",
                "reason": f"[SAFETY GATE] {reason} (motif: {pattern})"
            }))
            sys.exit(2)

    sys.exit(0)

if __name__ == "__main__":
    main()
