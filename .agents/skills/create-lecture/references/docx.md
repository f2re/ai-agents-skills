# DOCX production

Use an available document-authoring skill or runtime when suitable, while preserving the approved concept and review contracts. The portable helper uses Python 3.9+ and an installed Pandoc supporting `--fail-if-warnings`.

```bash
python3 .agents/skills/create-lecture/scripts/export_docx.py \
  lectures/example/lecture.md lectures/example/lecture.docx \
  --concept lectures/example/CONCEPT.md \
  --approval lectures/example/concept-approval.json
```

Supply `--reference-doc` for an approved Word template. Existing outputs require `--overwrite`; a failed export preserves the old file. The approval receipt must reference an actual human decision and the unchanged concept hash. The helper checks consistency, not the identity or truth of that decision.

Use native Markdown headings, tables, links and footnotes. Use `$...$` and `$$...$$` for math; Pandoc converts supported formulas to native Office Math. Raw HTML/TeX blocks are rejected because they may disappear in Word conversion. Materialize authorized images locally with provenance before export. Remote image URLs are rejected rather than silently fetched. The helper checks the input AST, conversion warnings, native math and embedded image references. It does not validate scientific meaning.

Missing Python/Pandoc or unsupported formulas/images are explicit blockers. Never rename plain text to .docx, drop math, or substitute an inaccurate equation image without disclosure.

After conversion render the DOCX through Word, LibreOffice or the host document workflow and inspect every page, including equations, tables, image cropping, captions, page breaks and references. Keep the editable DOCX. Do not claim compliance with an institution's template or standard unless actually supplied and checked. Record the source and DOCX hashes, rendering tool, inspected pages and limitations in the internal review. If no visual renderer is available, mark visual review `unverified`; export success alone does not make the file ready for acceptance. Intermediate renders remain internal unless requested.
