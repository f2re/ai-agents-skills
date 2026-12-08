# Domain and Stack Profiles

`ai-agents-skills` separates task workflows from domain and stack profiles. Choose the requested result through [`TASKS.md`](../TASKS.md), then select a matching profile. The canonical profile metadata lives in [`catalog/tasks.json`](../catalog/tasks.json). Project-local `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `DESIGN.md`, local skills and local agents remain authoritative.

## Available profiles

| Profile | Location | Target stack / domain | Primary entry skill |
|---|---|---|---|
| **Meteorology Lectures** | [`profiles/meteorology-lectures/`](meteorology-lectures/README.md) | Conceptual lectures for meteorological education, adapted to the audience; full DOCX text | `create-lecture` + `meteorology-lecture` |
| **Professional Documents** | [`profiles/professional-documents/`](professional-documents/README.md) | Research articles, regulations/instructions and textbooks; optional PMC checklist and chosen journal profiles | `create-research-article` / `create-regulation` / `create-textbook` |
| **Qt Desktop UI** | [`profiles/qt-desktop-ui/`](qt-desktop-ui/README.md) | Native Qt Widgets / QML / C++ desktop applications | `qt-ui-ux-flows` + `qt-cpp-design-system` |
| **Meteorological Workstation** | [`profiles/meteo-workstation/`](meteo-workstation/README.md) | Operational weather workstations, radar/satellite timelines, Qwt scientific plots and offline WebUI maps | `meteo-operational-flows` + `meteorologist-workstation-ux` |
| **Docomator** | [`docs/docomator-ui-profile.md`](../docs/docomator-ui-profile.md) | Document automation workbench on offline HTML/CSS/JavaScript | `document-workstation-ux` + `offline-web-interface-engineering` |
| **Kafedra Planner** | [`profiles/kafedra-planner/`](kafedra-planner/README.md) | Department document, plan, assignment and calendar workspace | `kafedra-workspace-orchestrator` |

## Stack and domain boundaries

Select the workflow before interpreting subject words. A lecture about atmospheric convection uses `meteorology-lectures`; an operational weather interface uses `meteo-workstation`; a scientific weather article uses `create-research-article` and the professional-document profile; the PMC checklist is added only when the subject matches. Department use alone does not select the Kafedra application profile, and DOCX output alone does not select document-workbench UI skills.

1. **Do not cross-contaminate stacks.** Never implement a web document workbench with Qt Widgets metaphors, and never imitate React/Tailwind patterns in native Qt/C++.
2. **Do not cross-contaminate domains.** Do not bring meteorological time/map metaphors into document workflows, and do not flatten scientific provenance in operational weather tools.
3. **Allowed cross-profile composition:** an operational meteorological product delivered over an offline browser UI (for example OpenLayers/WebGL2/Canvas2D maps in an offline workstation) intentionally combines `profiles/meteo-workstation/` domain flows with `offline-web-interface-engineering`.
4. **Local authority wins:** if a repository defines `DESIGN.md`, GRACE contracts, or specialized domain validators (such as meteorological physics/telegram validation), those constraints override generic profile defaults.

## Meteorology lecture contract

The lecture profile records the agreed 90-minute baseline, main explanation plus deeper mathematical layer, source checks and DOCX output. The user agrees the central idea, learning outcomes and plan before full drafting, then personally accepts the final text. Research, authorship and review proceed autonomously between those points within the agreed concept. See the profile's [SYSTEM.md](meteorology-lectures/SYSTEM.md), [RUNBOOK.md](meteorology-lectures/RUNBOOK.md) and [system-spec.json](meteorology-lectures/system-spec.json) for the working contract and its current state.
