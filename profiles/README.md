# Domain and Stack Profiles

`ai-agents-skills` separates reusable interaction principles from domain and stack profiles. Select only the profile that matches the actual project stack and operational domain; project-local `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `DESIGN.md`, local skills and local agents remain authoritative.

## Available profiles

| Profile | Location | Target stack / domain | Primary entry skill |
|---|---|---|---|
| **Qt Desktop UI** | [`profiles/qt-desktop-ui/`](qt-desktop-ui/README.md) | Native Qt Widgets / QML / C++ desktop applications | `qt-ui-ux-flows` + `qt-cpp-design-system` |
| **Meteorological Workstation** | [`profiles/meteo-workstation/`](meteo-workstation/README.md) | Operational weather workstations, radar/satellite timelines, Qwt scientific plots and offline WebUI maps | `meteo-operational-flows` + `meteorologist-workstation-ux` |
| **Docomator** | [`docs/docomator-ui-profile.md`](../docs/docomator-ui-profile.md) | Document automation workbench on offline HTML/CSS/JavaScript | `document-workstation-ux` + `offline-web-interface-engineering` |
| **Kafedra Planner** | [`profiles/kafedra-planner/`](kafedra-planner/README.md) | Department document, plan, assignment and calendar workspace | `kafedra-workspace-orchestrator` |

## Stack and domain boundaries

1. **Do not cross-contaminate stacks.** Never implement a web document workbench with Qt Widgets metaphors, and never imitate React/Tailwind patterns in native Qt/C++.
2. **Do not cross-contaminate domains.** Do not bring meteorological time/map metaphors into document workflows, and do not flatten scientific provenance in operational weather tools.
3. **Allowed cross-profile composition:** an operational meteorological product delivered over an offline browser UI (for example OpenLayers/WebGL2/Canvas2D maps in an offline workstation) intentionally combines `profiles/meteo-workstation/` domain flows with `offline-web-interface-engineering`.
4. **Local authority wins:** if a repository defines `DESIGN.md`, GRACE contracts, or specialized domain validators (such as meteorological physics/telegram validation), those constraints override generic profile defaults.
