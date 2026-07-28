from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "task-me-host.py"


class TaskMeHostModeTests(unittest.TestCase):
    def make_host(self) -> Path:
        temp = Path(tempfile.mkdtemp())
        config_dir = temp / ".task-me"
        config_dir.mkdir()
        (config_dir / "task-architect.json").write_text(
            json.dumps(
                {
                    "schemaVersion": "1.0",
                    "folderMode": "per_task",
                    "knowledgeRoot": ".ua",
                    "outputRoot": ".ua/generated/task-plans",
                    "runtimeRoot": ".task-me",
                    "inputs": {
                        "requirements": [],
                        "designs": [],
                        "systemGraphs": [],
                        "sourceRoots": [],
                        "testRoots": [],
                    },
                    "output": {
                        "taskFolderPattern": "tasks/{task_id}-{slug}",
                        "taskFiles": [
                            "task.yaml",
                            "README.md",
                            "impact-analysis.md",
                            "implementation-plan.md",
                            "coding-guide.md",
                            "test-plan.md",
                            "evidence.json",
                            "decisions.md",
                        ],
                    },
                }
            ),
            encoding="utf-8",
        )
        return temp

    def test_valid_host_roots(self) -> None:
        host = self.make_host()
        result = subprocess.run(
            [
                sys.executable,
                str(CLI),
                "validate",
                "--package-root",
                str(ROOT),
                "--host-root",
                str(host),
                "--config",
                ".task-me/task-architect.json",
                "--json",
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["status"], "HOST_MODE_VALID")
        self.assertTrue(payload["roots"]["output_root"].startswith(str(host)))

    def test_rejects_output_escape(self) -> None:
        host = self.make_host()
        result = subprocess.run(
            [
                sys.executable,
                str(CLI),
                "validate",
                "--package-root",
                str(ROOT),
                "--host-root",
                str(host),
                "--config",
                ".task-me/task-architect.json",
                "--output-root",
                "../outside",
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("output_root escapes host root", result.stderr)

    def test_rejects_package_root_equal_host_root(self) -> None:
        host = self.make_host()
        result = subprocess.run(
            [
                sys.executable,
                str(CLI),
                "validate",
                "--package-root",
                str(host),
                "--host-root",
                str(host),
                "--config",
                ".task-me/task-architect.json",
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("must be separate", result.stderr)


if __name__ == "__main__":
    unittest.main()
