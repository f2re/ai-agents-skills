#!/usr/bin/env python3
"""Negative tests for fixture isolation and evaluation evidence integrity."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("agent_evals", ROOT / "scripts/agent-evals.py")
ev = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ev)


class EvidenceChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="agent-evals-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "repo"
        self.root.mkdir()
        for rel, body in {
            "agents/first.md": "Role: produce a bounded result.\n",
            "agents/README.md": "Navigation, not an agent.\n",
            "agents/contracts/ROLE_CONTRACT.md": "Shared assignment contract.\n",
            ".agents/skills/skill-one/SKILL.md": "---\nname: skill-one\ndescription: A test procedure.\n---\n",
            "TASKS.md": "Route by result.\n",
            "profiles/example/evaluation/old-answer.md": "DO NOT LEAK PRIOR ANSWER\n",
            "tests/agent-evals/tasks/first.md": "Produce bounded text from the supplied values.\n",
            "docs/unrelated-report.md": "Unrelated report.\n",
        }.items():
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        self.case = {"id": "first", "role_id": "first", "skills": ["skill-one"],
                     "instruction_paths": [], "task_path": "tests/agent-evals/tasks/first.md",
                     "oracle_path": "tests/agent-evals/oracles/first.json"}
        (self.root / "tests/agent-evals/oracles").mkdir()
        ev.write_json(self.root / self.case["oracle_path"], {"criteria": [
            {"id": "a", "description": "PRIVATE ANSWER A"},
            {"id": "b", "description": "PRIVATE ANSWER B"}]})
        ev.write_json(self.root / "tests/agent-evals/cases.json", {"schema_version": 1, "cases": [self.case]})
        self.run = self.base / "runs/first"
        ev.prepare(self.root, "first", self.run)
        self.manifest = ev.read_json(self.run / "manifest.json")
        (self.run / "output.md").write_text("Evidence A. Evidence B.\n", encoding="utf-8")
        self.record = ev.record_template(self.root, "first")
        self.record.update(worker_context_id="worker-1", reviewer_context_id="reviewer-2",
                           output_sha256=ev.digest(self.run / "output.md"),
                           read_instruction_paths=self.manifest["required_instruction_paths"],
                           criterion_results=[
                               {"id": "a", "status": "pass", "evidence_quote": "Evidence A.", "explanation": "Independently assessed A."},
                               {"id": "b", "status": "pass", "evidence_quote": "Evidence B.", "explanation": "Independently assessed B."}])
        self.save()

    def save(self):
        ev.write_json(self.run / "evidence.json", self.record)

    def test_prepared_packet_has_no_oracle_or_prior_answers(self):
        files = [p for p in (self.run / "source").rglob("*") if p.is_file()]
        self.assertTrue(files)
        self.assertFalse(any("oracles" in p.parts or "evaluation" in p.parts for p in files))
        combined = (self.run / "prompt.txt").read_text() + "".join(p.read_text() for p in files)
        self.assertNotIn("PRIVATE ANSWER", combined)
        self.assertNotIn("DO NOT LEAK", combined)
        self.assertEqual(ev.inventory(self.root)["roles"], ["first"])

    def test_complete_distinct_context_evidence_passes(self):
        result = ev.verify(self.root, self.run)
        self.assertEqual(result["status"], "pass")
        self.assertFalse(result["native_host_executed"])
        self.assertEqual(result["read_skills"], ["skill-one"])

    def test_prepare_never_overwrites_run(self):
        before = (self.run / "manifest.json").read_bytes()
        with self.assertRaisesRegex(ev.InvalidEvaluation, "overwrite"):
            ev.prepare(self.root, "first", self.run)
        self.assertEqual(before, (self.run / "manifest.json").read_bytes())

    def test_prepare_rejects_runs_inside_every_instruction_root(self):
        for base in ev.SOURCE_DIRECTORY_ROOTS:
            out = self.root / base / "runs/new"
            with self.subTest(base=base), self.assertRaisesRegex(ev.InvalidEvaluation, "instruction source roots"):
                ev.prepare(self.root, "first", out)
            self.assertFalse(out.exists())

    def test_legacy_run_inside_source_root_never_leaks_to_next_worker(self):
        legacy = self.root / "profiles/old-runs/first"
        shutil.copytree(self.run, legacy)
        (legacy / "output.md").write_text("PRIVATE PREVIOUS WORKER ANSWER")
        next_run = self.base / "runs/next"
        ev.prepare(self.root, "first", next_run)
        files = [p for p in (next_run / "source").rglob("*") if p.is_file()]
        self.assertFalse(any("old-runs" in p.parts for p in files))
        self.assertNotIn("PRIVATE PREVIOUS WORKER ANSWER", "".join(p.read_text() for p in files))

    def test_report_and_unrelated_head_changes_do_not_stale_used_instructions(self):
        (self.root / "docs/unrelated-report.md").write_text("Revised report.")
        (self.root / "TASKS.md").write_text("Different unconsumed navigation.")
        self.assertEqual(ev.verify(self.root, self.run)["status"], "pass")

    def test_used_current_instruction_change_is_stale(self):
        (self.root / "agents/first.md").write_text("Changed mandate.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Stale evaluation"):
            ev.verify(self.root, self.run)

    def test_frozen_instruction_tampering_rejected(self):
        (self.run / "source/agents/first.md").write_text("Changed frozen instruction.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Frozen instruction changed"):
            ev.verify(self.root, self.run)

    def test_output_tampering_rejected(self):
        (self.run / "output.md").write_text("All correct.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Output SHA256"):
            ev.verify(self.root, self.run)

    def test_prompt_change_rejected(self):
        (self.run / "prompt.txt").write_text("Leaked expected answer.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Prompt changed"):
            ev.verify(self.root, self.run)

    def test_changed_oracle_rejected(self):
        ev.write_json(self.root / self.case["oracle_path"], {"criteria": [{"id": "a", "description": "easier"}]})
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Oracle changed"):
            ev.verify(self.root, self.run)

    def test_changed_case_instruction_assignment_rejected(self):
        data = ev.read_json(self.root / "tests/agent-evals/cases.json")
        data["cases"][0]["instruction_paths"] = ["TASKS.md"]
        ev.write_json(self.root / "tests/agent-evals/cases.json", data)
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Case assignment changed"):
            ev.verify(self.root, self.run)

    def test_missing_or_same_context_reviewer_rejected(self):
        for reviewer in (None, "", "worker-1"):
            self.record["reviewer_context_id"] = reviewer
            self.save()
            with self.assertRaisesRegex(ev.InvalidEvaluation, "different context"):
                ev.verify(self.root, self.run)

    def test_invented_native_execution_from_collaboration_rejected(self):
        self.record["native_host_executed"] = True
        self.save()
        with self.assertRaisesRegex(ev.InvalidEvaluation, "not native host"):
            ev.verify(self.root, self.run)

    def test_missing_required_read_rejected(self):
        self.record["read_instruction_paths"] = ["agents/first.md"]
        self.save()
        with self.assertRaisesRegex(ev.InvalidEvaluation, "not recorded as read"):
            ev.verify(self.root, self.run)

    def test_unfrozen_read_rejected(self):
        self.record["read_instruction_paths"].append("docs/unrelated-report.md")
        self.save()
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Unfrozen read"):
            ev.verify(self.root, self.run)

    def test_missing_duplicate_unknown_criteria_rejected(self):
        original = list(self.record["criterion_results"])
        for rows in (original[:1], [original[0], original[0]], original + [original[0]]):
            self.record["criterion_results"] = rows
            self.save()
            with self.assertRaises(ev.InvalidEvaluation):
                ev.verify(self.root, self.run)

    def test_pass_requires_actual_output_quote(self):
        self.record["criterion_results"][0]["evidence_quote"] = "Imaginary success"
        self.save()
        with self.assertRaisesRegex(ev.InvalidEvaluation, "exact output evidence"):
            ev.verify(self.root, self.run)

    def test_malformed_criterion_records_are_reported_instead_of_crashing(self):
        for row in (None, [], {"id": []}):
            self.record["criterion_results"][0] = row
            self.save()
            with self.subTest(row=row), self.assertRaisesRegex(ev.InvalidEvaluation, "objects with string IDs"):
                ev.verify(self.root, self.run)
            result = ev.report(self.root, self.base / "runs")
            self.assertFalse(result["complete"])
            self.assertEqual(len(result["errors"]), 1)

    def test_non_object_evidence_is_reported_instead_of_crashing(self):
        ev.write_json(self.run / "evidence.json", None)
        result = ev.report(self.root, self.base / "runs")
        self.assertFalse(result["complete"])
        self.assertEqual(len(result["errors"]), 1)
        self.assertIn("must be objects", result["errors"][0]["error"])

    def test_unverified_or_fail_never_promoted_to_pass(self):
        for status in ("unverified", "fail"):
            self.record["criterion_results"][0].update(status=status, evidence_quote="")
            self.save()
            self.assertEqual(ev.verify(self.root, self.run)["status"], status)

    def test_missing_case_for_new_role_and_skill_rejected(self):
        (self.root / "agents/second.md").write_text("New role.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Every canonical role"):
            ev.load_suite(self.root)
        (self.root / "agents/second.md").unlink()
        p = self.root / ".agents/skills/new-skill/SKILL.md"
        p.parent.mkdir()
        p.write_text("New skill.")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Undeclared skill"):
            ev.load_suite(self.root)

    def test_unsafe_relative_paths_and_symlinks_rejected(self):
        for name in (None, "", "../outside", "/absolute", "folder\\file"):
            with self.assertRaises(ev.InvalidEvaluation):
                ev.relative_file(self.root, name)
        (self.root / "alias.md").symlink_to(self.root / "agents/first.md")
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Symlink"):
            ev.relative_file(self.root, "alias.md")

    def test_report_exposes_missing_failed_and_duplicate_runs(self):
        result = ev.report(self.root, self.base / "runs")
        self.assertTrue(result["complete"])
        self.record["criterion_results"][0]["status"] = "unverified"
        self.save()
        self.assertFalse(ev.report(self.root, self.base / "runs")["complete"])
        self.assertEqual(ev.report(self.root, self.base / "empty")["missing_cases"], ["first"])

    def test_multiple_cases_can_cover_the_same_role(self):
        data = ev.read_json(self.root / "tests/agent-evals/cases.json")
        data["cases"].append(dict(self.case, id="second"))
        ev.write_json(self.root / "tests/agent-evals/cases.json", data)
        self.assertEqual(len(ev.load_suite(self.root)["cases"]), 2)
        prepared = ev.prepare(self.root, "second", self.base / "runs/second")
        self.assertEqual(prepared["case_id"], "second")
        self.assertEqual(ev.read_json(self.base / "runs/second/manifest.json")["role_id"], "first")

    def test_report_requires_every_case_even_when_role_already_passed(self):
        data = ev.read_json(self.root / "tests/agent-evals/cases.json")
        data["cases"].append(dict(self.case, id="second"))
        ev.write_json(self.root / "tests/agent-evals/cases.json", data)
        result = ev.report(self.root, self.base / "runs")
        self.assertFalse(result["complete"])
        self.assertEqual(result["passed_cases"], 1)
        self.assertEqual(result["missing_cases"], ["second"])

    def test_duplicate_case_ids_remain_invalid(self):
        data = ev.read_json(self.root / "tests/agent-evals/cases.json")
        data["cases"].append(dict(self.case))
        ev.write_json(self.root / "tests/agent-evals/cases.json", data)
        with self.assertRaisesRegex(ev.InvalidEvaluation, "Duplicate or invalid case IDs"):
            ev.load_suite(self.root)

    def test_template_is_not_a_pass_receipt(self):
        ev.write_json(self.run / "evidence.json", ev.record_template(self.root, "first"))
        with self.assertRaisesRegex(ev.InvalidEvaluation, "worker context"):
            ev.verify(self.root, self.run)


class ExtractionChecks(unittest.TestCase):
    def setUp(self):
        self.raw = "Мария проверит файл | список завтра утром."
        self.contract = {"responsible_deadline": [["Мария", "завтра утром"]]}
        self.output = ("| задача | ответственный | срок | фрагмент-основание |\n"
                       "|---|---|---|---|\n"
                       "| проверить файл \\| список | Мария | завтра утром | Мария проверит файл \\| список завтра утром. |")

    def test_valid_paraphrase_and_escape(self):
        ev.check_extraction_table(self.output, self.raw, self.contract)
        ev.check_extraction_table(self.output.replace("проверить файл", "Проверка файла"), self.raw, self.contract)

    def test_unescaped_pipe_wrong_deadline_and_fabricated_quote_fail(self):
        for value in (self.output.replace("\\|", "|"), self.output.replace("| завтра утром |", "| 12 декабря |"),
                      self.output.replace("Мария проверит файл", "Мария уже проверила файл"), "Вот таблица\n" + self.output):
            with self.assertRaises(ev.InvalidEvaluation):
                ev.check_extraction_table(value, self.raw, self.contract)


class RepositoryChecks(unittest.TestCase):
    def test_current_catalog_has_complete_case_and_declared_skill_coverage(self):
        data = ev.load_suite(ROOT)
        found = ev.inventory(ROOT)
        self.assertGreaterEqual(len(data["cases"]), len(found["roles"]) + len(found["prompt_groups"]["standalone_prompts"]))

    def test_cli_validation_executes_without_a_model(self):
        p = subprocess.run([sys.executable, str(ROOT / "scripts/agent-evals.py"), "validate"],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse(json.loads(p.stdout)["runtime_execution"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
