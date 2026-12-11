#!/usr/bin/env python3
"""Mutation tests for canonical instruction delivery; not model-behavior tests."""

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("role_bindings", ROOT / "scripts/sync-role-agents.py")
binding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(binding)


class RoleBindings(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="role-bindings-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "agents", self.root / "agents")
        (self.root / "catalog").mkdir()
        shutil.copy2(ROOT / binding.MANIFEST, self.root / binding.MANIFEST)
        for relative, output in binding.expected(self.root).items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(output["body"], encoding="utf-8")

    def manifest(self):
        return json.loads((self.root / binding.MANIFEST).read_text())

    def save_manifest(self, data):
        (self.root / binding.MANIFEST).write_text(json.dumps(data, ensure_ascii=False))

    def test_complete_canonical_core_and_assignment_reach_all_platforms(self):
        manifest = self.manifest()
        assignment = (self.root / manifest["assignment_file"]).read_text().strip()
        for role in manifest["roles"]:
            rid = role["id"]
            core = (self.root / f"agents/{rid}.md").read_text().strip()
            for platform in binding.PLATFORMS:
                body = (self.root / binding.adapter_path(rid, platform)).read_text()
                if platform == "codex":
                    native = tomllib.loads(body)
                    runtime = native.pop("developer_instructions")
                    self.assertEqual(native, role["platforms"][platform])
                else:
                    runtime = body[body.index(binding.BEGIN):body.index(binding.END)]
                    self.assertIn(binding.metadata_text(role["platforms"][platform], platform), body)
                self.assertIn(core, runtime)
                self.assertIn(assignment, runtime)
                self.assertIn("Режим основной", runtime)
                self.assertIn("Режим делегированный", runtime)

    def test_provenance_is_actual_source_digest(self):
        manifest = self.manifest()
        rid = manifest["roles"][0]["id"]
        source = (self.root / f"agents/{rid}.md").read_bytes()
        assignment = (self.root / manifest["assignment_file"]).read_bytes()
        for platform in binding.PLATFORMS:
            body = (self.root / binding.adapter_path(rid, platform)).read_text()
            self.assertIn("Binding version: 1", body)
            self.assertIn("canonical_sha256: " + hashlib.sha256(source).hexdigest(), body)
            self.assertIn("assignment_sha256: " + hashlib.sha256(assignment).hexdigest(), body)

    def test_core_change_detected_in_every_delivery_then_repaired(self):
        path = self.root / "agents/meteo-workstation-designer.md"
        path.write_text(path.read_text() + "\nНовое предметное ограничение.\n")
        with self.assertRaises(binding.InvalidRoleBindings) as caught:
            binding.sync(self.root)
        for platform in binding.PLATFORMS:
            self.assertIn(f"integrations/{platform}/", str(caught.exception))
        _, changed = binding.sync(self.root, write=True)
        self.assertEqual(len(changed), 3)
        self.assertEqual(binding.sync(self.root)[1], [])

    def test_crlf_source_and_assignment_hash_the_actual_bytes(self):
        manifest = self.manifest()
        rid = manifest["roles"][0]["id"]
        source = self.root / f"agents/{rid}.md"
        assignment = self.root / manifest["assignment_file"]
        for path in (source, assignment):
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        binding.sync(self.root, write=True)
        for platform in binding.PLATFORMS:
            body = (self.root / binding.adapter_path(rid, platform)).read_bytes().decode("utf-8")
            self.assertIn("canonical_sha256: " + hashlib.sha256(source.read_bytes()).hexdigest(), body)
            self.assertIn("assignment_sha256: " + hashlib.sha256(assignment.read_bytes()).hexdigest(), body)
        self.assertEqual(binding.sync(self.root)[1], [])

    def test_doctor_rejects_stale_nonlecture_delivery(self):
        checkout = self.root / "doctor-checkout"
        shutil.copytree(ROOT, checkout,
                        ignore=shutil.ignore_patterns(".git", ".orchestrator", "__pycache__"))
        source = checkout / "agents/meteo-workstation-designer.md"
        source.write_bytes(source.read_bytes() + b"\nChanged source contract.\n")
        run = subprocess.run(["bash", str(checkout / "bin/ai-skills"), "doctor"],
                             cwd=checkout, capture_output=True, text=True, timeout=30)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("Canonical role/adapter drift", run.stderr)
        self.assertIn("meteo-workstation-designer", run.stderr)

    def test_assignment_change_invalidates_every_adapter(self):
        path = self.root / self.manifest()["assignment_file"]
        path.write_text(path.read_text() + "\nОбновлённое правило передачи.\n")
        with self.assertRaises(binding.InvalidRoleBindings):
            binding.sync(self.root)
        count, changed = binding.sync(self.root, write=True)
        self.assertEqual(len(changed), count)
        self.assertEqual(count, 3 * len(self.manifest()["roles"]))

    def test_tampered_body_is_detected_without_metadata_loss(self):
        path = self.root / "integrations/codex/agents/ui-ux-auditor.toml"
        path.write_text(path.read_text().replace("Фома UX", "Случайная роль"))
        with self.assertRaises(binding.InvalidRoleBindings):
            binding.sync(self.root)
        binding.sync(self.root, write=True)
        self.assertIn("Фома UX", tomllib.loads(path.read_text())["developer_instructions"])

    def test_unknown_codex_metadata_stops_all_writes(self):
        first = self.root / "integrations/codex/agents/ai-skills-orchestrator.toml"
        first.write_text(first.read_text().replace("Ты — Командир", "Ты — Изменение"))
        last = self.root / "integrations/codex/agents/document-workspace-designer.toml"
        last.write_text(last.read_text() + 'model = "locally-pinned-model"\n')
        before = first.read_bytes()
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "metadata"):
            binding.sync(self.root, write=True)
        self.assertEqual(first.read_bytes(), before)
        self.assertIn("locally-pinned-model", last.read_text())

    def test_unknown_markdown_metadata_is_preserved(self):
        for platform in ("claude", "antigravity"):
            path = self.root / binding.adapter_path("ui-ux-auditor", platform)
            original = path.read_text()
            path.write_text(original.replace("---\n", '---\nmodel: "local"\n', 1))
            with self.assertRaisesRegex(binding.InvalidRoleBindings, "metadata"):
                binding.sync(self.root, write=True)
            self.assertIn('model: "local"', path.read_text())
            path.write_text(original)

    def test_unowned_body_and_unmanaged_destinations_survive(self):
        path = self.root / "integrations/claude/agents/ui-ux-auditor.md"
        path.write_text(path.read_text() + "USER OWNED AFTERWORD\n")
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "Unmanaged"):
            binding.sync(self.root, write=True)
        self.assertTrue(path.read_text().endswith("USER OWNED AFTERWORD\n"))
        path.write_text("USER OWNED ROLE\n")
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "Unmanaged"):
            binding.sync(self.root, write=True)
        self.assertEqual(path.read_text(), "USER OWNED ROLE\n")

    def test_legacy_migration_requires_exact_recorded_content(self):
        manifest = self.manifest()
        role = manifest["roles"][0]
        legacy = "<!-- AI Agents Skills managed agent -->\nSynthetic legacy fixture.\n"
        role["legacy_sha256"]["claude"] = binding.digest(legacy)
        self.save_manifest(manifest)
        path = self.root / binding.adapter_path(role["id"], "claude")
        path.write_text(legacy + "Local amendment.\n")
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "modified legacy"):
            binding.sync(self.root, write=True)
        path.write_text(legacy)
        self.assertEqual(len(binding.sync(self.root, write=True)[1]), 1)
        self.assertIn(binding.MARKER, path.read_text())

    def test_unrelated_files_survive(self):
        path = self.root / "integrations/codex/agents/local.toml"
        path.write_text('name = "local"\n')
        binding.sync(self.root, write=True)
        self.assertEqual(path.read_text(), 'name = "local"\n')

    def test_symlink_source_and_destination_are_rejected(self):
        source = self.root / "agents/qt-interface-designer.md"
        original = source.read_text()
        external = self.root / "external.md"
        external.write_text(original)
        source.unlink()
        source.symlink_to(external)
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "symlink"):
            binding.sync(self.root, write=True)
        source.unlink()
        source.write_text(original)
        destination = self.root / "integrations/claude/agents/qt-interface-designer.md"
        destination.unlink()
        destination.symlink_to(external)
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "symlink"):
            binding.sync(self.root, write=True)
        self.assertEqual(external.read_text(), original)

    def test_parent_directory_symlink_is_rejected(self):
        directory = self.root / "integrations/antigravity/agents/qt-interface-designer"
        outside = self.root / "external-directory"
        directory.rename(outside)
        directory.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "symlink"):
            binding.sync(self.root, write=True)

    def test_assignment_path_escape_and_role_id_escape_are_rejected(self):
        manifest = self.manifest()
        manifest["assignment_file"] = "../outside.md"
        self.save_manifest(manifest)
        with self.assertRaises(binding.InvalidRoleBindings):
            binding.sync(self.root, write=True)
        manifest["assignment_file"] = "agents/contracts/task-assignment.md"
        manifest["roles"][0]["id"] = "../outside"
        self.save_manifest(manifest)
        with self.assertRaises(binding.InvalidRoleBindings):
            binding.sync(self.root, write=True)

    def test_missing_or_duplicate_role_is_rejected(self):
        manifest = self.manifest()
        removed = manifest["roles"].pop()
        self.save_manifest(manifest)
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "role set"):
            binding.sync(self.root)
        manifest["roles"].append(removed)
        manifest["roles"].append(removed)
        self.save_manifest(manifest)
        with self.assertRaisesRegex(binding.InvalidRoleBindings, "duplicate"):
            binding.sync(self.root)

    def test_current_checkout_is_consistent(self):
        self.assertEqual(binding.sync(ROOT)[1], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
