# Anti-pattern diagnostic flow for Qt Desktop UI

Run this gate before accepting a new Qt/C++ primary surface or major refactor. A visually neat Qt dialog that freezes the GUI thread, leaks stale responses or fragments one operator task across six combos fails acceptance.

```text
START
  ↓
Does the primary work object (canvas, table, plot, editor) own the viewport?
  ├─ no / buried under dashboard cards or permanent docks → REVISE: hierarchy & contextual disclosure
  └─ yes
        ↓
Does any heavy I/O, RPC, DB query or render run synchronously on the GUI thread?
  ├─ yes (or uses nested QEventLoop::exec()) → BLOCK: move to async worker / QThread
  └─ no
        ↓
Can a stale worker reply overwrite a newer user selection, filter or view state?
  ├─ yes → BLOCK: enforce monotonic revision/request token + latest-wins
  └─ no
        ↓
Are 3+ adjacent Qt widgets forcing open → select → close → Apply for one intent?
  ├─ yes → REVISE: run Interaction Recomposition before replacing widgets
  └─ no
        ↓
Are large catalogs/lists built from individual QWidget cards instead of QAbstractItemModel?
  ├─ yes → REVISE: switch to Model/View + QStyledItemDelegate
  └─ no
        ↓
Does styling rely on web cargo cult (drop shadows, glass, huge QSS #id maze) or violate project DESIGN.md?
  ├─ yes → REVISE: align with QPalette / QProxyStyle / project design tokens
  └─ no
        ↓
Do Arrow/Tab/Space/Esc actions suffer animation tax or lose visible focus?
  ├─ yes → BLOCK: instant keyboard path + visible focus ring + Esc recovery
  └─ no
        ↓
Does 100–200% DPI or resizing to 1280×720 / 900×600 clip text or break layout?
  ├─ yes → REVISE: font/metric-relative sizing & responsive layout
  └─ no
        ↓
Run ui-audit-and-acceptance
```

## Qt Cargo-Cult test

Inspect the `.cpp`/`.ui`/`.qss` proposal and ask:

1. Could this widget hierarchy only exist because someone copied a React/web dashboard layout?
2. Are standard Qt primitives (`QToolBar`, `QTabWidget`, `QButtonGroup`, `QTreeView`, `QDockWidget`, `QAction`) artificially replaced with fragile custom paintings solely for novelty?

If either answer is yes, simplify back to idiomatic Qt while preserving the interaction contract.

## Click-Tax & Decision test

Measure a frequent operator flow before and after:

`QComboBox(A) → QComboBox(B) → QSpinBox(C) → QPushButton(Apply)` (4 explicit decisions, 7+ pointer steps)

versus:

`Context summary + Primary interactive surface/selector` (1–2 decisions, direct keyboard stepping, zero `Apply` tax unless commit cost is high).

## Animation-Tax test

For any `QPropertyAnimation` or `QVariantAnimation`:

1. What spatial or state relationship becomes clearer?
2. Does it delay Arrow/Tab/Esc/typing or rapid stepping? (`> 0 ms` delay on keyboard repeat = fail.)
3. Is it cleanly interruptible mid-flight and completely optional under reduced motion?

## Acceptance outcome

- **PASS** — GUI thread stays responsive, revision tokens prevent races, keyboard & HiDPI paths are intact, and interaction cost is minimal.
- **REVISE** — works functionally but leaks backend decomposition into fragmented widgets, heavy QSS or cramped layout.
- **BLOCK** — freezes GUI thread, races stale responses, destroys working context on error, breaks keyboard-only operation or violates project authority/`DESIGN.md`.
