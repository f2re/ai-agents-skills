#!/usr/bin/env python3
"""Contract tests for the advisory task catalog, not a claim of LLM behavior."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from task_catalog import ROOT, discover, load_catalog, render_index, validate


class TaskRoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()

    def assert_route(self, query, routes, profiles=(), status="matched"):
        result = discover(query, self.catalog)
        self.assertTrue(result["advisory_only"])
        self.assertEqual(result["status"], status, query)
        self.assertEqual([item["id"] for item in result["routes"]], list(routes), query)
        self.assertEqual([item["id"] for item in result["profiles"]], list(profiles), query)

    def test_lecture_does_not_start_builder_or_ui(self):
        self.assert_route("Делай лекцию об устойчивости атмосферы", ["lecture"], ["meteorology-lectures"])

    def test_bare_lecture_keeps_missing_domain_open(self):
        self.assert_route("Делай лекцию", ["lecture"])

    def test_non_meteorology_lecture_has_no_weather_overlay(self):
        self.assert_route("Create a lecture about probability", ["lecture"])

    def test_design_agents_for_lectures_is_upstream_design(self):
        self.assert_route("Помоги спроектировать систему агентов для метеорологических лекций", ["agent-system-design"])

    def test_weather_ui_preserves_both_stack_and_domain(self):
        self.assert_route("Исправь временную шкалу радара в Qt", ["interface"], ["qt-desktop-ui", "meteo-workstation"])

    def test_document_workbench_is_not_lecture_content(self):
        self.assert_route("Design the Docomator document workbench", ["interface"], ["docomator"])

    def test_document_output_and_weather_subject_do_not_imply_ui(self):
        self.assert_route("Напиши научную статью об атмосферной конвекции в DOCX", ["research-article"], ["professional-documents"])

    def test_pmc_article_gets_only_relevant_research_overlay(self):
        self.assert_route("Подготовь статью об автоматическом обнаружении полярных мезоциклонов", ["research-article"], ["professional-documents", "polar-mesocyclone-research"])

    def test_pmc_lecture_keeps_lecture_contract(self):
        self.assert_route("Подготовь лекцию о полярных мезоциклонах", ["lecture"], ["meteorology-lectures"])

    def test_literature_review_does_not_require_an_empirical_route(self):
        self.assert_route("Подготовь обзорную статью о методах обнаружения вихрей без новых экспериментов", ["research-article"], ["professional-documents"])

    def test_repository_url_does_not_select_agent_design(self):
        self.assert_route("https://github.com/f2re/ai-agents-skills Напиши обзорную статью о прогнозировании осадков", ["research-article"], ["professional-documents"])

    def test_english_article(self):
        self.assert_route("Revise this research manuscript", ["research-article"], ["professional-documents"])

    def test_russian_literature_review_without_article_keyword(self):
        for query in ["Подготовь обзор литературы по прогнозированию осадков", "Составь литературный обзор методов верификации"]:
            with self.subTest(query=query):
                self.assert_route(query, ["research-article"], ["professional-documents"])

    def test_english_literature_review_without_article_keyword(self):
        self.assert_route("Write a literature review on forecast verification", ["research-article"], ["professional-documents"])

    def test_professional_regulation(self):
        self.assert_route("Разработай регламент контроля входных метеорологических данных", ["regulation"], ["professional-documents"])

    def test_operator_instruction(self):
        self.assert_route("Подготовь инструкцию оператора метеостанции", ["regulation"], ["professional-documents"])

    def test_textbook_is_not_a_lecture(self):
        self.assert_route("Напиши главу учебника по синоптической метеорологии", ["textbook"], ["professional-documents"])

    def test_study_guide(self):
        self.assert_route("Create a study guide on probability", ["textbook"], ["professional-documents"])

    def test_design_agents_for_documents_remains_design(self):
        self.assert_route("Спроектируй систему агентов для научных статей и регламентов", ["agent-system-design"])

    def test_agent_instructions_are_not_an_operating_regulation(self):
        self.assert_route("Напиши инструкции для агентов", ["agent-system-design"])

    def test_agent_design_as_article_subject_stays_ambiguous(self):
        self.assert_route("Напиши статью о том, как создать систему агентов", ["agent-system-design", "research-article"], ["professional-documents"], status="multiple_intents")

    def test_document_app_overlap_is_exposed_to_parent(self):
        self.assert_route("Спроектируй интерфейс редактора научных статей", ["research-article", "interface"], ["professional-documents"], status="multiple_intents")

    def test_negated_lecture_and_requested_regulation(self):
        self.assert_route("Не делай лекцию, подготовь регламент обработки данных", ["lecture", "regulation"], ["professional-documents"], status="needs_interpretation")

    def test_document_and_lecture_are_separate_outputs(self):
        self.assert_route("Подготовь научную статью, затем сделай лекцию", ["lecture", "research-article"], ["professional-documents"], status="multiple_intents")

    def test_weather_data_task_does_not_imply_workstation(self):
        self.assert_route("Проанализируй метеорологические данные и сравни прогнозы", [], status="fallback")

    def test_existing_project_integration(self):
        self.assert_route("Интегрируй этот каталог в существующий репозиторий", ["project-integration"])

    def test_negation_never_grants_automatic_route_authority(self):
        self.assert_route("Не делай лекцию, помоги спроектировать агентов", ["agent-system-design", "lecture"], status="needs_interpretation")

    def test_multiple_outputs_retained(self):
        self.assert_route("Спроектируй систему агентов, затем сделай лекцию о конвекции", ["agent-system-design", "lecture"], ["meteorology-lectures"], status="multiple_intents")

    def test_subject_overlap_requires_interpretation(self):
        # An LLM should select lecture content here. The lexical helper exposes
        # ambiguity instead of pretending to understand the semantic object.
        self.assert_route("Подготовь лекцию о проектировании интерфейсов", ["lecture", "interface"], status="multiple_intents")

    def test_explicit_task_id_and_unknown_id(self):
        result = discover("интерфейсы как тема занятия", self.catalog, "lecture")
        self.assertEqual(result["status"], "explicit")
        self.assertEqual([item["id"] for item in result["routes"]], ["lecture"])
        with self.assertRaisesRegex(ValueError, "Unknown task id"):
            discover("", self.catalog, "unregistered-workflow")

    def test_cli_from_unrelated_directory_is_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            sentinel = project / "AGENTS.md"
            sentinel.write_text("Local instructions must remain intact.\n", encoding="utf-8")
            before = {str(p.relative_to(project)): p.read_bytes() for p in project.rglob("*") if p.is_file()}
            run = subprocess.run([str(ROOT / "bin/ai-skills"), "route", "Делай лекцию", "--json"], cwd=project, capture_output=True, text=True, check=True)
            result = json.loads(run.stdout)
            self.assertEqual(result["routes"][0]["id"], "lecture")
            after = {str(p.relative_to(project)): p.read_bytes() for p in project.rglob("*") if p.is_file()}
            self.assertEqual(before, after)

    def test_cli_rejects_unknown_explicit_route(self):
        run = subprocess.run([str(ROOT / "bin/ai-skills"), "route", "--task-id", "missing"], capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("Unknown task id", run.stderr)

    def test_catalog_references_and_generated_index(self):
        self.assertEqual(validate(self.catalog), [])
        self.assertEqual((ROOT / "TASKS.md").read_text(encoding="utf-8"), render_index(self.catalog))

    def test_bad_references_and_dominance_cycles_are_rejected(self):
        changed = copy.deepcopy(self.catalog)
        changed["routes"][0]["entry"] = "../outside-repository.md"
        changed["routes"][1]["agent"] = "missing-agent"
        changed["routes"][2]["dominates"] = ["agent-system-design"]
        changed["profiles"][0]["skills"] = ["missing-skill"]
        changed["profiles"][0]["route_ids"] = ["missing-route"]
        errors = "\n".join(validate(changed))
        for message in ("path escapes repository", "missing-agent", "Route dominance cycle", "missing-skill", "unknown or missing route_ids"):
            self.assertIn(message, errors)

    def test_invalid_metadata_fails_validation(self):
        changed = copy.deepcopy(self.catalog)
        changed["routes"][0]["priority"] = "highest"
        changed["routes"][1]["patterns"] = ["["]
        changed["profiles"][0]["skills"] = []
        changed["fallback"] = {}
        errors = "\n".join(validate(changed))
        for message in ("priority must be an integer", "invalid pattern", "missing entry skills", "Fallback"):
            self.assertIn(message, errors)


if __name__ == "__main__":
    unittest.main(verbosity=2)
