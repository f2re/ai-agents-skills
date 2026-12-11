#!/usr/bin/env python3
"""Failure-oriented canonical-to-native contract tests; not model evaluations."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("role_bindings", ROOT / "scripts/sync-role-agents.py")
bindings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bindings)


class RoleBindingChecks(unittest.TestCase):
    def setUp(self):
        work = ROOT / ".orchestrator"
        work.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="role-bindings-", dir=work)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.core = '# Fixture\n\nТы — Функция. "Quoted" text; \\ backslash.\nReturn a versioned result.\n'
        self.common = "# Common\nPreserve the human mandate and unknowns.\n"
        self.row = {
            "id": "fixture-role", "display_name": "Функция", "function": "Return evidence",
            "guiding_question": "What is supported?", "output_contract": "Evidence-bound result",
            "entry_skills": ["fixture-skill"], "core_file": "agents/fixture-role.md",
            "binding": "canonical", "main_agent": True,
        }
        self.put(self.row["core_file"], self.core)
        self.put("agents/README.md", "Catalog; not a role.")
        self.put(bindings.COMMON, self.common)
        self.put(".agents/skills/fixture-skill/SKILL.md", "Fixture skill instructions.")
        self.write_registry()

    def put(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def write_registry(self, rows=None):
        return self.put(bindings.REGISTRY, json.dumps({"schema_version": 1, "roles": rows or [self.row]}))

    def test_check_missing_is_read_only_then_all_adapters_embed_full_core_and_contract(self):
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "drift"):
            bindings.sync(self.root)
        self.assertFalse((self.root / "integrations").exists())
        count, changed = bindings.sync(self.root, write=True)
        self.assertEqual(count, 4)
        self.assertEqual(len(changed), 4)
        self.assertEqual(bindings.sync(self.root), (4, []))
        codex = tomllib.loads((self.root / "integrations/codex/agents/fixture-role.toml").read_text())
        self.assertEqual(codex["name"], "fixture_role")
        for payload in (
            codex["developer_instructions"],
            (self.root / "integrations/claude/agents/fixture-role.md").read_text(),
            (self.root / "integrations/antigravity/agents/fixture-role/agent.md").read_text(),
        ):
            self.assertIn(self.core.strip(), payload)
            self.assertIn(self.common.strip(), payload)
            self.assertIn("sha256:", payload)
        self.assertNotIn("model =", (self.root / "integrations/codex/agents/fixture-role.toml").read_text())

    def test_role_and_common_changes_are_detected_without_mutation(self):
        bindings.sync(self.root, write=True)
        output = self.root / "integrations/codex/agents/fixture-role.toml"
        before = output.read_bytes()
        for path, addition in ((self.row["core_file"], "\nNew authority boundary."),
                               (bindings.COMMON, "\nNew assignment boundary.")):
            with self.subTest(path=path):
                (self.root / path).write_text((self.root / path).read_text() + addition)
                with self.assertRaisesRegex(bindings.InvalidRoleAgents, "drift"):
                    bindings.sync(self.root)
                self.assertEqual(output.read_bytes(), before)
        bindings.sync(self.root, write=True)
        self.assertIn("New authority boundary.", output.read_text())
        self.assertIn("New assignment boundary.", output.read_text())

    def test_unmanaged_destination_aborts_all_writes(self):
        bindings.sync(self.root, write=True)
        codex = self.root / "integrations/codex/agents/fixture-role.toml"
        before = codex.read_bytes()
        self.row["function"] = "Changed function"
        self.write_registry()
        target = self.put("integrations/antigravity/agents/fixture-role/agent.md", "Local owner instructions")
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "Unmanaged"):
            bindings.sync(self.root, write=True, adopt_managed=True)
        self.assertEqual(codex.read_bytes(), before)
        self.assertEqual(target.read_text(), "Local owner instructions")

    def test_legacy_adoption_is_explicit_and_only_package_managed(self):
        target = self.put("integrations/codex/agents/fixture-role.toml", "# " + bindings.LEGACY + "\nOld contract.")
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "legacy"):
            bindings.sync(self.root, write=True)
        self.assertIn("Old contract", target.read_text())
        bindings.sync(self.root, write=True, adopt_managed=True)
        self.assertIn(bindings.MARKER, target.read_text())
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "requires --write"):
            bindings.sync(self.root, adopt_managed=True)

    def test_duplicate_registry_and_unregistered_core_are_rejected(self):
        self.write_registry([self.row, copy.deepcopy(self.row)])
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "Duplicate"):
            bindings.expected(self.root)
        self.write_registry()
        self.put("agents/unregistered.md", "Missing metadata")
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "canonical role set"):
            bindings.expected(self.root)

    def test_invalid_metadata_is_not_silently_used(self):
        original = copy.deepcopy(self.row)
        for key, value in (("core_file", "../outside.md"), ("display_name", ""),
                           ("main_agent", "true"), ("binding", "unknown"),
                           ("entry_skills", ["../escape"]), ("entry_skills", ["missing-skill"])):
            with self.subTest(key=key, value=value):
                self.row = copy.deepcopy(original)
                self.row[key] = value
                self.write_registry()
                with self.assertRaises(bindings.InvalidRoleAgents):
                    bindings.expected(self.root)

    def test_empty_core_and_common_fail(self):
        for relative, restore in ((self.row["core_file"], self.core), (bindings.COMMON, self.common)):
            with self.subTest(relative=relative):
                self.put(relative, "")
                with self.assertRaisesRegex(bindings.InvalidRoleAgents, "Empty"):
                    bindings.expected(self.root)
                self.put(relative, restore)

    def test_symlink_source_and_destination_fail_without_touching_target(self):
        core = self.root / self.row["core_file"]
        target = self.put("local-evidence.md", "Keep source")
        core.unlink()
        core.symlink_to(target)
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "symlink"):
            bindings.sync(self.root, write=True)
        self.assertEqual(target.read_text(), "Keep source")
        core.unlink()
        self.put(self.row["core_file"], self.core)
        dest = self.root / "integrations/codex/agents/fixture-role.toml"
        dest.parent.mkdir(parents=True)
        dest.symlink_to(target)
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "symlink"):
            bindings.sync(self.root, write=True)
        self.assertEqual(target.read_text(), "Keep source")
        self.assertFalse((self.root / "catalog/ROLE_MAP.md").exists())

    def test_lecture_bindings_remain_owned_by_lecture_generator(self):
        lecture = dict(self.row, id="lecture-fixture", display_name="Лектор",
                       core_file="agents/lecture-fixture.md", binding="lecture")
        self.put(lecture["core_file"], "Lecture canonical.")
        self.write_registry([self.row, lecture])
        self.put("profiles/meteorology-lectures/system-spec.json", json.dumps({"roles": [{
            "id": lecture["id"], "function": lecture["function"],
            "guiding_question": lecture["guiding_question"],
            "outputs": [lecture["output_contract"]],
            "role_contract": {"persona": {"name": lecture["display_name"]}},
        }]}))
        output = bindings.expected(self.root)
        self.assertEqual(len(output), 4)
        self.assertFalse(any("lecture-fixture" in path for path in output))
        self.assertIn("lecture-fixture", output["catalog/ROLE_MAP.md"])
        lecture["display_name"] = "Stale name"
        self.write_registry([self.row, lecture])
        with self.assertRaisesRegex(bindings.InvalidRoleAgents, "metadata drift"):
            bindings.expected(self.root)

    def test_main_agent_flag_is_preserved_per_role(self):
        self.row["main_agent"] = False
        self.write_registry()
        output = bindings.expected(self.root)
        self.assertIn("mainAgent: false\nsubagent: true", output["integrations/antigravity/agents/fixture-role/agent.md"])


class RepositoryChecks(unittest.TestCase):
    def test_all_nonlecture_bindings_match_canonical_contracts(self):
        count, changes = bindings.sync(ROOT)
        rows = bindings.registry(ROOT)
        expected_count = 3 * sum(r["binding"] == "canonical" for r in rows) + 1
        self.assertEqual(count, expected_count)
        self.assertEqual(changes, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
