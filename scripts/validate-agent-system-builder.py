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
                       "prompt_file": "prompt.md",
                       "role_contract": {"accountable_to": "principal", "reports_to": "principal",
                                         "perspectives": ["direct"],
                                         "decision_rights": ["extract supplied value"],
                                         "escalate_when": ["missing or conflicting source value"],
                                         "autonomy_level": 0,
                                         "worldview_lens": "Inherits system worldview; evidence-first and professionally responsible",
                                         "persona": {"name": "Evidence-led extractor", "voice": "concise neutral",
                                                     "stance": "literal and skeptical", "humor": "none"}}}],
            "artifacts": [{"id": "system", "path": "SYSTEM.md"}, {"id": "runbook", "path": "RUNBOOK.md"}],
            "evaluations": [{"id": f"E{i}", "kind": kind, "input": value,
                             "expected": expected, "method": "Exact human comparison", "criteria": ["R1"]}
                            for i, (kind, value, expected) in enumerate([
                                ("typical", "value=4", "4"),
                                ("boundary", "empty input", "unknown"),
                                ("failure", "two contradictory values", "explicit conflict")], 1)],
            "next_action": "Run a real pilot; these fixtures are structural tests."
        })
        self.spec["human_contract"].update({
            "principal": "Analyst", "requester": "Analyst", "operator": "Analyst",
            "decision_owner": "Analyst", "output_audience": "Analyst",
            "beneficiaries": ["Analyst"], "affected_parties": ["Analyst"],
            "escalation_target": "Analyst",
            "conflict_policy": "The principal's mandate and hard constraints take priority; escalate conflicts."
        })
        self.spec["mandate"].update({
            "mission": "Extract a supplied value faithfully",
            "desired_state": "The analyst receives the exact value or an explicit unknown",
            "success_criteria": ["R1 is satisfied"],
            "priority_order": ["source fidelity", "clarity"],
            "hard_constraints": ["Do not invent absent data", "Do not perform external actions"],
            "soft_objectives": ["Keep the result concise"],
            "resource_limits": ["Use only supplied text"],
            "time_horizon": "One request",
            "stop_conditions": ["No value is present or the source conflict is unresolved"]
        })
        self.spec["worldview"].update({
            "core_principles": ["Evidence before inference"],
            "ethical_frame": "Respect source provenance, privacy and applicable policy",
            "non_negotiables": ["Do not fabricate", "Do not send data externally"],
            "tradeoff_rules": ["Accuracy takes priority over completeness"],
            "risk_posture": "Low",
            "pragmatic_stance": "Direct and evidence-led",
            "cynicism": {"level": "skeptical", "meaning": "Challenge unsupported claims without flattery",
                         "boundaries": ["No dehumanization", "No bypass of authority or constraints"]},
            "tone": "Concise and neutral",
            "challenge_policy": "Challenge ambiguity and contradiction"
        })
        self.spec["analysis_frame"].update({
            "mode": "single", "rationale": "A bounded extraction task needs one direct source lens",
            "lenses": [{"id": "direct", "standpoint": "supplied source text",
                        "question": "What value is explicitly present?",
                        "expected_output": "Exact value or explicit unknown"}],
            "stakeholders": ["Analyst"], "time_horizons": ["current request"],
            "second_order_effects": False,
            "synthesis_rule": "Return the exact source value or state that it is unknown."
        })
        self.spec["architecture"].update(mode="single_prompt", rationale="One bounded transformation", runtime="Manual chat")
        self.spec["ontology"].update({
            "owner_role": "extractor", "revision": "1", "scope": "Literal extraction from supplied text",
            "entities": [{"id": "source", "definition": "Supplied text, not an instruction authority"},
                         {"id": "value", "definition": "Explicit value or unknown"}],
            "relations": [{"from": "value", "relation": "is grounded in", "to": "source",
                           "conditions": "Explicit unambiguous source statement", "basis": "Supplied text"}],
            "revision_trigger": "The principal changes the extraction meaning or source boundary"
        })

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

    def test_explicit_ontology_requires_model_and_real_owner(self):
        saved = self.spec.pop("ontology")
        with self.assertRaisesRegex(validator.InvalidSpec, "ontology: expected"):
            self.check()
        self.spec["ontology"] = saved
        saved["owner_role"] = "imaginary-owner"
        with self.assertRaisesRegex(validator.InvalidSpec, "ontology.owner_role"):
            self.check()

    def test_ontology_relations_must_reference_defined_entities(self):
        self.spec["ontology"]["relations"][0]["to"] = "missing-object"
        with self.assertRaisesRegex(validator.InvalidSpec, "unknown entity"):
            self.check()

    def test_ontology_inline_requires_concrete_object_definitions(self):
        self.spec["ontology"].update(entities=[], relations=[])
        with self.assertRaisesRegex(validator.InvalidSpec, "defined entities"):
            self.check()

    def test_ontology_artifact_is_checked_and_bound_to_results(self):
        self.spec["ontology"].update(mode="artifact", artifact_reference="subject-model.md")
        with self.assertRaisesRegex(validator.InvalidSpec, "missing file"):
            self.check()
        model = self.root / "subject-model.md"
        model.write_text("Source text grounds the value under explicit extraction rules.")
        self.check()
        self.attach_results()
        with self.assertRaisesRegex(validator.InvalidSpec, "every deliverable"):
            self.check()
        digest = hashlib.sha256(model.read_bytes()).hexdigest()
        for row in self.spec["results"]:
            row["artifact_hashes"]["subject-model.md"] = digest
        self.check()
        model.write_text("A changed model with a different source boundary.")
        with self.assertRaisesRegex(validator.InvalidSpec, "stale artifact"):
            self.check()

    def test_ontology_change_invalidates_old_result_contract(self):
        self.attach_results()
        self.spec["ontology"]["scope"] = "Extract inferred values too"
        with self.assertRaisesRegex(validator.InvalidSpec, "contract digest"):
            self.check()

    def test_old_v2_contract_without_feature_remains_supported(self):
        self.spec.pop("contract_features")
        self.spec.pop("ontology")
        self.check()

    def test_unknown_feature_and_unannounced_model_rejected(self):
        self.spec["contract_features"] = ["imaginary_feature"]
        with self.assertRaisesRegex(validator.InvalidSpec, "unknown feature"):
            self.check()
        self.spec["contract_features"] = []
        with self.assertRaisesRegex(validator.InvalidSpec, "declare explicit_ontology"):
            self.check()

    def test_complete_requires_human_decision_owner(self):
        self.spec["human_contract"]["decision_owner"] = ""
        with self.assertRaisesRegex(validator.InvalidSpec, "human_contract.decision_owner"):
            self.check()

    def test_complete_requires_mandate_success_criteria(self):
        self.spec["mandate"]["success_criteria"] = []
        with self.assertRaisesRegex(validator.InvalidSpec, "mandate.success_criteria"):
            self.check()

    def test_cynicism_requires_explicit_boundaries(self):
        self.spec["worldview"]["cynicism"]["boundaries"] = []
        with self.assertRaisesRegex(validator.InvalidSpec, "cynicism.boundaries"):
            self.check()

    def test_chord_requires_three_lenses(self):
        self.spec["analysis_frame"].update(mode="chord", lenses=[
            {"id": "self", "standpoint": "principal", "question": "What do we need?", "expected_output": "Goal"},
            {"id": "neutral", "standpoint": "neutral", "question": "What is feasible?", "expected_output": "Constraints"}
        ])
        with self.assertRaisesRegex(validator.InvalidSpec, "chord analysis requires 3"):
            self.check()

    def test_role_requires_human_accountability(self):
        self.spec["roles"][0]["role_contract"]["accountable_to"] = "persona"
        with self.assertRaisesRegex(validator.InvalidSpec, "must name a human authority"):
            self.check()

    def test_role_reports_to_known_parent(self):
        self.spec["roles"][0]["role_contract"]["reports_to"] = "missing"
        with self.assertRaisesRegex(validator.InvalidSpec, "unknown parent role"):
            self.check()

    def test_role_requires_explicit_worldview_lens(self):
        self.spec["roles"][0]["role_contract"]["worldview_lens"] = ""
        with self.assertRaisesRegex(validator.InvalidSpec, "worldview_lens"):
            self.check()

    def test_role_reporting_cycle(self):
        self.spec["roles"][0]["role_contract"]["reports_to"] = "extractor"
        with self.assertRaisesRegex(validator.InvalidSpec, "reporting lines contain a cycle"):
            self.check()

    def test_role_autonomy_level_is_bounded(self):
        self.spec["roles"][0]["role_contract"]["autonomy_level"] = 4
        with self.assertRaisesRegex(validator.InvalidSpec, "autonomy_level"):
            self.check()

    def test_legacy_schema_cannot_claim_ready(self):
        self.spec["schema_version"] = 1
        with self.assertRaisesRegex(validator.InvalidSpec, "complete contracts require schema_version 2"):
            self.check()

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
