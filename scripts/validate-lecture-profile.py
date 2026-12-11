#!/usr/bin/env python3
"""Check the lecture contract and synthetic DOCX export cases, not live agent quality."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
import zlib


ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "profiles/meteorology-lectures"
EXPORTER = ROOT / ".agents/skills/create-lecture/scripts/export_docx.py"


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def run(args):
    return subprocess.run(args, cwd=ROOT, text=True, capture_output=True, check=False)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def png(path):
    # A real, self-created raster fixture; no image library or remote asset is required.
    width, height = 120, 60

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    rows = b"".join(b"\x00" + bytes((30, 100, 160)) * width for _ in range(height))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", width, height, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def structural_checks():
    command = [sys.executable, str(ROOT / ".agents/skills/build-agent-system/scripts/validate_spec.py"),
               str(PROFILE / "system-spec.json"), "--ready"]
    result = run(command)
    check(result.returncode == 0, "Contract check failed:\n" + result.stdout + result.stderr)
    print("PASS: complete schema-v3 contract, subject model and referenced local artifacts")
    pilot = PROFILE / "examples/stability-convection"
    state = json.loads((pilot / "state.json").read_text(encoding="utf-8"))
    check(state["stage"] == "pending_concept_approval" and not state["lecture_created"],
          "Repository pilot must remain pending actual human approval")
    check(not (pilot / "lecture.md").exists() and not (pilot / "lecture.docx").exists(),
          "A full pilot lecture must not be committed before approval")
    check(state.get("approval_evidence") is None, "Do not create approval evidence for the repository pilot")
    print("PASS: pilot has no claimed approval or full lecture")


def export_checks(require_pandoc):
    available = shutil.which("pandoc") is not None
    if require_pandoc:
        check(available, "Pandoc is required by --require-pandoc but is unavailable")
    with tempfile.TemporaryDirectory(prefix="lecture-profile-check-", dir=ROOT) as folder:
        work = Path(folder)
        source = work / "fixture.md"
        concept = work / "CONCEPT.md"
        approval = work / "approval.json"
        output = work / "fixture.docx"
        concept.write_text("# Synthetic export fixture\nNot a user lecture or real approval.\n", encoding="utf-8")
        original = ("# Проверка структуры\n\nСинтетический тест конвертации, не лекция. "
                    "Встроенная формула $a^2+b^2=c^2$.\n\n"
                    "$$x=\\frac{a}{b}$$\n\n"
                    "![Созданный для теста прямоугольник](fixture.png)\n\n"
                    "| Поле | Значение |\n|---|---|\n| Назначение | Тест |\n")
        source.write_text(original, encoding="utf-8")
        png(work / "fixture.png")
        receipt = {"kind": "concept_approval", "decision": "approved", "decision_owner": "synthetic test owner",
                   "evidence_reference": "synthetic fixture; not actual human authorization",
                   "concept_sha256": digest(concept)}

        def save_receipt(value=None):
            approval.write_text(json.dumps(receipt if value is None else value), encoding="utf-8")

        def export(extra=()):
            return run([sys.executable, str(EXPORTER), str(source), str(output), "--concept", str(concept),
                        "--approval", str(approval), *extra])

        save_receipt()
        missing = export(["--pandoc", "lecture-test-deliberately-missing-pandoc"])
        check(missing.returncode != 0 and "Pandoc is unavailable" in missing.stderr and not output.exists(),
              "Missing dependency must be explicit and must not produce a fake DOCX")
        print("PASS: missing Pandoc is an explicit blocker")
        if not available:
            print("SKIP: actual DOCX conversion cases; Pandoc unavailable (use --require-pandoc in CI)")
            return

        result = export()
        check(result.returncode == 0, "Valid fixture failed: " + result.stderr)
        report = json.loads(result.stdout)
        check(report["source_elements"] == {"math": 2, "images": 1}, "Fixture parsing lost source elements")
        check(report["docx_elements"]["math"] >= 2 and report["docx_elements"]["images"] >= 1,
              "Native equations/images were not preserved")
        check(report["requires_visual_review"] and not report["ready_for_user_acceptance"],
              "Export must not claim reviewed lecture readiness")
        check(report["source_sha256"] == digest(source) and report["output_sha256"] == digest(output),
              "Export report must bind actual artifact versions")
        with zipfile.ZipFile(output) as archive:
            xml = ET.fromstring(archive.read("word/document.xml"))
            ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
            styles = [node.get("{" + ns["w"] + "}val") for node in xml.findall(".//w:pStyle", ns)]
            check("Heading1" in styles, "Heading must remain a native Word heading")
            check(xml.find(".//w:tbl", ns) is not None, "Table must remain a native Word table")
            check("Синтетический" in "".join(xml.itertext()), "Unicode lecture text was not preserved")
        old_digest = digest(output)
        print("PASS: real Pandoc DOCX preserves native equations, image, heading, table and Unicode")

        def blocked(label, fragment, extra=("--overwrite",)):
            outcome = export(extra)
            check(outcome.returncode != 0 and fragment in outcome.stderr,
                  label + " was not rejected as expected: " + outcome.stdout + outcome.stderr)
            check(digest(output) == old_digest, label + " damaged the existing DOCX")
            print("PASS: " + label + "; existing DOCX preserved")

        blocked("unrequested overwrite", "Output exists", ())
        save_receipt({**receipt, "decision": "pending"})
        blocked("pending approval", "approval is pending")
        save_receipt({**receipt, "evidence_reference": ""})
        blocked("missing approval provenance", "evidence_reference")
        save_receipt()
        concept.write_text("# Changed synthetic concept\n", encoding="utf-8")
        blocked("stale concept approval", "Concept changed")
        concept.write_text("# Synthetic export fixture\nNot a user lecture or real approval.\n", encoding="utf-8")
        source.write_text(original.replace("fixture.png", "missing.png"), encoding="utf-8")
        blocked("missing local image", "Missing image")
        source.write_text(original.replace("fixture.png", "https://example.invalid/image.png"), encoding="utf-8")
        blocked("unmaterialized remote image", "materialized local file")
        source.write_text(original.replace("fixture.png", "../outside.png"), encoding="utf-8")
        blocked("image outside lecture directory", "stay inside the lecture directory")
        source.write_text(original + "\n$$\\deliberatelyUnsupportedMathCommand{x}$$\n", encoding="utf-8")
        blocked("unsupported mathematics", "Pandoc failed")
        source.write_text(original + "\n<custom>Raw content with unsupported rendering</custom>\n", encoding="utf-8")
        blocked("raw markup that could disappear", "Raw markup is not supported")
        print("NOTE: synthetic conversion checks do not authenticate consent, review scientific content, or inspect layout")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-pandoc", action="store_true", help="Fail instead of skipping actual conversion cases")
    args = parser.parse_args()
    try:
        structural_checks()
        export_checks(args.require_pandoc)
    except (AssertionError, OSError, ValueError) as error:
        print("FAIL: " + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
