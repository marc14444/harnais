import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

SCRIPT_PATH = Path(__file__).resolve().parent.parent / ".agents" / "scripts" / "post_edit_check.py"


def load_module():
    spec = importlib.util.spec_from_file_location("post_edit_check", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestPostEditCheck(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()

    def run_main(self, payload, mock_run_cmd=None):
        raw_input = payload if isinstance(payload, str) else json.dumps(payload)
        stdout = io.StringIO()
        with patch("sys.stdin", io.StringIO(raw_input)), patch("sys.stdout", stdout):
            if mock_run_cmd is not None:
                with patch.object(self.mod, "run_cmd", side_effect=mock_run_cmd) as mocked:
                    with self.assertRaises(SystemExit) as cm:
                        self.mod.main()
                    return cm.exception.code, stdout.getvalue(), mocked
            else:
                with self.assertRaises(SystemExit) as cm:
                    self.mod.main()
                return cm.exception.code, stdout.getvalue(), None

    def test_invalid_json_exits_cleanly(self):
        code, out, _ = self.run_main("not-json")
        self.assertEqual(code, 0)
        self.assertEqual(out, "")

    def test_missing_file_exits_cleanly(self):
        code, out, _ = self.run_main({"input": {"TargetFile": "/tmp/fichier_inexistant_12345.ts"}})
        self.assertEqual(code, 0)
        self.assertEqual(out, "")

    def test_typescript_eslint_error_returns_warn(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ts_file = Path(tmpdir) / "app.ts"
            ts_file.write_text("const x: any = 1;\n", encoding="utf-8")

            def fake_cmd(cmd):
                return SimpleNamespace(returncode=1, stdout="Unexpected any (@typescript-eslint/no-explicit-any)", stderr="")

            code, out, mocked = self.run_main({"input": {"TargetFile": str(ts_file)}}, fake_cmd)
            self.assertEqual(code, 0)
            mocked.assert_called_once_with(["npx", "eslint", str(ts_file)])
            data = json.loads(out)
            self.assertEqual(data["decision"], "warn")
            self.assertIn("no-explicit-any", data["reason"])

    def test_go_runs_gofmt_and_go_vet(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            go_file = Path(tmpdir) / "main.go"
            go_file.write_text("package main\n", encoding="utf-8")

            def fake_cmd(cmd):
                if cmd[0] == "go":
                    return SimpleNamespace(returncode=1, stdout="", stderr="main.go:1: vet error")
                return SimpleNamespace(returncode=0, stdout="", stderr="")

            code, out, mocked = self.run_main({"input": {"path": str(go_file)}}, fake_cmd)
            self.assertEqual(code, 0)
            self.assertEqual(mocked.call_count, 2)
            self.assertEqual(mocked.call_args_list[0].args[0], ["gofmt", "-w", str(go_file)])
            self.assertEqual(mocked.call_args_list[1].args[0], ["go", "vet", str(tmpdir)])
            data = json.loads(out)
            self.assertEqual(data["decision"], "warn")
            self.assertIn("vet error", data["reason"])

    def test_terraform_runs_fmt_without_warning(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tf_file = Path(tmpdir) / "main.tf"
            tf_file.write_text('resource "null_resource" "test" {}\n', encoding="utf-8")

            def fake_cmd(cmd):
                return SimpleNamespace(returncode=0, stdout="", stderr="")

            code, out, mocked = self.run_main({"input": {"TargetFile": str(tf_file)}}, fake_cmd)
            self.assertEqual(code, 0)
            mocked.assert_called_once_with(["terraform", "fmt", str(tf_file)])
            self.assertEqual(out, "")

    def test_unhandled_extension_does_nothing(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            md_file = Path(tmpdir) / "README.md"
            md_file.write_text("# Hello\n", encoding="utf-8")

            def fake_cmd(cmd):
                raise AssertionError("Ne devrait exécuter aucune commande pour .md")

            code, out, mocked = self.run_main({"input": {"TargetFile": str(md_file)}}, fake_cmd)
            self.assertEqual(code, 0)
            mocked.assert_not_called()
            self.assertEqual(out, "")


if __name__ == "__main__":
    unittest.main()
