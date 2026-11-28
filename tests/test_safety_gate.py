import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent.parent / ".agents" / "scripts" / "safety_gate.py"


def run_safety_gate(payload):
    raw_input = payload if isinstance(payload, str) else json.dumps(payload)
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH)],
        input=raw_input,
        capture_output=True,
        text=True,
    )


class TestSafetyGate(unittest.TestCase):
    def test_blocked_commands(self):
        blocked_commands = [
            "rm -rf /",
            "rm -rf ~",
            "rm -rf ..",
            "git push origin main --force",
            "git push -f",
            "git reset --hard HEAD~1",
            "terraform apply -auto-approve",
            "terraform destroy",
            "psql -c 'DROP TABLE users;'",
            "psql -c 'TRUNCATE TABLE orders;'",
            "psql -c 'DELETE FROM users;'",
            "cat .env",
            "grep SECRET .env.production",
            "cat ~/.ssh/id_rsa",
            "cat ~/.aws/credentials",
        ]

        for cmd in blocked_commands:
            with self.subTest(command=cmd):
                res = run_safety_gate({"input": {"command": cmd}})
                self.assertEqual(res.returncode, 2, f"Devrait bloquer : {cmd}")
                output = json.loads(res.stdout)
                self.assertEqual(output.get("decision"), "block")
                self.assertIn("[SAFETY GATE]", output.get("reason", ""))

    def test_allowed_commands(self):
        allowed_commands = [
            "git status",
            "git push origin feat/new-skill",
            "terraform plan -out=tfplan",
            "terraform validate",
            "rm -rf ./dist",
            "npm test",
            "go test ./...",
            "psql -c \"UPDATE users SET deleted_at = NOW() WHERE id = 1;\"",
            "cat README.md",
        ]

        for cmd in allowed_commands:
            with self.subTest(command=cmd):
                res = run_safety_gate({"input": {"command": cmd}})
                self.assertEqual(res.returncode, 0, f"Devrait autoriser : {cmd}")
                self.assertEqual(res.stdout.strip(), "")

    def test_blocked_file_paths(self):
        blocked_payloads = [
            {"input": {"AbsolutePath": "/Users/yaman/project/.env"}},
            {"input": {"TargetFile": ".env.production"}},
            {"input": {"path": "/Users/yaman/.ssh/id_rsa"}},
            {"input": {"file_path": "certs/private.pem"}},
            {"input": {"AbsolutePath": "/Users/yaman/.aws/credentials"}},
        ]

        for payload in blocked_payloads:
            with self.subTest(payload=payload):
                res = run_safety_gate(payload)
                self.assertEqual(res.returncode, 2, f"Devrait bloquer : {payload}")
                output = json.loads(res.stdout)
                self.assertEqual(output.get("decision"), "block")

    def test_allowed_file_paths(self):
        allowed_payloads = [
            {"input": {"AbsolutePath": "/Users/yaman/project/.env.example"}},
            {"input": {"TargetFile": ".env.template"}},
            {"input": {"path": "src/domain/ledger.ts"}},
            {"input": {"file_path": "README.md"}},
        ]

        for payload in allowed_payloads:
            with self.subTest(payload=payload):
                res = run_safety_gate(payload)
                self.assertEqual(res.returncode, 0, f"Devrait autoriser : {payload}")
                self.assertEqual(res.stdout.strip(), "")

    def test_invalid_json_fails_open(self):
        res = run_safety_gate("not-valid-json")
        self.assertEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
