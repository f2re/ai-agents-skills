#!/usr/bin/env python3
"""Contract failure tests and repository wiring; no external models or network."""

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/build-agent-system"
MODULE_SPEC = importlib.util.spec_from_file_location("validate_spec", SKILL / "scripts/validate_spec.py")
validator = importlib.util.module_from_spec(MODULE_SPEC)
MODULE_SPEC.loader.exec_module(validator)


class ContractChecks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".orchestrator"
        scratch.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="builder-check-", dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name, body in {"prompt.md": "Extract the supplied value; never invent it.",
                           "SYSTEM.md": "A manual extraction workflow.",
                           "RUNBOOK.md": "Paste the prompt and input into a chat."}.items():
            (self.root / name).write_text(body, encoding="utf-8")
        self.spec = json.loads((SKILL / "assets/system-spec.template.json").read_text())
        self.spec.update({
            "system_id": "extract-value", "readiness": "designed",
            "objective": "Extract a supplied value", "audience": "Analyst",
            "inputs": ["User-provided text"], "outputs": ["One value or explicit unknown"],
            "requirements": [{"id": "R1", "description": "Do not invent absent data", "required": True}],
            "roles": [{"id": "extractor", "function": "Extract", "inputs": ["text"],
                       "outputs": ["value"], "tools": [], "permissions": ["read supplied text"],
                       "done_when": "Return the value or unknown", "depends_on": [],
                       "prompt_file": "prompt.md"}],
            "artifacts": [{"id": "system", "path": "SYSTEM.md"}, {"id": "runbook", "path": "RUNBOOK.md"}],
            "evaluations": [{"id": f"E{i}", "kind": kind, "input": value,
                             "expected": expected, "method": "Exact human comparison", "criteria": ["R1"]}
                            for i, (kind, value, expected) in enumerate([
                                ("typical", "value=4", "4"),
                                ("boundary", "empty input", "unknown"),
                                ("failure", "two contradictory values", "explicit conflict")], 1)],
            "next_action": "Run a real pilot; these fixtures are structural tests."
        })
        self.spec["architecture"].update(mode="single_prompt", rationale="One bounded transformation", runtime="Manual chat")

    def check(self, spec=None):
        return validator.validate(self.spec if spec is None else spec, self.root, ready=True)

    def attach_results(self):
        self.spec["implementation_files"] = ["RUNBOOK.md"]
        digest = validator.contract_digest(self.spec)
        hashes = {name: hashlib.sha256((self.root / name).read_bytes()).hexdigest()
                  for name in ("prompt.md", "SYSTEM.md", "RUNBOOK.md")}
        (self.root / "evidence.txt").write_text("Synthetic test fixture; not a model execution.")
        self.spec["results"] = [{"evaluation_id": case["id"], "status": "pass",
                                  "evidence_file": "evidence.txt", "spec_version": self.spec["spec_version"],
                                  "contract_sha256": digest, "artifact_hashes": hashes.copy()}
                                 for case in self.spec["evaluations"]]

    def test_ready_manual_contract(self):
        self.assertEqual(len(self.check()), 64)

    def test_template_is_draft_not_ready(self):
        template = json.loads((SKILL / "assets/system-spec.template.json").read_text())
        validator.validate(template, self.root)
        with self.assertRaisesRegex(validator.InvalidSpec, "draft"):
            validator.validate(template, self.root, ready=True)

    def test_duplicate_requirement(self):
        self.spec["requirements"].append(copy.deepcopy(self.spec["requirements"][0]))
        with self.assertRaisesRegex(validator.InvalidSpec, "duplicate"):
            self.check()

    def test_unknown_and_cyclic_dependencies(self):
        for dependency, message in (("missing", "unknown dependency"), ("extractor", "cycle")):
            with self.subTest(dependency=dependency):
                self.spec["roles"][0]["depends_on"] = [dependency]
                with self.assertRaisesRegex(validator.InvalidSpec, message):
                    self.check()

    def test_blocking_question(self):
        self.spec["open_questions"] = [{"id": "Q1", "question": "Which units?", "blocking": True}]
        with self.assertRaisesRegex(validator.InvalidSpec, "blocking question"):
            self.check()

    def test_missing_failure_case(self):
        self.spec["evaluations"].pop()
        with self.assertRaisesRegex(validator.InvalidSpec, "failure evaluations"):
            self.check()

    def test_uncovered_mandatory_requirement(self):
        self.spec["requirements"].append({"id": "R2", "description": "Keep source identity", "required": True})
        with self.assertRaisesRegex(validator.InvalidSpec, "no evaluation"):
            self.check()

    def test_path_escape_and_missing_prompt(self):
        for path, message in (("../outside.md", "stay inside"), ("absent.md", "missing file")):
            with self.subTest(path=path):
                self.spec["roles"][0]["prompt_file"] = path
                with self.assertRaisesRegex(validator.InvalidSpec, message):
                    self.check()

    def test_tested_requires_observed_records(self):
        self.spec["readiness"] = "tested"
        self.spec["implementation_files"] = ["RUNBOOK.md"]
        with self.assertRaisesRegex(validator.InvalidSpec, "all mandatory evaluation results"):
            self.check()

    def test_spec_inventory_uses_contract_digest_without_self_hash(self):
        self.spec["artifacts"].append({"id": "contract", "path": "system-spec.json"})
        self.attach_results()
        self.spec["readiness"] = "tested"
        path = self.root / "system-spec.json"
        path.write_text(json.dumps(self.spec), encoding="utf-8")
        self.check()
        self.spec["results"][0]["artifact_hashes"]["system-spec.json"] = hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaisesRegex(validator.InvalidSpec, "contract_sha256, not artifact_hashes"):
            self.check()

    def test_optional_evaluations_do_not_block_tested(self):
        self.spec["requirements"].append({"id": "R2", "description": "Optional style experiment", "required": False})
        self.spec["evaluations"].append({"id": "E4", "kind": "experiment", "input": "Optional input",
                                         "expected": "Improved style", "method": "Human review", "criteria": ["R2"]})
        self.attach_results()
        self.spec["readiness"] = "tested"
        for status in ("fail", "unverified"):
            with self.subTest(status=status):
                self.spec["results"][-1]["status"] = status
                self.check()
        self.spec["results"].pop()
        self.check()

    def test_mandatory_failure_still_blocks_tested(self):
        self.attach_results()
        self.spec["readiness"] = "tested"
        for status in ("fail", "unverified"):
            with self.subTest(status=status):
                self.spec["results"][0]["status"] = status
                with self.assertRaisesRegex(validator.InvalidSpec, "passing mandatory evaluations"):
                    self.check()

    def test_record_binding_and_stale_contract(self):
        self.attach_results()
        self.spec["readiness"] = "tested"
        self.check()  # Structural fixture only; authenticity is explicitly outside this checker.
        self.spec["objective"] = "A materially changed task"
        with self.assertRaisesRegex(validator.InvalidSpec, "contract digest"):
            self.check()

    def test_stale_prompt(self):
        self.attach_results()
        (self.root / "prompt.md").write_text("A changed prompt")
        with self.assertRaisesRegex(validator.InvalidSpec, "stale artifact hash"):
            self.check()

    def test_unknown_case_origin_and_test_reference(self):
        case = {"id": "C1", "origin": "guaranteed", "outcome": "success", "mechanism": "Clear output",
                "differences": "New inputs", "decision": "Check output", "tests": ["E1"]}
        self.spec["selected_cases"] = [case]
        with self.assertRaisesRegex(validator.InvalidSpec, "unknown origin"):
            self.check()
        case.update(origin="synthetic", tests=["missing"])
        with self.assertRaisesRegex(validator.InvalidSpec, "unknown evaluation"):
            self.check()

    def test_deployment_requires_separate_evidence(self):
        self.attach_results()
        self.spec["readiness"] = "deployed"
        with self.assertRaises(validator.InvalidSpec):
            self.check()


class DiscoveryChecks(unittest.TestCase):
    def test_cli_discovery(self):
        for kind, expected in (("skills", "build-agent-system"), ("agents", "agent_system_architect")):
            result = subprocess.run([str(ROOT / "bin/ai-skills"), "list", kind],
                                    check=True, text=True, capture_output=True)
            self.assertIn(expected, result.stdout)

    def test_relative_links(self):
        files = list(SKILL.rglob("*.md")) + [ROOT / "docs/agent-system-design.md",
                 ROOT / "docs/agent-system-builder-evaluation.md", ROOT / "templates/BUILD_AGENT_SYSTEM_PROMPT.md"]
        for file in files:
            for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", file.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(file=str(file.relative_to(ROOT)), target=target):
                    self.assertTrue((file.parent / target.split("#", 1)[0]).exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
