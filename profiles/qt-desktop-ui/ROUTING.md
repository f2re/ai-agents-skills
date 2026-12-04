# Qt Desktop UI/UX Routing

Select the smallest route that matches the actual Qt/C++ change. Do not run macro concept ceremonies for settled local dialogs or control cleanups.

## Route 0 — project authority & build boundary

Before designing or editing Qt UI in an established repository, read local `AGENTS.md`, `DESIGN.md` and subsystem constraints (for example read-only core libraries, 1:1 legacy parity contours, or GRACE `spec.xml` / `plan.xml` scopes). Never introduce new dependencies, QML/Widgets migrations or visual themes that violate project authority.

## Route 1 — new primary Qt surface or IA redesign

Examples: new main workspace window, redesigned dock/inspector layout, major navigation restructure.

1. `design-evidence-and-intent` (only if operational job is unclear)
2. `anti-slop-ui-direction` (`ui-methodology-director`) → Design Direction Contract
3. `qt-ui-ux-flows` + `qt-cpp-design-system`
4. `information-hierarchy-and-density` + `states-errors-and-recovery`
5. `qt-interface-designer` implementation
6. `ui-audit-and-acceptance`

## Route 2 — overloaded Qt toolbar / sequential QComboBox cluster

Examples: `Combo + Combo + SpinBox + CheckBox + Apply`, repeated `open -> select -> close` sequences.

1. `design-evidence-and-intent`
2. `interaction-contracts-and-flow`
3. `dense-controls-and-selection` (Interaction Recomposition Pass)
4. `qt-ui-ux-flows` + `qt-cpp-design-system`
5. `ui-audit-and-acceptance`

Keep macro Anti-Slop out of this route when the main surface concept is already sound.

## Route 3 — master–detail, large tables & filtering

Examples: log/catalog browsers, filtered lists feeding an inspector or canvas.

- `qt-ui-ux-flows` (Flow 2: Model/View + selection preservation)
- `qt-cpp-design-system`
- `information-hierarchy-and-density`
- `operator-accessibility-and-safety`

Prefer `QAbstractItemModel` + `QSortFilterProxyModel` + `QStyledItemDelegate` over dynamic `QWidget` card lists.

## Route 4 — async loading, cancellation & stale protection

Examples: background RPC/DB/file fetches updating tables, previews or plots.

- `qt-ui-ux-flows` (Flow 3: revision token & off-thread async)
- `states-errors-and-recovery`
- `interaction-contracts-and-flow`

## Route 5 — popovers, contextual docks & inline editing

Examples: filter popovers, object properties, editable cells with preview/commit.

- `qt-ui-ux-flows` (Flows 4 & 6)
- `dense-controls-and-selection`
- `workflow-and-progressive-disclosure` (only for multi-step setup/import)

## Route 6 — wheel, trackpad, drag & direct manipulation

Examples: zoomable canvas, timeline scrubbing, splitters, drag reorder.

- `qt-ui-ux-flows` (Flow 5: `QWheelEvent` normalization)
- `gesture-and-direct-manipulation`
- `motion-feedback-and-microinteractions`
- `motion-interaction-reviewer` when gesture feel or interruption is complex.

## Route 7 — HiDPI, QSS cleanup, keyboard & operator safety

Examples: blurry/clipped 150–200% scaling, broken tab order, missing `Esc`/shortcuts, color-only status.

- `qt-cpp-design-system`
- `operator-accessibility-and-safety`
- `qt-ui-ux-flows` (Flow 7)

## Agent composition

- `qt-interface-designer` — native Qt Widgets/QML/C++ architecture, control recomposition and async flow.
- `ui-ux-auditor` — evidence-first audit of existing screens, click tax and control fragmentation.
- `motion-interaction-reviewer` — wheel/trackpad normalization, drag thresholds and transition budgets.
- `ui-methodology-director` — macro primary-surface concept gate only.

## Stop conditions

Skip multi-agent orchestration when the task is a single-dialog fix, label/shortcut adjustment or settled widget repair with clear local scope.
