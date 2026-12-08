#!/usr/bin/env python3
"""Failure-oriented checks for native adapters; no host sessions or HOME changes."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/sync-native-agents.py"
SPEC = importlib.util.spec_from_file_location("sync_native_agents", SCRIPT)
generator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generator)


def adapter(name="first", *, marked=True):
    prefix = generator.MARKER + b"\n" if marked else b"# User-owned agent\n"
    return prefix + (f'name = "{name}"\ndescription = "Fixture role"\n'
                     'developer_instructions = "Return bounded evidence."\n').encode()


def antigravity_adapter(name="first"):
    return (f"---\nname: {name}\ndescription: Fixture role\nsubagent: true\n---\n"
            "Return bounded evidence.\n").encode()


class NativeMirrorChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix=".native-agent-test-", dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "integrations/codex/agents"
        self.native = self.root / ".codex/agents"
        self.prompts = self.root / "agents"
        self.antigravity = self.root / generator.ANTIGRAVITY
        self.manifest = self.root / ".agents/agents.json"
        self.source.mkdir(parents=True)
        self.prompts.mkdir()
        self.antigravity.mkdir(parents=True)
        self.manifest.parent.mkdir()
        self.set_manifest({"entries": [{"path": generator.ANTIGRAVITY}]})
        (self.prompts / "README.md").write_text("Catalog overview, not an agent.", encoding="utf-8")
        self.add_role("first")
        self.first = self.source / "first.toml"

    def set_manifest(self, data):
        self.manifest.write_text(json.dumps(data), encoding="utf-8")

    def add_role(self, name):
        (self.source / f"{name}.toml").write_bytes(adapter(name))
        (self.prompts / f"{name}.md").write_text("Canonical role prompt.", encoding="utf-8")
        folder = self.antigravity / name
        folder.mkdir()
        (folder / "agent.md").write_bytes(antigravity_adapter(name))

    def sync(self, *, write=False):
        return generator.sync(self.root, write=write)

    def test_missing_check_is_read_only_and_write_makes_exact_physical_mirrors(self):
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Missing mirror"):
            self.sync()
        self.assertFalse(self.native.exists())
        self.sync(write=True)
        mirror = self.native / "first.toml"
        self.assertFalse(mirror.is_symlink())
        self.assertEqual(mirror.read_bytes(), self.first.read_bytes())
        self.assertEqual(self.sync(), (1, [], []))
        self.assertEqual(self.sync(write=True), (1, [], []))

    def test_drift_is_reported_without_writes_then_repaired(self):
        self.sync(write=True)
        mirror = self.native / "first.toml"
        original = mirror.read_bytes()
        self.first.write_bytes(original.replace(b"Fixture role", b"Updated role"))
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "differs"):
            self.sync()
        self.assertEqual(mirror.read_bytes(), original)
        self.sync(write=True)
        self.assertEqual(mirror.read_bytes(), self.first.read_bytes())

    def test_added_and_removed_sources_update_managed_set_preserving_unrelated_files(self):
        self.sync(write=True)
        unrelated = self.native / "local.toml"
        unrelated.write_bytes(adapter("local", marked=False))
        local_bytes = unrelated.read_bytes()
        self.add_role("second")
        self.sync(write=True)
        self.first.unlink()
        (self.prompts / "first.md").unlink()
        (self.antigravity / "first/agent.md").unlink()
        (self.antigravity / "first").rmdir()
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Stale managed"):
            self.sync()
        self.sync(write=True)
        self.assertFalse((self.native / "first.toml").exists())
        self.assertEqual(unrelated.read_bytes(), local_bytes)
        self.assertEqual(self.sync(), (1, [], []))

    def test_unmanaged_filename_collision_aborts_before_any_write(self):
        self.native.mkdir(parents=True)
        collision = self.native / "first.toml"
        collision.write_bytes(adapter("local", marked=False))
        before = collision.read_bytes()
        self.add_role("second")
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Unmanaged collision"):
            self.sync(write=True)
        self.assertEqual(collision.read_bytes(), before)
        self.assertFalse((self.native / "second.toml").exists())

    def test_unrelated_native_name_collision_is_preserved_and_blocks_write(self):
        self.native.mkdir(parents=True)
        local = self.native / "local.toml"
        local.write_bytes(adapter("first", marked=False))
        before = local.read_bytes()
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Duplicate native name"):
            self.sync(write=True)
        self.assertEqual(local.read_bytes(), before)
        self.assertFalse((self.native / "first.toml").exists())

    def test_invalid_source_toml_and_required_fields_block_write(self):
        cases = ((generator.MARKER + b'\nname = [', "Invalid TOML"),
                 (adapter().replace(b'name = "first"', b'name = ""'), "name must"),
                 (adapter().replace(b'description = "Fixture role"', b'description = 7'), "description must"),
                 (adapter().replace(b'developer_instructions = "Return bounded evidence."', b''), "developer_instructions must"))
        for body, message in cases:
            with self.subTest(message=message):
                self.first.write_bytes(body)
                with self.assertRaisesRegex(generator.InvalidNativeAgents, message):
                    self.sync(write=True)
                self.assertFalse(self.native.exists())

    def test_duplicate_source_native_names_block_write(self):
        (self.source / "second.toml").write_bytes(adapter("first"))
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Duplicate native name"):
            self.sync(write=True)
        self.assertFalse(self.native.exists())

    def test_missing_canonical_marker_blocks_write(self):
        self.first.write_bytes(adapter(marked=False))
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "lacks managed marker"):
            self.sync(write=True)

    def test_empty_source_catalog_does_not_remove_mirrors(self):
        self.sync(write=True)
        self.first.unlink()
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "No canonical adapters"):
            self.sync(write=True)
        self.assertTrue((self.native / "first.toml").is_file())

    def test_symlink_collision_does_not_modify_target(self):
        self.native.mkdir(parents=True)
        (self.native / "first.toml").symlink_to(self.first)
        before = self.first.read_bytes()
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "physical TOML"):
            self.sync(write=True)
        self.assertEqual(self.first.read_bytes(), before)
        self.assertTrue((self.native / "first.toml").is_symlink())

    def test_cli_requires_mode_and_check_has_nonzero_failure_status(self):
        missing_mode = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root)],
                                      text=True, capture_output=True)
        self.assertEqual(missing_mode.returncode, 2)
        result = subprocess.run([sys.executable, str(SCRIPT), "--check", "--root", str(self.root)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing mirror", result.stderr)
        self.assertFalse(self.native.exists())
        self.manifest.unlink()
        result = subprocess.run([sys.executable, str(SCRIPT), "--check", "--root", str(self.root)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("agents.json", result.stderr)
        self.assertFalse(self.native.exists())

    def test_missing_or_broken_antigravity_manifest_blocks_check_and_write(self):
        for body in (None, b"{broken", b"[]", b'{"entries": []}'):
            with self.subTest(body=body):
                if body is None:
                    self.manifest.unlink(missing_ok=True)
                else:
                    self.manifest.write_bytes(body)
                for write in (False, True):
                    with self.assertRaises(generator.InvalidNativeAgents):
                        self.sync(write=write)
                    self.assertFalse(self.native.exists())
                self.assertEqual(self.manifest.read_bytes() if self.manifest.exists() else None, body)

    def test_invalid_manifest_paths_and_unsupported_filters_are_not_ignored(self):
        for entry in ({"path": "integrations/../../escape"},
                      {"path": str(self.antigravity)},
                      {"path": "integrations/missing"},
                      {"path": "."},
                      {"path": generator.ANTIGRAVITY, "exclude": ["first"]}):
            with self.subTest(entry=entry):
                self.set_manifest({"entries": [entry]})
                before = self.manifest.read_bytes()
                with self.assertRaises(generator.InvalidNativeAgents):
                    self.sync(write=True)
                self.assertEqual(self.manifest.read_bytes(), before)
                self.assertFalse(self.native.exists())

    def test_symlinked_manifest_directory_is_rejected_without_following_it(self):
        alias = self.root / "integrations/alias"
        alias.symlink_to(self.antigravity, target_is_directory=True)
        self.set_manifest({"entries": [{"path": "integrations/alias"}]})
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "symlink"):
            self.sync(write=True)
        self.assertTrue(alias.is_symlink())
        self.assertFalse(self.native.exists())

    def test_manifest_must_discover_canonical_directory(self):
        custom = self.root / "integrations/custom"
        custom.mkdir()
        self.set_manifest({"entries": [{"path": "integrations/custom"}]})
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "does not discover canonical"):
            self.sync(write=True)

    def test_missing_antigravity_role_and_cross_platform_catalog_drift_fail(self):
        path = self.antigravity / "first/agent.md"
        original = path.read_bytes()
        path.unlink()
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Canonical Antigravity role set"):
            self.sync(write=True)
        path.write_bytes(original)
        (self.prompts / "unregistered.md").write_text("A required role.", encoding="utf-8")
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Canonical Codex role set"):
            self.sync(write=True)
        self.assertFalse(self.native.exists())

    def test_unlisted_antigravity_canonical_role_fails(self):
        (self.antigravity / "extra.md").write_bytes(antigravity_adapter("extra"))
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Canonical Antigravity role set"):
            self.sync(write=True)

    def test_required_antigravity_metadata_types_and_duplicates_fail(self):
        path = self.antigravity / "first/agent.md"
        original = antigravity_adapter()
        cases = (original.replace(b"---\n", b"", 1),
                 original.replace(b"name: first\n", b""),
                 original.replace(b"name: first", b"name: 7"),
                 original.replace(b"description: Fixture role", b"description: []"),
                 original.replace(b"description: Fixture role\n", b""),
                 original.replace(b"subagent: true", b"subagent: false"),
                 original.replace(b"subagent: true", b'subagent: "true"'),
                 original.replace(b"subagent: true", b"subagent: true\nsubagent: false"))
        for body in cases:
            with self.subTest(body=body):
                path.write_bytes(body)
                with self.assertRaises(generator.InvalidNativeAgents):
                    self.sync(write=True)
                self.assertEqual(path.read_bytes(), body)
                self.assertFalse(self.native.exists())

    def test_custom_manifest_entries_are_validated_and_preserved(self):
        custom = self.root / "integrations/custom"
        custom.mkdir()
        custom_agent = custom / "local.md"
        custom_agent.write_bytes(antigravity_adapter("local"))
        self.set_manifest({"entries": [{"path": generator.ANTIGRAVITY}, {"path": "integrations/custom"}]})
        original_manifest, original_agent = self.manifest.read_bytes(), custom_agent.read_bytes()
        self.sync(write=True)
        self.assertEqual(self.sync(), (1, [], []))
        self.assertEqual(self.manifest.read_bytes(), original_manifest)
        self.assertEqual(custom_agent.read_bytes(), original_agent)
        custom_agent.write_bytes(antigravity_adapter("first"))
        with self.assertRaisesRegex(generator.InvalidNativeAgents, "Duplicate Antigravity native name"):
            self.sync(write=True)
        self.assertEqual(custom_agent.read_bytes(), antigravity_adapter("first"))

    def test_frontmatter_quoted_and_block_strings_and_other_options(self):
        path = self.antigravity / "first/agent.md"
        path.write_text('---\nname: "first" # explicit string\n'
                        'description: >-\n  A folded\n  role description.\nsubagent: true\n'
                        'model: inherit\ntools:\n  - read_file\n---\nRole prompt.\n', encoding="utf-8")
        self.assertEqual(generator.frontmatter_name(path), "first")
        path.write_bytes(antigravity_adapter().replace(b"name: first", b"name: 'first'"))
        self.assertEqual(generator.frontmatter_name(path), "first")


class RepositoryDiscoveryChecks(unittest.TestCase):
    def test_antigravity_manifest_points_at_canonical_adapters(self):
        self.assertGreater(generator.validate_antigravity(ROOT), 0)

    def test_repository_mirrors_match_canonical_adapters(self):
        count, changed, stale = generator.sync(ROOT)
        self.assertGreater(count, 0)
        self.assertEqual((changed, stale), ([], []))


if __name__ == "__main__":
    unittest.main(verbosity=2)
