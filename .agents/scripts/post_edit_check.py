import json
import os
import subprocess
import sys

def run_cmd(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    file_path = payload.get("input", {}).get("TargetFile") or payload.get("input", {}).get("path", "")
    if not file_path or not os.path.exists(file_path):
        sys.exit(0)

    errors = []

    if file_path.endswith((".ts", ".tsx")):
        res = run_cmd(["npx", "eslint", file_path])
        if res.returncode != 0:
            errors.append(res.stdout or res.stderr)
    elif file_path.endswith(".go"):
        run_cmd(["gofmt", "-w", file_path])
        res = run_cmd(["go", "vet", os.path.dirname(file_path) or "."])
        if res.returncode != 0:
            errors.append(res.stderr)
    elif file_path.endswith(".tf"):
        run_cmd(["terraform", "fmt", file_path])

    if errors:
        print(json.dumps({
            "decision": "warn",
            "reason": "Erreurs détectées après édition :\n" + "\n".join(errors)[:1500]
        }))

    sys.exit(0)

if __name__ == "__main__":
    main()
