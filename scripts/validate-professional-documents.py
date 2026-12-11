#!/usr/bin/env python3
"""Validate professional-document discovery, reusable contracts and templates."""
from pathlib import Path
import csv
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
    require(spec.get("schema_version") == 3,
            "Professional-document profile requires the ontology contract in schema v3")
    ontology = spec.get("ontology", {})
    require(ontology.get("artifact") == "SUBJECT_MODEL.md"
            and ontology.get("owner_role") == "document-methodologist",
            "The filled profile model must be owned by document-methodologist")
    require((PROFILE / "SUBJECT_MODEL.md").is_file()
            and (PROFILE / "templates/subject-model.md").is_file(),
            "Keep the filled profile model and per-document template separate")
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
    review = json.loads((PROFILE / "templates/review.json").read_text())
    require(all(d.get("is_template") is True for d in [brief, experiment, handoff, review]),
            "Reusable JSON templates must not masquerade as project records")
    require(brief.get("document_id") is None, "Template contains a project identifier")
    require(experiment.get("runs") == [] and experiment.get("results") == [],
            "Template contains actual-looking run/result records")
    require(experiment.get("evidence_status") == "unknown", "Experiment template overstates evidence")
    human_fields = {"principal", "decision_owner", "acceptance_owner", "output_audience",
                    "beneficiaries", "affected_parties", "consequences_of_error",
                    "conflicts_of_interest_or_goals", "decision_mandate_reference"}
    require(human_fields <= set(brief.get("human_contract", {})),
            "Brief must connect people, consequences and decision authority")
    for template, label in ((brief, "brief"), (handoff, "handoff")):
        model = template.get("subject_model", {})
        require({"artifact_reference", "model_id", "revision", "sha256"} <= set(model),
                f"{label} must pass the subject-model identity and version")
        require(all(model[key] is None for key in ("artifact_reference", "model_id", "revision", "sha256")),
                f"{label} template contains actual-looking subject-model evidence")
    require(review.get("reviewed_artifacts") == []
            and review.get("recommendation") == "unverified"
            and review.get("human_acceptance") == "unknown",
            "Review template must not imply a completed review or human acceptance")
    require(review.get("subject_review", {}).get("verdict") == "unverified"
            and review["subject_review"].get("criteria") == [],
            "Subject review template must be empty and unverified")
    require(review.get("learning_review", {}).get("verdict") == "unverified"
            and review["learning_review"].get("outcomes") == []
            and review["learning_review"].get("real_learner_observation_reference") is None,
            "Learning review must be a separate empty result, without invented learner observations")
    require("direct_calculation" in experiment.get("value_conventions", {}).get("calculation_kind", [])
            and experiment.get("claim_ids") == []
            and experiment.get("subject_model_reference") is None,
            "Calculation template must connect task type and claim without fabricated results")
    csv_count = 0
    for path in (PROFILE / "templates").glob("*.csv"):
        with path.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.reader(stream))
        require(len(rows) == 1 and all(rows[0]) and len(set(rows[0])) == len(rows[0]),
                f"Expected only unique nonempty CSV headers: {path}")
        csv_count += 1
    require(csv_count == 4, "Expected evidence, changes, acceptance and normative matrices")
    with (PROFILE / "templates/acceptance-matrix.csv").open(newline="", encoding="utf-8") as stream:
        acceptance_fields = next(csv.reader(stream))
    require({"review_track", "outcome_id"} <= set(acceptance_fields),
            "Acceptance records must distinguish review tracks and learning outcomes")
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
        "ontology_artifact": ontology["artifact"], "separate_learning_review_template": True,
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
