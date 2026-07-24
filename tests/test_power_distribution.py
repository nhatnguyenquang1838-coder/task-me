from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECIPE = ROOT / "distribution" / "power-package.yaml"
SKILL = ROOT / ".kiro" / "skills" / "implementation-task-architect" / "SKILL.md"
REFERENCES = (
    "runbook.md",
    "evidence-model.md",
    "task-decomposition.md",
    "estimation.md",
    "output-contract.md",
)


class TaskMeDistributionTests(unittest.TestCase):
    def test_skill_and_declared_references_exist(self) -> None:
        self.assertTrue(SKILL.is_file())
        text = SKILL.read_text(encoding="utf-8")
        for name in REFERENCES:
            with self.subTest(name=name):
                self.assertIn(f"references/{name}", text)
                self.assertTrue((SKILL.parent / "references" / name).is_file())

    def test_recipe_is_skills_only(self) -> None:
        text = RECIPE.read_text(encoding="utf-8")
        self.assertIn(".kiro/skills/implementation-task-architect/**", text)
        self.assertIn("dataRoot: .task-me", text)
        for forbidden in (
            ".ua/generated/**",
            ".task-me/**",
            ".task-architect/config.json",
            "apps/**",
            "dashboard/**",
            "vercel.json",
        ):
            with self.subTest(forbidden=forbidden):
                self.assertIn(forbidden, text)

    def test_neutral_config_contract(self) -> None:
        schema = json.loads(
            (ROOT / "distribution" / "contracts" / "task-architect-config.schema.json").read_text(encoding="utf-8")
        )
        self.assertEqual(".task-me", schema["properties"]["runtimeRoot"]["const"])
        self.assertEqual("per_task", schema["properties"]["folderMode"]["const"])
        defaults = (ROOT / "distribution" / "config" / "task-architect.defaults.yaml").read_text(encoding="utf-8")
        self.assertIn("folderMode: per_task", defaults)
        self.assertIn("outputRoot: .ua/generated/task-plans", defaults)


if __name__ == "__main__":
    unittest.main()
