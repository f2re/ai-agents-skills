#!/usr/bin/env python3
"""Read-only task discovery and a generated human navigation index.

Natural-language matching is an advisory shortlist, never an execution engine.
The parent must interpret the complete request and project authority.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def load_catalog(root: Path = ROOT) -> dict:
    data = json.loads((root / "catalog/tasks.json").read_text(encoding="utf-8"))
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported task catalog schema_version")
    return data


def normalize(text: str) -> str:
    return text.casefold().replace("ё", "е")


def matches(item: dict, query: str) -> bool:
    return any(re.search(pattern, query, re.IGNORECASE) for pattern in item["patterns"])


def discover(query: str, catalog: dict, task_id: str | None = None) -> dict:
    routes = catalog["routes"]
    normalized = normalize(query)
    if task_id:
        candidates = [item for item in routes if item["id"] == task_id]
        if not candidates:
            raise ValueError(f"Unknown task id: {task_id}")
        status = "explicit"
    else:
        candidates = [item for item in routes if matches(item, normalized)]
        # A negated mention is not authorization to perform that workflow.
        negated = re.search(r"\b(?:не|not|don't|dont)\b", normalized) is not None
        sequenced = re.search(r"\b(?:затем|потом|далее|then|afterwards)\b", normalized) is not None
        # Preserve a requested text when agent design is its subject. This is
        # only a conservative ambiguity signal; the parent resolves meaning.
        content_request = re.search(
            r"(?:напиш\w*|подготов\w*|состав\w*|write|prepare)\s+"
            r"(?:\w+\s+){0,3}(?:стать[яиюеёй]\w*|лекци\w*|лекцию|учебник\w*|"
            r"article|paper|lecture|textbook)\b", normalized
        ) is not None
        if not negated and not sequenced and not content_request:
            dominated = {name for item in candidates for name in item.get("dominates", [])}
            candidates = [item for item in candidates if item["id"] not in dominated]
        if candidates:
            status = "needs_interpretation" if negated else (
                "multiple_intents" if len(candidates) > 1 else "matched"
            )
        else:
            status = "fallback"
    candidates = sorted(candidates, key=lambda item: (-item["priority"], item["id"]))
    ids = {item["id"] for item in candidates}
    profiles = [
        item for item in catalog["profiles"]
        if ids.intersection(item["route_ids"]) and matches(item, normalized)
    ]
    return {
        "status": status,
        "advisory_only": True,
        "routes": [
            {key: item[key] for key in ("id", "title", "entry", "agent", "boundary")}
            for item in candidates
        ],
        "profiles": [
            {key: item[key] for key in ("id", "title", "entry", "skills", "agent")}
            for item in profiles
        ],
        "fallback": catalog["fallback"] if not candidates else None,
        "next_action": (
            "Interpret the whole request; honor explicit skills and local instructions. "
            "Read only the relevant entry and profile. Split distinct requested outputs. "
            "This command neither runs agents nor grants permissions."
        ),
    }


def validate(catalog: dict, root: Path = ROOT) -> list[str]:
    errors = []
    root = root.resolve()
    routes = catalog.get("routes", [])
    profiles = catalog.get("profiles", [])
    ids = [item.get("id") for item in routes]
    profile_ids = [item.get("id") for item in profiles]
    if len(ids) != len(set(ids)) or not all(ids):
        errors.append("Route IDs must be present and unique")
    if len(profile_ids) != len(set(profile_ids)) or not all(profile_ids):
        errors.append("Profile IDs must be present and unique")

    def check_path(relative: str, label: str):
        path = root / relative
        try:
            path.resolve().relative_to(root)
        except ValueError:
            errors.append(f"{label}: path escapes repository")
            return
        if not path.is_file():
            errors.append(f"{label}: missing {relative}")

    for item in routes + profiles:
        label = item.get("id", "<missing>")
        for field in ("title", "entry", "patterns"):
            if not item.get(field):
                errors.append(f"{label}: missing {field}")
        check_path(item.get("entry", ""), label)
        if item.get("agent"):
            check_path(f"agents/{item['agent']}.md", label)
        for pattern in item.get("patterns", []):
            try:
                re.compile(pattern)
            except re.error as error:
                errors.append(f"{label}: invalid pattern {error}")
    for item in routes:
        if not isinstance(item.get("priority"), int):
            errors.append(f"{item['id']}: priority must be an integer")
        if "agent" not in item:
            errors.append(f"{item['id']}: agent must be explicit (null when chosen downstream)")
        for other in item.get("dominates", []):
            if other not in ids or other == item["id"]:
                errors.append(f"{item['id']}: invalid dominated route {other}")
        for field in ("intent", "boundary", "examples"):
            if not item.get(field):
                errors.append(f"{item['id']}: missing {field}")
    for item in profiles:
        if not item.get("route_ids") or not set(item["route_ids"]).issubset(ids):
            errors.append(f"{item['id']}: unknown or missing route_ids")
        for skill in item.get("skills", []):
            check_path(f".agents/skills/{skill}/SKILL.md", item["id"])
        if not item.get("skills"):
            errors.append(f"{item['id']}: missing entry skills")
    fallback = catalog.get("fallback", {})
    if not fallback.get("id") or not fallback.get("instruction"):
        errors.append("Fallback must identify the ordinary-capability route and its boundary")

    graph = {item["id"]: item.get("dominates", []) for item in routes}
    visiting, visited = set(), set()

    def visit(node):
        if node in visiting:
            errors.append("Route dominance cycle")
            return
        if node in visited:
            return
        visiting.add(node)
        for other in graph.get(node, []):
            visit(other)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    return errors


def render_index(catalog: dict) -> str:
    tick = chr(96)
    lines = [
        "# Task navigation / Навигация по задачам",
        "",
        "Generated from catalog/tasks.json by scripts/task_catalog.py render. Change the catalog, then regenerate this page.",
        "",
        "## Start from the requested result",
        "",
        "Read the user's current request and project instructions. Choose the workflow by the requested deliverable; then choose a domain profile. Read metadata first and only the selected skill bodies. A request to make a lecture is a lecture task; a request to design agents for lectures is agent-system design.",
        "",
        "Explicit user-selected skills and established project roles take precedence. For several outputs, make a short dependency plan and route each output separately. Never load the whole catalog or launch every listed agent.",
        "",
        "| Requested work | Entry | Parent / specialist | Boundary |",
        "|---|---|---|---|",
    ]
    for item in catalog["routes"]:
        agent = item["agent"] or "Selected by the focused workflow"
        lines.append(
            f"| {item['title']} | [{item['id']}]({item['entry']}) | {agent} | {item['boundary']} |"
        )
    lines.extend([
        "",
        "## Domain and stack profiles",
        "",
        "A subject word alone does not select a workflow. A meteorology lecture uses the lecture profile; an operational weather map uses the workstation profile. A DOCX article is not a document-workbench UI. Unknown tasks use the metadata fallback below.",
        "",
        "| Profile | Use with | Entry skills | Lead role |",
        "|---|---|---|---|",
    ])
    for item in catalog["profiles"]:
        lines.append(
            f"| [{item['title']}]({item['entry']}) | {', '.join(item['route_ids'])} | "
            f"{', '.join(item['skills'])} | {item['agent'] or 'Focused workflow'} |"
        )
    lines.extend([
        "",
        "## URL, checkout and native agents",
        "",
        "When the user supplies only this repository URL, read README.md, this page, the selected SKILL.md and the named canonical role in agents/. Reading a URL does not install anything. Use actual delegation tools only when available; otherwise carry out the permitted sequential work and label any missing independent review.",
        "",
        "When this repository is opened as a project, Codex uses .agents/skills and .codex/agents. Antigravity uses .agents/skills and .agents/agents.json, which points to integrations/antigravity/agents. Platform setup and capability limits are described in integrations/README.md. The inherited runtime controls tools, permissions and models.",
        "",
        "The parent owns user dialogue and synthesis. A child receives the task, versioned inputs, relevant skill/role, output path, criteria, permissions and stop conditions. Use a separate context for substantive review. A role name or simulated dialogue is not independent execution.",
        "",
        "## No matching specialized workflow",
        "",
        catalog["fallback"]["instruction"],
        "",
        "Scientific articles, regulations and textbooks have their own document routes. Select only the entry skill for the requested genre from the shared professional-documents profile; do not load all of its skills. Unsupported outputs still use the fallback. Distinguish missing domain instructions from a missing tool or source.",
        "",
        "## Local navigation commands",
        "",
        tick * 3 + "bash",
        "bin/ai-skills list tasks",
        'bin/ai-skills route "Делай лекцию об устойчивости атмосферы" --json',
        "bin/ai-skills list profiles",
        tick * 3,
        "",
        "The route command is a read-only keyword shortlist. Negation, mixed intents and unfamiliar wording require the parent to interpret the actual request; its output is neither a permission grant nor an automatic agent launch.",
        "",
        "## Add another task family",
        "",
        "1. Define a genuine output and a focused entry skill; reuse existing roles when their outputs fit.",
        "2. Add its route and optional profile to catalog/tasks.json, with positive examples and a clear boundary.",
        "3. Register skill metadata and canonical roles, keep platform adapters in parity, and regenerate TASKS.md.",
        "4. Add positive, negative and overlap cases to routing validation; test fresh-context behavior as well as path integrity.",
        "5. Preserve project-local authority, existing routes and honest readiness claims.",
        "",
    ])
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list")
    listing.add_argument("kind", choices=["tasks", "profiles"])
    routing = sub.add_parser("route")
    routing.add_argument("query", nargs="*")
    routing.add_argument("--task-id")
    routing.add_argument("--json", action="store_true")
    rendering = sub.add_parser("render")
    rendering.add_argument("--write", action="store_true")
    checking = sub.add_parser("validate")
    checking.add_argument("--check-index", action="store_true")
    args = parser.parse_args(argv)
    try:
        catalog = load_catalog()
        if args.command == "list":
            for item in catalog["routes" if args.kind == "tasks" else "profiles"]:
                print(f"{item['id']:<26} {item['entry']:<62} {item['title']}")
        elif args.command == "route":
            if not args.query and not args.task_id:
                parser.error("route needs a request or --task-id")
            result = discover(" ".join(args.query), catalog, args.task_id)
            if args.json:
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print(f"Advisory routing status: {result['status']}")
                for item in result["routes"] + result["profiles"]:
                    print(f"{item['id']}: {item['entry']}")
                if result["fallback"]:
                    print(result["fallback"]["instruction"])
        elif args.command == "render":
            result = render_index(catalog)
            if args.write:
                (ROOT / "TASKS.md").write_text(result, encoding="utf-8")
            else:
                print(result, end="")
        else:
            errors = validate(catalog)
            if args.check_index:
                path = ROOT / "TASKS.md"
                if not path.is_file() or path.read_text(encoding="utf-8") != render_index(catalog):
                    errors.append("TASKS.md is missing or stale; run task_catalog.py render --write")
            for error in errors:
                print(error, file=sys.stderr)
            if errors:
                return 1
            print("Task/profile catalog paths and navigation index are valid.")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Catalog error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
