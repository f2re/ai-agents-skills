#!/usr/bin/env python3
"""Check native agent discovery and mirror Codex adapters (Python 3.11+).

Run --write after editing integrations/codex/agents; run --check in validation.
Mirrors retain the canonical managed marker and are byte-identical physical files.
Only marked mirrors may be replaced or removed; unrelated native files survive.
Antigravity's manifest is read-only: this package supports path-only entries for
physical directories under integrations/ inside the repository. Extra entries
may supply custom agents; their metadata and names are checked, not rewritten.
Host manifest filters/inheritance need a checker extension; they are not ignored.
Required frontmatter scalars support plain, quoted, and |/> block values; other
frontmatter options are not schema-checked by this dependency-free checker.
This checks package wiring, not whether a host actually discovers or spawns agents.
"""

import argparse
import json
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
MARKER = b"# AI Agents Skills managed agent"
REQUIRED = ("name", "description", "developer_instructions")
ANTIGRAVITY = "integrations/antigravity/agents"


class InvalidNativeAgents(ValueError):
    """An invalid adapter or unsafe/drifting mirror set."""


def managed(body):
    return body.split(b"\n", 1)[0].rstrip(b"\r") == MARKER


def read_adapter(path):
    if path.is_symlink() or not path.is_file():
        raise InvalidNativeAgents(f"Expected a physical TOML file: {path}")
    return path.read_bytes()


def agent_name(body, path):
    try:
        data = tomllib.loads(body.decode("utf-8"))
    except (UnicodeError, tomllib.TOMLDecodeError) as exc:
        raise InvalidNativeAgents(f"Invalid TOML in {path}: {exc}") from exc
    for field in REQUIRED:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise InvalidNativeAgents(f"{path}: {field} must be a nonempty string")
    return data["name"]


def physical(root, relative, *, directory=False):
    """Reject traversal and symlinks before reading a repository-owned path."""
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts or "\\" in str(relative):
        raise InvalidNativeAgents(f"Expected an in-repository relative path: {relative}")
    current = root
    for part in path.parts:
        current = current / part
        if current.is_symlink():
            raise InvalidNativeAgents(f"Expected a physical path, found symlink: {current}")
    valid = current.is_dir() if directory else current.is_file()
    if not valid:
        raise InvalidNativeAgents(f"Missing physical {'directory' if directory else 'file'}: {current}")
    return current


def markdown_agents(root, directory):
    """Match the host's one-level <name>.md or <name>/agent.md discovery."""
    found = {}
    for child in sorted(directory.iterdir()):
        if child.is_symlink():
            raise InvalidNativeAgents(f"Expected a physical path, found symlink: {child}")
        if child.is_dir():
            candidate, role = child / "agent.md", child.name
            if not candidate.exists():
                continue
        elif child.suffix == ".md" and child.name.lower() != "readme.md":
            candidate, role = child, child.stem
        else:
            continue
        if role in found:
            raise InvalidNativeAgents(f"Duplicate Antigravity adapter filename: {role}")
        found[role] = physical(root, candidate.relative_to(root))
    return found


def frontmatter_name(path):
    """Validate the package's required scalar metadata, not the whole host schema."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise InvalidNativeAgents(f"Missing YAML frontmatter delimiters: {path}")
    header = lines[1:lines.index("---", 1)]
    fields = {}
    for index, line in enumerate(header):
        match = re.fullmatch(r"(name|description|subagent):\s*(.*)", line)
        if not match:
            continue
        key, raw = match.groups()
        if key in fields:
            raise InvalidNativeAgents(f"Duplicate frontmatter field {key}: {path}")
        if key == "subagent":
            fields[key] = re.split(r"\s+#", raw, maxsplit=1)[0].strip().lower() == "true"
            continue
        try:
            if raw.startswith('"'):
                value, end = json.JSONDecoder().raw_decode(raw)
                if raw[end:].strip() and not raw[end:].lstrip().startswith("#"):
                    raise ValueError("unexpected text after quoted scalar")
            elif raw.startswith("'"):
                quoted = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", raw)
                if not quoted:
                    raise ValueError("invalid single-quoted scalar")
                value = quoted[1].replace("''", "'")
            elif re.fullmatch(r"[|>][-+]?(?:\s+#.*)?", raw):
                block = []
                for following in header[index + 1:]:
                    if following and not following[0].isspace():
                        break
                    block.append(following.strip())
                value = (" " if raw[0] == ">" else "\n").join(block)
            else:
                value = re.split(r"\s+#", raw, maxsplit=1)[0].strip()
                nonstrings = {"null", "~", "true", "false", ".inf", "-.inf", "+.inf", ".nan"}
                if (not value or value[0] in "[{&*!|>#" or ": " in value
                        or value.lower() in nonstrings
                        or re.fullmatch(r"[-+]?(?:\d[\d_]*(?:\.\d*)?(?:[eE][-+]?\d+)?|\.\d+|0[xob][0-9a-fA-F_]+)", value)):
                    raise ValueError("use a nonempty string scalar")
        except ValueError as exc:
            raise InvalidNativeAgents(f"Invalid required frontmatter field {key} in {path}: {exc}") from exc
        if not isinstance(value, str) or not value.strip():
            raise InvalidNativeAgents(f"{path}: {key} must be a nonempty string")
        fields[key] = value.strip()
    for key in ("name", "description"):
        if key not in fields:
            raise InvalidNativeAgents(f"{path}: required frontmatter field {key} is missing")
    if fields.get("subagent") is not True:
        raise InvalidNativeAgents(f"{path}: subagent must be the boolean true")
    return fields["name"]


def validate_antigravity(root):
    """Check manifest discovery, canonical role coverage, and all discovered names."""
    root = Path(root)
    manifest = physical(root, ".agents/agents.json")
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (ValueError, UnicodeError) as exc:
        raise InvalidNativeAgents(f"Invalid Antigravity manifest: {manifest}: {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"entries"} or not isinstance(data["entries"], list) or not data["entries"]:
        raise InvalidNativeAgents("Antigravity manifest requires a nonempty entries list; only path-only entries are supported")
    directories = []
    for entry in data["entries"]:
        if (not isinstance(entry, dict) or set(entry) != {"path"}
                or not isinstance(entry["path"], str) or not entry["path"].strip()
                or Path(entry["path"]).parts[:1] != ("integrations",)):
            raise InvalidNativeAgents("Antigravity entries must contain only a relative path under integrations/")
        directory = physical(root, entry["path"], directory=True)
        if directory in directories:
            raise InvalidNativeAgents(f"Duplicate Antigravity manifest path: {entry['path']}")
        directories.append(directory)
    canonical = physical(root, ANTIGRAVITY, directory=True)
    if canonical not in directories:
        raise InvalidNativeAgents(f"Antigravity manifest does not discover canonical directory: {ANTIGRAVITY}")

    prompt_dir = physical(root, "agents", directory=True)
    prompt_roles = {physical(root, path.relative_to(root)).stem for path in prompt_dir.glob("*.md")
                    if path.name.lower() != "readme.md"}
    codex_roles = {path.stem for path in (root / "integrations/codex/agents").glob("*.toml")}
    canonical_roles = set(markdown_agents(root, canonical))
    for label, roles in (("Codex", codex_roles), ("Antigravity", canonical_roles)):
        if not prompt_roles or roles != prompt_roles:
            raise InvalidNativeAgents(f"Canonical {label} role set differs from agents/*.md: "
                                      f"missing={sorted(prompt_roles - roles)}, extra={sorted(roles - prompt_roles)}")
    names = {}
    for directory in directories:
        for path in markdown_agents(root, directory).values():
            name = frontmatter_name(path)
            if name in names:
                raise InvalidNativeAgents(f"Duplicate Antigravity native name {name!r}: {names[name]} and {path}")
            names[name] = path
    return len(canonical_roles)


def sync(root, *, write=False):
    """Preflight the complete set before changing any managed mirror."""
    root = Path(root)
    source = root / "integrations/codex/agents"
    native = root / ".codex/agents"
    for directory in (source, native.parent, native):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            raise InvalidNativeAgents(f"Expected a physical directory: {directory}")

    expected = {}
    names = {}

    def register(body, path):
        name = agent_name(body, path)
        if name in names:
            raise InvalidNativeAgents(f"Duplicate native name {name!r}: {names[name]} and {path}")
        names[name] = path

    for path in sorted(source.glob("*.toml")):
        body = read_adapter(path)
        if not managed(body):
            raise InvalidNativeAgents(f"Canonical adapter lacks managed marker: {path}")
        register(body, path)
        expected[path.name] = body
    if not expected:
        raise InvalidNativeAgents(f"No canonical adapters found in {source}; refusing to clear mirrors")
    validate_antigravity(root)

    current = {path.name: read_adapter(path) for path in sorted(native.glob("*.toml"))}
    stale = []
    for filename, body in current.items():
        path = native / filename
        if filename in expected:
            if not managed(body):
                raise InvalidNativeAgents(f"Unmanaged collision; preserve or move this file explicitly: {path}")
        elif managed(body):
            stale.append(filename)
        else:
            register(body, path)

    missing = sorted(expected.keys() - current.keys())
    drifted = sorted(name for name in expected.keys() & current.keys() if expected[name] != current[name])
    problems = ([f"Missing mirror: {native / name}" for name in missing]
                + [f"Mirror differs from canonical adapter: {native / name}" for name in drifted]
                + [f"Stale managed mirror: {native / name}" for name in stale])
    if problems and not write:
        raise InvalidNativeAgents("\n".join(problems))

    if write:
        native.mkdir(parents=True, exist_ok=True)
        for name in missing + drifted:
            (native / name).write_bytes(expected[name])
        for name in stale:
            (native / name).unlink()
    return len(expected), missing + drifted, stale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Validate manifest/roles and exact Codex mirrors; write nothing")
    mode.add_argument("--write", action="store_true", help="Validate manifest/roles, then update managed Codex mirrors; never edit the manifest")
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root (default: this script's repository)")
    args = parser.parse_args()
    try:
        count, updated, removed = sync(args.root, write=args.write)
    except (InvalidNativeAgents, OSError, UnicodeError) as exc:
        print(f"Native adapter check failed: {exc}", file=sys.stderr)
        return 1
    if args.write:
        print(f"Codex mirrors: {count} canonical adapters; {len(updated)} written, {len(removed)} stale removed.")
    else:
        print(f"Codex mirrors: {count} canonical adapters; names, TOML, and exact bytes verified.")
    print("Antigravity manifest: canonical role coverage, required frontmatter, and unique names verified.")
    print("Static package check only; host discovery and agent execution are not tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
