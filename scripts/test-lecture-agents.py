#!/usr/bin/env python3
"""Mutation checks for prompt delivery and safe regeneration, not teaching outcomes."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("lecture_bindings", ROOT / "scripts/sync-lecture-agents.py")
binding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(binding)


class LectureBindings(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="lecture-bindings-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "agents", self.root / "agents")
        shutil.copytree(ROOT / binding.PROFILE, self.root / binding.PROFILE)
        for relative, body in binding.expected(ROOT).items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")

    def roles(self):
        return json.loads((self.root / binding.PROFILE / "system-spec.json").read_text())["roles"]

    def test_actual_native_instruction_contains_complete_core(self):
        for role in self.roles():
            rid = role["id"]
            core = (self.root / "agents" / (rid + ".md")).read_text().strip()
            native = tomllib.loads((self.root / f"integrations/codex/agents/{rid}.toml").read_text())
            self.assertTrue(native["developer_instructions"].startswith(core + "\n"))
            self.assertIn("Ты — " + role["role_contract"]["persona"]["name"], native["developer_instructions"])
            for platform in ("claude", "antigravity"):
                relative = (f"integrations/claude/agents/{rid}.md" if platform == "claude"
                            else f"integrations/antigravity/agents/{rid}/agent.md")
                self.assertIn(core, (self.root / relative).read_text())

    def test_changed_core_detected_in_every_delivery_then_repaired(self):
        path = self.root / "agents/lecture-author.md"
        path.write_text(path.read_text() + "\nОсобое новое условие проверочного запуска.\n")
        with self.assertRaises(binding.InvalidLectureAgents) as caught:
            binding.sync(self.root)
        for prefix in ("prompts/", "integrations/codex/", "integrations/claude/", "integrations/antigravity/"):
            self.assertIn(prefix, str(caught.exception))
        _, changed = binding.sync(self.root, write=True)
        self.assertEqual(len(changed), 4)
        self.assertEqual(binding.sync(self.root)[1], [])

    def test_overlay_drift_is_subject_specific(self):
        path = self.root / binding.PROFILE / "role-overlays/lecture-researcher.md"
        path.write_text(path.read_text() + "\nПредметное уточнение для исследователя.\n")
        _, changed = binding.sync(self.root, write=True)
        self.assertEqual(changed, ["profiles/meteorology-lectures/prompts/lecture-researcher.md"])
        self.assertNotIn("Предметное уточнение", (self.root / "integrations/codex/agents/lecture-researcher.toml").read_text())

    def test_tampered_adapter_detected(self):
        path = self.root / "integrations/codex/agents/lecture-reviewer.toml"
        path.write_text(path.read_text().replace("Ты — Фома", "Ты — Случайная роль"))
        with self.assertRaises(binding.InvalidLectureAgents):
            binding.sync(self.root)

    def test_unmanaged_collision_stops_all_writes(self):
        early = self.root / binding.PROFILE / "prompts/lecture-coordinator.md"
        early.write_text(early.read_text() + "\nDrift.\n")
        late = self.root / "integrations/antigravity/agents/lecture-reviewer/agent.md"
        late.write_text("USER OWNED\n")
        before = early.read_bytes()
        with self.assertRaisesRegex(binding.InvalidLectureAgents, "Unmanaged"):
            binding.sync(self.root, write=True)
        self.assertEqual(early.read_bytes(), before)
        self.assertEqual(late.read_text(), "USER OWNED\n")

    def test_unrelated_file_survives_and_symlink_is_rejected(self):
        unrelated = self.root / "integrations/claude/agents/local.md"
        unrelated.write_text("LOCAL ROLE\n")
        binding.sync(self.root, write=True)
        self.assertEqual(unrelated.read_text(), "LOCAL ROLE\n")
        target = self.root / binding.PROFILE / "prompts/lecture-author.md"
        target.unlink()
        target.symlink_to(unrelated)
        with self.assertRaisesRegex(binding.InvalidLectureAgents, "symlink"):
            binding.sync(self.root, write=True)
        self.assertEqual(unrelated.read_text(), "LOCAL ROLE\n")

    def test_path_escape_rejected_without_external_write(self):
        path = self.root / binding.PROFILE / "system-spec.json"
        value = json.loads(path.read_text())
        value["roles"][0]["prompt_file"] = "../../../outside.md"
        path.write_text(json.dumps(value, ensure_ascii=False))
        with self.assertRaises(binding.InvalidLectureAgents):
            binding.sync(self.root, write=True)

    def test_role_contracts_different_and_source_attribution_explicit(self):
        roles = self.roles()
        self.assertEqual(len(roles), 6)
        self.assertEqual(len({r["role_contract"]["persona"]["name"] for r in roles}), 6)
        self.assertEqual(len({r["role_contract"]["worldview_lens"] for r in roles}), 6)
        self.assertEqual(len({r["guiding_question"] for r in roles}), 6)
        self.assertTrue(all(r["removal_test"] for r in roles))
        sera = next(r for r in roles if r["id"] == "lecture-author")
        self.assertEqual(sera["archetype_source"]["status"], "new_lecture_assignment")
        self.assertEqual(binding.sync(ROOT)[1], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
