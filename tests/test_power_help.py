import json
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "power_help.py"


class PowerHelpTests(unittest.TestCase):
    def test_json_contract_is_read_only(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--json"], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["id"], "task-me")
        self.assertIn("Edit", data["doesNot"][0])

    def test_help_is_available_without_host_root(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True, check=True)
        self.assertIn("read-only Task Me", result.stdout)


if __name__ == "__main__":
    unittest.main()
