#!/usr/bin/env python3
"""Export an approved lecture with native math; consistency checks are not consent authentication."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import zipfile


class ExportError(ValueError):
    pass


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ExportError(message)


def approval_check(concept, approval):
    require(concept.is_file(), f"Missing concept: {concept}")
    require(approval.is_file(), f"Missing approval receipt: {approval}")
    try:
        receipt = json.loads(approval.read_text(encoding="utf-8"))
    except (ValueError, OSError) as error:
        raise ExportError(f"Cannot read approval receipt: {error}") from error
    require(isinstance(receipt, dict), "Approval receipt must be an object")
    require(receipt.get("kind") == "concept_approval", "Receipt kind must be concept_approval")
    require(receipt.get("decision") == "approved", "Concept approval is pending or not approved")
    for field in ("decision_owner", "evidence_reference"):
        value = receipt.get(field)
        require(isinstance(value, str) and value.strip(), f"Approval needs {field}")
    require(receipt.get("concept_sha256") == sha256(concept),
            "Concept changed or approval hash is missing; obtain a decision for this version")
    return receipt


def run(command, cwd, input_text=None):
    try:
        result = subprocess.run(command, cwd=cwd, input=input_text, text=True,
                                capture_output=True, check=False)
    except OSError as error:
        raise ExportError(f"Cannot execute Pandoc: {error}") from error
    require(result.returncode == 0,
            f"Pandoc failed ({result.returncode}): {result.stderr.strip()}")
    # A converter warning can indicate lost mathematics or an unavailable asset.
    require(not result.stderr.strip(), f"Pandoc reported a warning: {result.stderr.strip()}")
    return result.stdout


def source_counts(node, source_dir):
    counts = {"math": 0, "images": 0}

    def walk(value):
        if isinstance(value, dict):
            require(value.get("t") not in ("RawInline", "RawBlock"),
                    "Raw markup is not supported; use native Markdown and math so content cannot silently disappear")
            if value.get("t") == "Math":
                counts["math"] += 1
            elif value.get("t") == "Image":
                target = value["c"][-1][0]
                url = urlsplit(target)
                require(not url.scheme and not url.netloc,
                        f"Image must be a materialized local file: {target}")
                image_path = (source_dir / unquote(url.path)).resolve()
                try:
                    image_path.relative_to(source_dir)
                except ValueError as error:
                    raise ExportError(f"Image must stay inside the lecture directory: {target}") from error
                require(image_path.is_file(), f"Missing image: {target}")
                counts["images"] += 1
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(node)
    return counts


def docx_counts(path):
    namespace = {
        "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    }
    result = {"math": 0, "images": 0, "media_files": 0}
    try:
        with zipfile.ZipFile(path) as archive:
            require("word/document.xml" in archive.namelist(), "Output is not a Word document")
            result["media_files"] = sum(name.startswith("word/media/") for name in archive.namelist())
            # Header/template content cannot hide missing lecture-body equations.
            for name in ("word/document.xml", "word/footnotes.xml", "word/endnotes.xml"):
                if name not in archive.namelist():
                    continue
                document = ET.fromstring(archive.read(name))
                result["math"] += len(document.findall(".//m:oMath", namespace))
                for image in document.findall(".//a:blip", namespace):
                    require(image.get("{" + namespace["r"] + "}embed"),
                            "DOCX contains an unembedded image")
                    result["images"] += 1
    except (zipfile.BadZipFile, ET.ParseError) as error:
        raise ExportError(f"Invalid DOCX: {error}") from error
    return result


def export(args):
    source = args.source.resolve()
    output = args.output.resolve()
    concept = args.concept.resolve()
    approval = args.approval.resolve()
    require(source.is_file(), f"Missing Markdown source: {source}")
    require(output.suffix.lower() == ".docx", "Output must use .docx")
    require(source != output, "Source and output must differ")
    require(not output.exists() or args.overwrite, "Output exists; pass --overwrite to replace it")
    receipt = approval_check(concept, approval)
    source_hash = sha256(source)
    pandoc = shutil.which(args.pandoc)
    require(pandoc, "Pandoc is unavailable; install Pandoc, then rerun. No DOCX was written.")
    reference = args.reference_doc.resolve() if args.reference_doc else None
    if reference:
        require(reference.is_file(), f"Missing Word reference template: {reference}")
        require(reference != output, "Reference template and output must differ")
    ast_text = run([pandoc, str(source), "--from=markdown+tex_math_dollars", "--to=json",
                    "--fail-if-warnings"], source.parent)
    try:
        ast = json.loads(ast_text)
    except ValueError as error:
        raise ExportError("Pandoc did not return a valid document AST") from error
    expected = source_counts(ast, source.parent)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lecture-export-", dir=output.parent) as temporary:
        candidate = Path(temporary) / "lecture.docx"
        command = [pandoc, "--from=json", "--to=docx", "--standalone", "--fail-if-warnings",
                   "--resource-path=" + str(source.parent), "--output=" + str(candidate)]
        if reference:
            command.append("--reference-doc=" + str(reference))
        run(command, source.parent, ast_text)
        actual = docx_counts(candidate)
        for kind in ("math", "images"):
            require(actual[kind] >= expected[kind],
                    f"Conversion lost {kind}: expected {expected[kind]}, found {actual[kind]}")
        require(not expected["images"] or actual["media_files"] > 0, "Images were not embedded")
        # Check again after conversion: a failed or concurrently stale export must not replace a file.
        approval_check(concept, approval)
        require(sha256(source) == source_hash, "Markdown source changed during conversion; retry its current version")
        require(not output.exists() or args.overwrite, "Output appeared during export; refusing overwrite")
        os.replace(candidate, output)
    return {
        "status": "exported_requires_review", "source": str(source), "output": str(output),
        "source_sha256": source_hash, "output_sha256": sha256(output),
        "concept_sha256": receipt["concept_sha256"], "source_elements": expected,
        "docx_elements": actual, "approval_check": "record_consistency_only",
        "requires_visual_review": True, "requires_scientific_review": True,
        "ready_for_user_acceptance": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--concept", type=Path, required=True)
    parser.add_argument("--approval", type=Path, required=True)
    parser.add_argument("--reference-doc", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--pandoc", default="pandoc")
    args = parser.parse_args()
    try:
        report = export(args)
    except (ExportError, OSError) as error:
        print(f"Export blocked: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
