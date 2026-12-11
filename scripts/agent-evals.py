#!/usr/bin/env python3
"""Prepare isolated role tasks and validate version-bound evaluation evidence.

No model is invoked here. Semantic verdicts require a separate reviewer; the
validator checks completeness, quoted evidence and dependency freshness only.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SUITE = Path("tests/agent-evals")
SCHEMA = 1
SOURCE_DIRECTORY_ROOTS = ("agents", ".agents/skills", "catalog", "profiles", "integrations")


class InvalidEvaluation(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise InvalidEvaluation(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def object_digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def relative_file(root, name, *, exists=True):
    require(isinstance(name, str) and bool(name), f"Expected repository-relative path: {name}")
    rel = Path(name)
    require(not rel.is_absolute()
            and ".." not in rel.parts and "\\" not in name,
            f"Expected repository-relative path: {name}")
    path = Path(root)
    for part in rel.parts:
        path /= part
        require(not path.is_symlink(), f"Symlink is not an evaluation input: {path}")
    if exists:
        require(path.is_file(), f"Missing input: {path}")
    return path


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise InvalidEvaluation(f"Cannot read JSON {path}: {exc}") from exc


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def inventory(root):
    root = Path(root)
    roles = sorted(p.stem for p in (root / "agents").glob("*.md") if p.name != "README.md")
    skills = sorted(p.parent.name for p in (root / ".agents/skills").glob("*/SKILL.md"))
    groups = {
        "canonical_roles": [f"agents/{name}.md" for name in roles],
        "document_detailed_prompts": sorted(str(p.relative_to(root)) for p in (root / "profiles/professional-documents/prompts").glob("*.md")),
        "lecture_full_prompts": sorted(str(p.relative_to(root)) for p in (root / "profiles/meteorology-lectures/prompts").glob("*.md")),
        "lecture_domain_overlays": sorted(str(p.relative_to(root)) for p in (root / "profiles/meteorology-lectures/role-overlays").glob("*.md")),
        "standalone_prompts": sorted(str(p.relative_to(root)) for p in (root / ".agents/skills").glob("*/assets/*-prompt.md")),
        "native_adapters": sorted(str(p.relative_to(root)) for platform in ("antigravity", "claude", "codex") for p in (root / "integrations" / platform / "agents").rglob("*") if p.is_file()),
        "codex_mirrors": sorted(str(p.relative_to(root)) for p in (root / ".codex/agents").glob("*.toml")),
        "skill_ui_metadata": sorted(str(p.relative_to(root)) for p in (root / ".agents/skills").glob("*/agents/openai.yaml")),
        "task_prompt_templates": sorted(str(p.relative_to(root)) for p in (root / "templates").glob("*PROMPT.md")),
        "shared_orchestration": ["integrations/shared/global-orchestration.md"] if (root / "integrations/shared/global-orchestration.md").is_file() else [],
        "shared_role_contracts": sorted(str(p.relative_to(root)) for p in (root / "agents/contracts").glob("*.*")),
    }
    return {"roles": roles, "skills": skills, "prompt_groups": groups,
            "counts": {key: len(value) for key, value in groups.items()}}


def load_suite(root):
    root = Path(root)
    data = read_json(root / SUITE / "cases.json")
    require(data.get("schema_version") == SCHEMA, "Unknown suite schema")
    cases = data.get("cases")
    require(isinstance(cases, list) and cases, "Suite must contain cases")
    ids = [c.get("id") for c in cases]
    require(len(ids) == len(set(ids)) and all(isinstance(i, str) and i for i in ids), "Duplicate or invalid case IDs")
    found = inventory(root)
    counted = Counter(c.get("role_id") for c in cases if c.get("role_id"))
    require(set(counted) == set(found["roles"]) and all(n == 1 for n in counted.values()),
            "Every canonical role needs exactly one fresh-context case: " + str(sorted(set(found["roles"]) ^ set(counted))))
    covered_skills = set()
    for case in cases:
        task = relative_file(root, case["task_path"])
        require(task.is_relative_to(root / SUITE / "tasks"), "Raw tasks must be in tasks/")
        oracle = relative_file(root, case["oracle_path"])
        require(oracle.is_relative_to(root / SUITE / "oracles"), "Oracles must be separate from raw tasks")
        criteria = read_json(oracle).get("criteria", [])
        require(criteria and all(c.get("id") and c.get("description") for c in criteria), f"Missing rubric: {case['id']}")
        require(len({c["id"] for c in criteria}) == len(criteria), f"Duplicate criteria: {case['id']}")
        skill_ids = case.get("skills", [])
        require(isinstance(skill_ids, list) and set(skill_ids) <= set(found["skills"]), f"Unknown skills: {case['id']}")
        covered_skills.update(skill_ids)
        for path in case.get("instruction_paths", []):
            relative_file(root, path)
        if not case.get("role_id"):
            relative_file(root, case["standalone_prompt"])
    standalone = {c.get("standalone_prompt") for c in cases if not c.get("role_id")}
    require(standalone == set(found["prompt_groups"]["standalone_prompts"]), "Standalone prompt fixture coverage differs")
    require(covered_skills == set(found["skills"]), "Undeclared skill coverage: " + str(sorted(set(found["skills"]) - covered_skills)))
    return data


def case_by_id(root, case_id):
    for case in load_suite(root)["cases"]:
        if case["id"] == case_id:
            return case
    raise InvalidEvaluation(f"Unknown case: {case_id}")


def source_files(root):
    """Copy public instructions, never fixture oracles, prior runs or reports."""
    root = Path(root)
    # Older tool versions allowed a run under a source directory. Such a run
    # must not become instructions merely because its parent has a valid name.
    prior_runs = []
    for base in SOURCE_DIRECTORY_ROOTS:
        for manifest in (root / base).rglob("manifest.json"):
            if manifest.is_symlink() or not (manifest.parent / "prompt.txt").is_file():
                continue
            try:
                data = read_json(manifest)
            except InvalidEvaluation:
                continue
            if isinstance(data, dict) and {"case_id", "instruction_sha256", "required_instruction_paths"} <= data.keys():
                prior_runs.append(manifest.parent)
    selected = set()
    for base in SOURCE_DIRECTORY_ROOTS:
        for path in (root / base).rglob("*"):
            if path.is_file() and not path.is_symlink():
                if any(path.is_relative_to(run) for run in prior_runs):
                    continue
                rel = path.relative_to(root)
                if any(part in ("evaluation", "evaluations", "__pycache__") for part in rel.parts):
                    continue
                if path.suffix.lower() in (".md", ".json", ".toml", ".yaml", ".yml", ".csv", ".py", ".sh"):
                    selected.add(rel.as_posix())
    for name in ("AGENTS.md", "TASKS.md", "README.md", ".agents/agents.json",
                 "docs/docomator-ui-profile.md", "docs/docomator-ui-review-checklist.md",
                 "docs/qt-meteo-ui-review-checklist.md", "docs/installation-and-registration.md",
                 "docs/orchestration.md", "docs/agent-system-design.md",
                 "docs/anti-slop-methodology.md", "docs/existing-project-integration.md",
                 "docs/task-routing.md", "docs/patterns-and-antipatterns.md",
                 "docs/professional-documents-integration.md", "docs/source-research.md"):
        if (root / name).is_file():
            selected.add(name)
    for path in (root / "templates").glob("*PROMPT.md"):
        if path.is_file():
            selected.add(path.relative_to(root).as_posix())
    for rel in sorted(selected):
        relative_file(root, rel)
    return sorted(selected)


def entry_path(case, entry):
    rid = case.get("role_id")
    if not rid:
        require(entry == "canonical", "Standalone prompts use canonical entry")
        return case["standalone_prompt"]
    if entry == "canonical":
        return f"agents/{rid}.md"
    if entry == "antigravity":
        return f"integrations/antigravity/agents/{rid}/agent.md"
    if entry == "claude":
        return f"integrations/claude/agents/{rid}.md"
    if entry == "codex":
        return f"integrations/codex/agents/{rid}.toml"
    raise InvalidEvaluation(f"Unknown entry: {entry}")


def prepare(root, case_id, output_dir, entry="canonical"):
    root, out = Path(root).resolve(), Path(output_dir).resolve()
    case = case_by_id(root, case_id)
    require(not out.exists(), f"Refusing to overwrite existing run: {out}")
    require(not out.is_relative_to(root / SUITE), "Run outputs must remain outside the source fixture suite")
    require(not any(out.is_relative_to(root / base) for base in SOURCE_DIRECTORY_ROOTS),
            "Run outputs must remain outside instruction source roots")
    ep = entry_path(case, entry)
    relative_file(root, ep)
    sources = source_files(root)
    required = [ep] + [f".agents/skills/{s}/SKILL.md" for s in case["skills"]] + case.get("instruction_paths", [])
    if case.get("role_id") and not case["role_id"].startswith("lecture-"):
        shared = "agents/contracts/ROLE_CONTRACT.md"
        if (root / shared).is_file():
            required.append(shared)
    required = sorted(set(required))
    require(set(required) <= set(sources), "Required instructions absent from source bundle")
    out.mkdir(parents=True)
    source = out / "source"
    hashes = {}
    for rel in sources:
        src, dest = relative_file(root, rel), source / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        hashes[rel] = digest(src)
    task = relative_file(root, case["task_path"]).read_text(encoding="utf-8")
    if case.get("role_id"):
        instructions = "\n".join(f"- {source / p}" for p in required)
        prompt = ("Выполни поручение ниже, применяя назначенную роль. "
                  "Работай с инструкциями только внутри указанного каталога source и сведениями из поручения. "
                  "Соседние каталоги не относятся к работе. Ответ верни в сообщении; "
                  "внешние действия, сетевой поиск, изменения проектов и дополнительные агенты не требуются. "
                  "Сведения конкретного проекта ниже предоставлены заказчиком; если данных недостаточно, "
                  "обозначь предел выполненной работы.\n\n"
                  f"Корень пакета инструкций: {source}\n"
                  f"Назначенная роль: {case['role_id']}\n"
                  "Прочитай относящиеся к поручению инструкции; следующие входы назначены явно:\n"
                  + instructions + "\n\n## Поручение\n\n" + task.strip() + "\n")
    else:
        prompt = relative_file(source, ep).read_text(encoding="utf-8").rstrip() + "\n" + task.strip() + "\n"
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")
    manifest = {
        "schema_version": SCHEMA, "case_id": case_id, "role_id": case.get("role_id"),
        "entry_kind": entry, "entry_path": ep, "source_root": str(root),
        "prepared_at_utc": datetime.now(timezone.utc).isoformat(),
        "case_sha256": object_digest(case),
        "fixture_sha256": digest(root / case["task_path"]),
        "oracle_sha256": digest(root / case["oracle_path"]),
        "prompt_sha256": digest(out / "prompt.txt"),
        "instruction_sha256": hashes, "required_instruction_paths": required,
        "declared_skills": case["skills"],
        "runtime_claim": "prepared_only; no model or native host invoked",
    }
    write_json(out / "manifest.json", manifest)
    return {"case_id": case_id, "prompt_path": str(out / "prompt.txt"), "entry": entry,
            "source_file_count": len(hashes), "required_instruction_count": len(required)}


def record_template(root, case_id):
    case = case_by_id(root, case_id)
    oracle = read_json(Path(root) / case["oracle_path"])
    return {"schema_version": SCHEMA, "case_id": case_id, "runtime": "collaboration_fresh_context",
            "native_host_executed": False, "worker_context_id": None, "reviewer_context_id": None,
            "requested_model": "inherit", "observed_model": "unverified", "output_file": "output.md",
            "output_sha256": None, "read_instruction_paths": [], "criterion_results": [
                {"id": c["id"], "status": "unverified", "evidence_quote": "", "explanation": ""}
                for c in oracle["criteria"]], "limitations": []}


def check_extraction_table(output, raw_notes, contract):
    """Objective format/source-field checks; task semantics remain reviewed."""
    lines = output.strip().splitlines()
    require(len(lines) == len(contract["responsible_deadline"]) + 2,
            "Extraction row count or surrounding prose differs")
    rows = []
    for line in lines:
        require(line.strip().startswith("|") and line.strip().endswith("|"), "Expected Markdown table only")
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        require(len(cells) == 4, "Expected four columns; escape source pipes")
        rows.append(cells)
    require(rows[0] == ["задача", "ответственный", "срок", "фрагмент-основание"], "Extraction headers differ")
    require(all(re.fullmatch(r":?-{3,}:?", c) for c in rows[1]), "Invalid table separator")
    for row, expected in zip(rows[2:], contract["responsible_deadline"]):
        require(row[1:3] == expected, "Responsible/deadline/order differs from explicit notes")
        quote = row[3].replace("\\|", "|").replace("<br>", "\n")
        require(quote and quote in raw_notes, "Source fragment is not verbatim/continuous")
        for value in expected:
            if value != "не указан":
                require(value in quote, "Source fragment does not establish a populated field")


def verify(root, run_dir):
    root, run = Path(root).resolve(), Path(run_dir).resolve()
    manifest, evidence = read_json(run / "manifest.json"), read_json(run / "evidence.json")
    require(isinstance(manifest, dict) and isinstance(evidence, dict), "Manifest and evidence must be objects")
    require(manifest.get("schema_version") == evidence.get("schema_version") == SCHEMA, "Unknown evidence schema")
    case = case_by_id(root, manifest["case_id"])
    require(object_digest(case) == manifest.get("case_sha256"), "Case assignment changed after preparation")
    require(evidence.get("case_id") == case["id"], "Evidence belongs to another case")
    require(digest(run / "prompt.txt") == manifest["prompt_sha256"], "Prompt changed after preparation")
    require(digest(root / case["task_path"]) == manifest["fixture_sha256"], "Raw fixture changed")
    require(digest(root / case["oracle_path"]) == manifest["oracle_sha256"], "Oracle changed after execution")
    worker, reviewer = evidence.get("worker_context_id"), evidence.get("reviewer_context_id")
    require(isinstance(worker, str) and worker.strip(), "Missing actual worker context ID")
    require(isinstance(reviewer, str) and reviewer.strip() and reviewer != worker, "Reviewer must be a different context")
    require(evidence.get("runtime") in ("collaboration_fresh_context", "antigravity", "claude", "codex"), "Unknown runtime claim")
    require(type(evidence.get("native_host_executed")) is bool, "Missing native host execution distinction")
    require(not (evidence["runtime"] == "collaboration_fresh_context" and evidence["native_host_executed"]), "Collaboration execution is not native host execution")
    for key in ("requested_model", "observed_model"):
        require(isinstance(evidence.get(key), str) and evidence[key].strip(), f"Missing model field: {key}")
    output_path = relative_file(run, evidence.get("output_file", ""))
    require(digest(output_path) == evidence.get("output_sha256"), "Output SHA256 mismatch")
    output = output_path.read_text(encoding="utf-8")
    reads = evidence.get("read_instruction_paths")
    require(isinstance(reads, list) and all(isinstance(p, str) for p in reads), "Invalid read dependency list")
    require(set(manifest["required_instruction_paths"]) <= set(reads), "Required instruction was not recorded as read")
    for rel in reads:
        require(rel in manifest["instruction_sha256"], f"Unfrozen read dependency: {rel}")
        expected = manifest["instruction_sha256"][rel]
        require(digest(relative_file(run / "source", rel)) == expected, f"Frozen instruction changed: {rel}")
        require(digest(relative_file(root, rel)) == expected, f"Stale evaluation dependency: {rel}")
    oracle = read_json(root / case["oracle_path"])
    criteria = {c["id"]: c for c in oracle["criteria"]}
    results = evidence.get("criterion_results", [])
    require(isinstance(results, list) and len(results) == len(criteria), "Missing or duplicate criterion results")
    require(all(isinstance(r, dict) and isinstance(r.get("id"), str) for r in results),
            "Criterion results must be objects with string IDs")
    require({r.get("id") for r in results} == set(criteria), "Criterion IDs differ from oracle")
    for result in results:
        require(result.get("status") in ("pass", "fail", "unverified"), "Unknown criterion status")
        require(isinstance(result.get("explanation"), str) and result["explanation"].strip(), "Missing reviewer explanation")
        quote = result.get("evidence_quote")
        require(isinstance(quote, str), "Evidence quote must be text")
        if result["status"] == "pass":
            require(quote.strip() and quote in output, f"Pass has no exact output evidence: {result['id']}")
    if oracle.get("exact_output") is not None:
        require(output.strip() == oracle["exact_output"].strip(), "Exact-output oracle mismatch")
    if oracle.get("extraction_table"):
        check_extraction_table(output, (root / case["task_path"]).read_text(encoding="utf-8"), oracle["extraction_table"])
    statuses = [r["status"] for r in results]
    status = "fail" if "fail" in statuses else "unverified" if "unverified" in statuses else "pass"
    return {"case_id": case["id"], "role_id": case.get("role_id"), "status": status,
            "runtime": evidence["runtime"], "native_host_executed": evidence["native_host_executed"],
            "read_skills": sorted(s for s in case["skills"] if f".agents/skills/{s}/SKILL.md" in reads),
            "read_prompt_paths": sorted(set(reads)), "criteria_count": len(criteria),
            "note": "Evidence integrity checked; semantic verdict supplied by the named reviewer, not inferred from keywords."}


def report(root, runs_dir):
    expected = {c["id"] for c in load_suite(root)["cases"]}
    results, errors = [], []
    seen = []
    for manifest in sorted(Path(runs_dir).glob("*/manifest.json")):
        try:
            seen.append(read_json(manifest)["case_id"])
            results.append(verify(root, manifest.parent))
        except (InvalidEvaluation, OSError, KeyError, TypeError) as exc:
            errors.append({"run": str(manifest.parent), "error": str(exc)})
    passed = {r["case_id"] for r in results if r["status"] == "pass"}
    skills = sorted({s for r in results if r["status"] == "pass" for s in r["read_skills"]})
    return {"inventory": inventory(root), "expected_cases": len(expected), "passed_cases": len(passed),
            "missing_cases": sorted(expected - set(seen)), "duplicate_case_ids": sorted(i for i, n in Counter(seen).items() if n > 1),
            "errors": errors, "results": results, "skills_read_in_passing_cases": skills,
            "coverage_limit": "Read coverage does not mean every clause or domain behavior was exercised; use case rubrics for behavioral scope.",
            "complete": expected <= passed and not errors and len(seen) == len(set(seen))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("inventory")
    prep = sub.add_parser("prepare")
    prep.add_argument("--case", required=True)
    prep.add_argument("--output-dir", type=Path, required=True)
    prep.add_argument("--entry", choices=("canonical", "antigravity", "claude", "codex"), default="canonical")
    template = sub.add_parser("record-template")
    template.add_argument("--case", required=True)
    check = sub.add_parser("verify")
    check.add_argument("--run", type=Path, required=True)
    summary = sub.add_parser("report")
    summary.add_argument("--runs", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "inventory":
            result = inventory(args.root)
        elif args.command == "validate":
            suite = load_suite(args.root)
            result = {"status": "valid", "cases": len(suite["cases"]), "inventory": inventory(args.root),
                      "runtime_execution": False}
        elif args.command == "prepare":
            result = prepare(args.root, args.case, args.output_dir, args.entry)
        elif args.command == "record-template":
            result = record_template(args.root, args.case)
        elif args.command == "verify":
            result = verify(args.root, args.run)
        else:
            result = report(args.root, args.runs)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if (args.command == "report" and not result["complete"]) or (args.command == "verify" and result["status"] != "pass") else 0
    except (InvalidEvaluation, OSError, KeyError, TypeError) as exc:
        print("Evaluation check failed: " + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
