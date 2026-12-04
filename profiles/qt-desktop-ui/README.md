# Qt Desktop UI/UX Profile

This profile defines end-to-end interaction flows and native architecture rules for **Qt Widgets / QML / C++** desktop applications. It turns reusable UX principles into implementation-ready Qt patterns rather than imitating web or mobile component trees.

## Product job

An expert desktop operator expects immediate feedback, dense scannable information, keyboard completeness, predictable window geometry and zero UI freezes while background work runs.

The primary work object (document, map, plot, dataset, table or editor canvas) owns the viewport. Toolbars, inspectors, docks and popovers exist to serve that object without fragmenting one user intent across half a dozen selectors.

## Default surface model

1. **Primary work canvas:** central widget or main view owning the maximum practical screen area.
2. **Compact task-grouped toolbar / header:** only frequent controls and explicit working context; derived values displayed rather than edited.
3. **Contextual dock / inspector / popover:** on-demand details, filters or overrides bound to the active selection without shrinking the canvas permanently.
4. **Local status & recovery strip:** non-blocking inline pending, progress, stale and retry cues attached to the affected surface or row.
5. **Keyboard & command spine:** unified `QAction` instances driving menus, toolbar buttons, context menus and `QShortcut` bindings from a single source of truth.

## Core Qt UI/UX invariants

- **Never block the GUI thread:** I/O, decoding, parsing, database queries and heavy rendering run off the main thread (`QThread`, worker queues, `QtConcurrent` / async RPC); the event loop stays responsive during every operation.
- **Revision-safe async updates:** every async load carries a monotonically increasing request/revision token; stale responses are discarded or cancelled before committing to view state.
- **Preserve working context:** changing a parameter, filter or selection keeps valid prior content visible under a local pending state until replacement data arrives.
- **Native styling layer:** centralize semantic design tokens via `QPalette`, `QProxyStyle` / style helpers and minimal targeted QSS rather than scattering hardcoded pixel margins and colors across `.ui`/`.cpp` files.
- **Model/View for scale:** use `QAbstractItemModel` / `QSortFilterProxyModel` and custom `QStyledItemDelegate` instead of populating scroll areas with hundreds of individual `QWidget` cards.
- **Interaction Recomposition before widget swapping:** when 3+ adjacent Qt controls (`QComboBox`, `QSpinBox`, `QPushButton`) implement one frequent task, recompose the interaction before picking widgets.
- **Single-command truth (`QAction`):** enabled/checked state, shortcuts, tooltips and status text live on shared `QAction` objects rather than duplicated across slots.
- **HiDPI, keyboard and reduced motion:** verify 100–200% scaling (`Qt::AA_EnableHighDpiScaling` / layout flexibility), visible focus indicators, logical `QWidget::setTabOrder`, and zero animation tax on Arrow/Space/Enter actions.
- **No web/mobile cargo cult:** do not port HTML card grids, CSS box-shadows, pill walls or swipe-only gestures literally into Qt.

## Skill routing

Start with [`qt-ui-ux-flows`](../../.agents/skills/qt-ui-ux-flows/SKILL.md) and [`qt-cpp-design-system`](../../.agents/skills/qt-cpp-design-system/SKILL.md). Combine with `dense-controls-and-selection` (Interaction Recomposition), `states-errors-and-recovery`, `gesture-and-direct-manipulation`, `motion-feedback-and-microinteractions` and `ui-audit-and-acceptance` as needed.

## Authority when integrated into an existing Qt project

Existing project rules (`AGENTS.md`, `DESIGN.md`, `0px` hard-edge or shadowless constraints, GRACE scope contracts, legacy 1:1 port requirements) strictly override generic defaults in this profile.

## Read next

- [`ROUTING.md`](ROUTING.md) — Qt task-to-skill and agent routing.
- [`REFERENCE_FLOWS.md`](REFERENCE_FLOWS.md) — 7 canonical end-to-end Qt UI/UX flows.
- [`PATTERNS_AND_ANTIPATTERNS.md`](PATTERNS_AND_ANTIPATTERNS.md) — Qt Widgets/QML patterns and anti-patterns.
- [`ANTI_PATTERN_FLOW.md`](ANTI_PATTERN_FLOW.md) — fail-fast diagnostic gate for Qt interfaces.
