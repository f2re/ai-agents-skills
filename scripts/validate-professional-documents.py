#!/usr/bin/env python3
"""Validate professional-document discovery, reusable contracts and templates."""
from pathlib import Path
import csv
import copy
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles/professional-documents"
ROUTES = {"research-article": "create-research-article",
          "regulation": "create-regulation", "textbook": "create-textbook"}
ROLE_PROMPTS = {
    "document-coordinator": "coordinator",
    "document-methodologist": "methodologist",
    "document-computational-researcher": "computational-researcher",
    "document-author": "author-editor",
    "document-reviewer": "independent-reviewer",
    "document-production-editor": "standards-production",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_links(path):
    count = 0
    for target in re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", path.read_text(encoding="utf-8")):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        destination = (path.parent / target.split("#", 1)[0]).resolve()
        require(destination.is_relative_to(ROOT), f"Link leaves repository: {path}: {target}")
        require(destination.exists(), f"Broken link: {path}: {target}")
        count += 1
    return count


MODEL_SECTIONS = ("entities", "relations", "claims", "transitions", "learning_outcomes")


def validate_subject_model(model):
    """Validate identity/reference integrity, never the truth of the represented claims."""
    require(isinstance(model, dict), "Subject model must be an object")
    require(type(model.get("is_template")) is bool, "Subject model needs is_template")
    for section in MODEL_SECTIONS:
        require(isinstance(model.get(section), list), f"Subject model needs {section}")
    if model["is_template"]:
        require(all(not model[section] for section in MODEL_SECTIONS),
                "Reusable subject model must not contain actual-looking records")
        return
    require(isinstance(model.get("document_id"), str) and model["document_id"].strip(),
            "Working subject model needs document_id")
    require(isinstance(model.get("revision"), str) and model["revision"].strip(),
            "Working subject model needs revision")
    require(model.get("genre") in ("research_article", "regulation", "textbook"),
            "Working subject model needs a known genre")
    all_ids = set()
    section_ids = {}
    for section in MODEL_SECTIONS:
        ids = set()
        for row in model[section]:
            require(isinstance(row, dict), f"{section}: record must be an object")
            identifier = row.get("id")
            require(isinstance(identifier, str) and identifier.strip(), f"{section}: missing ID")
            require(identifier not in all_ids, f"Duplicate subject-model ID: {identifier}")
            ids.add(identifier)
            all_ids.add(identifier)
        section_ids[section] = ids
    entities = section_ids["entities"]
    for row in model["relations"]:
        require(row.get("from_id") in entities and row.get("to_id") in entities,
                f"Relation references unknown entity: {row['id']}")
        require(isinstance(row.get("relation_type"), str) and row["relation_type"].strip(),
                f"Missing relation type: {row['id']}")
    for row in model["claims"]:
        for key, allowed in (("entity_ids", entities), ("relation_ids", section_ids["relations"])):
            values = row.get(key)
            require(isinstance(values, list) and all(isinstance(v, str) for v in values),
                    f"Claim needs {key}: {row['id']}")
            require(set(values) <= allowed, f"Claim references unknown {key}: {row['id']}")
        require(row.get("evidence_status") in ("unknown", "reported", "reproduced", "verified"),
                f"Unknown evidence status: {row['id']}")
    require(not model["transitions"] or model["genre"] == "regulation",
            "Process transitions belong to the regulation branch")
    for row in model["transitions"]:
        require(row.get("object_id") in entities,
                f"Transition references unknown object: {row['id']}")
        require(type(row.get("terminal")) is bool,
                f"Transition needs explicit terminal flag: {row['id']}")
    require(not model["learning_outcomes"] or model["genre"] == "textbook",
            "Learning outcomes belong to the textbook branch")
    for row in model["learning_outcomes"]:
        for key in ("prerequisite_ids", "concept_ids"):
            values = row.get(key)
            require(isinstance(values, list) and all(isinstance(v, str) for v in values),
                    f"Learning outcome needs {key}: {row['id']}")
            require(set(values) <= entities,
                    f"Learning outcome references unknown {key}: {row['id']}")


def validate_review_dimensions(review):
    """A positive review cannot silently omit an assigned dimension."""
    required = review.get("required_dimensions")
    completed = review.get("completed_dimensions")
    require(isinstance(required, list) and all(isinstance(v, str) for v in required),
            "Review required_dimensions must be a string list")
    require(isinstance(completed, list) and all(isinstance(v, str) for v in completed),
            "Review completed_dimensions must be a string list")
    if review.get("status") == "pass":
        require(set(required) <= set(completed), "Positive review omits a required dimension")
        require(review.get("reviewer_context") and review.get("reviewed_sha256"),
                "Positive review needs context and reviewed version")


def validate_handoff(handoff):
    review = handoff["review"]
    validate_review_dimensions(review)
    if handoff.get("genre") == "textbook" and handoff.get("to_role") == "document-reviewer":
        require({"subject_review", "learning_review"} <= set(review["required_dimensions"]),
                "Textbook reviewer assignment omits an independent review dimension")


def contract_regressions(template):
    """Bounded failure-oriented fixtures for broken handoffs and model identities."""
    model = copy.deepcopy(template)
    model.update(is_template=False, document_id="fixture", revision="v1", genre="textbook")
    model["entities"] = [{"id": "concept-a"}, {"id": "concept-b"}]
    model["relations"] = [{"id": "rel-a", "from_id": "concept-a", "to_id": "concept-b",
                           "relation_type": "prepares_understanding"}]
    model["claims"] = [{"id": "claim-a", "entity_ids": ["concept-b"],
                        "relation_ids": ["rel-a"], "evidence_status": "unknown"}]
    model["learning_outcomes"] = [{"id": "outcome-a", "prerequisite_ids": ["concept-a"],
                                   "concept_ids": ["concept-b"]}]
    validate_subject_model(model)

    corruptions = [
        lambda x: x["relations"][0].update(to_id="missing"),
        lambda x: x["entities"].append({"id": "concept-a"}),
        lambda x: x["claims"][0].update(relation_ids=["missing"]),
        lambda x: x["learning_outcomes"][0].update(concept_ids=["missing"]),
        lambda x: x.update(genre="research_article"),
        lambda x: x.update(is_template=True),
    ]
    for index, corrupt in enumerate(corruptions):
        bad = copy.deepcopy(model)
        corrupt(bad)
        try:
            validate_subject_model(bad)
        except ValueError:
            continue
        raise ValueError(f"Subject-model negative fixture was accepted: {index}")

    review = {"status": "pass", "required_dimensions": ["subject_review", "learning_review"],
              "completed_dimensions": ["subject_review"], "reviewer_context": "fixture",
              "reviewed_sha256": "fixture-version"}
    try:
        validate_review_dimensions(review)
    except ValueError:
        pass
    else:
        raise ValueError("Subject-only verdict improperly accepted a textbook's learning dimension")
    review["completed_dimensions"].append("learning_review")
    validate_review_dimensions(review)
    incomplete_assignment = {"genre": "textbook", "to_role": "document-reviewer",
                             "review": {**review, "required_dimensions": ["subject_review"]}}
    try:
        validate_handoff(incomplete_assignment)
    except ValueError:
        pass
    else:
        raise ValueError("Textbook assignment silently omitted learning review")
    return 10


def main():
    catalog = json.loads((ROOT / "catalog/tasks.json").read_text())
    routes = {item["id"]: item for item in catalog["routes"]}
    for task, skill in ROUTES.items():
        entry = f".agents/skills/{skill}/SKILL.md"
        require(routes[task]["entry"] == entry, f"Wrong entry for {task}")
        require(routes[task]["agent"] == "document-coordinator", f"Wrong lead for {task}")
        require((ROOT / entry).is_file(), f"Missing skill: {skill}")
    overlays = {item["id"]: item for item in catalog["profiles"]}
    require(set(overlays["professional-documents"]["route_ids"]) == set(ROUTES),
            "Shared profile must be scoped to its three document tasks")
    require(overlays["polar-mesocyclone-research"]["route_ids"] == ["research-article"],
            "PMC research overlay must not route lectures or UI")

    spec = json.loads((PROFILE / "system-spec.json").read_text())
    require({r["id"] for r in spec["roles"]} == set(ROLE_PROMPTS),
            "Profile role IDs differ from canonical document roles")
    for role, prompt in ROLE_PROMPTS.items():
        canonical = ROOT / f"agents/{role}.md"
        detailed = PROFILE / f"prompts/{prompt}.md"
        require(canonical.is_file() and detailed.is_file(), f"Missing role/prompt: {role}")
        targets = re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", canonical.read_text())
        resolved = {(canonical.parent / x.split("#", 1)[0]).resolve()
                    for x in targets if not re.match(r"^[a-z]+:", x)}
        require(detailed.resolve() in resolved, f"Canonical role does not link detailed prompt: {role}")

    result = subprocess.run(
        [sys.executable, str(ROOT / ".agents/skills/build-agent-system/scripts/validate_spec.py"),
         str(PROFILE / "system-spec.json"), "--ready"],
        text=True, capture_output=True)
    require(result.returncode == 0, f"Profile contract invalid: {result.stdout} {result.stderr}")

    brief = json.loads((PROFILE / "templates/document-brief.json").read_text())
    experiment = json.loads((PROFILE / "templates/experiment-manifest.json").read_text())
    handoff = json.loads((PROFILE / "templates/handoff.json").read_text())
    subject_model = json.loads((PROFILE / "templates/subject-model.json").read_text())
    require(all(d.get("is_template") is True for d in [brief, experiment, handoff, subject_model]),
            "Reusable JSON templates must not masquerade as project records")
    require(brief.get("document_id") is None, "Template contains a project identifier")
    require(experiment.get("runs") == [] and experiment.get("results") == [],
            "Template contains actual-looking run/result records")
    require(experiment.get("evidence_status") == "unknown", "Experiment template overstates evidence")
    validate_subject_model(subject_model)
    validate_handoff(handoff)
    require(set(subject_model["record_fields"]) == set(MODEL_SECTIONS),
            "Subject-model record fields do not match its sections")
    require({"beneficiaries", "affected_parties", "conflict_policy", "consequences_of_error",
             "decision_ownership"} <= set(brief["human_contract"]),
            "Brief loses the concrete human contract")
    require({"principal", "decision_owner", "output_audience", "result_recipient",
             "object_scope", "guiding_question", "perspective", "unique_output",
             "decision_rights"} <= set(handoff["assignment"]),
            "Handoff loses a role's concrete assignment")
    require(set(brief["genre_details"]["textbook"]["required_review_dimensions"]) ==
            {"subject_review", "learning_review"}, "Textbook review dimensions are not separate")
    require(spec["subject_model_contract"]["template"] == "templates/subject-model.json",
            "Spec does not bind the subject-model artifact")
    regression_count = contract_regressions(subject_model)
    csv_count = 0
    for path in (PROFILE / "templates").glob("*.csv"):
        with path.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.reader(stream))
        require(len(rows) == 1 and all(rows[0]) and len(set(rows[0])) == len(rows[0]),
                f"Expected only unique nonempty CSV headers: {path}")
        csv_count += 1
    require(csv_count == 4, "Expected evidence, changes, acceptance and normative matrices")
    scope = list(PROFILE.rglob("*.md")) + [ROOT / f"agents/{r}.md" for r in ROLE_PROMPTS]
    scope += [ROOT / f".agents/skills/{s}/SKILL.md" for s in ROUTES.values()]
    link_count = sum(check_links(path) for path in scope)
    for path in list(PROFILE.rglob("*")) + [p for p in scope if not p.is_relative_to(PROFILE)]:
        if not path.is_file() or path.suffix not in {".md", ".json", ".csv", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8")
        require(not re.search(r"libfile_|chatgpt\.com/library|/workspace/scratch/|/mnt/data/", text),
                f"Private-session material in reusable profile: {path}")
    print(json.dumps({
        "valid": True, "routes": len(ROUTES), "canonical_roles": len(ROLE_PROMPTS),
        "csv_templates": csv_count, "relative_links_checked": link_count,
        "contract_regression_cases": regression_count,
        "profile_readiness": spec["readiness"], "native_host_execution_verified": False,
        "scientific_or_gost_acceptance": False
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"Professional-document validation failed: {error}", file=sys.stderr)
        sys.exit(1)
