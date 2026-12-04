# Qt Desktop UI/UX Reference Flows

These flows are behavioral contracts for native Qt Widgets/QML/C++ applications. Adapt widget classes to the target repository while keeping every state transition, non-blocking rule and keyboard path intact.

## 1. Recompose overloaded toolbar / sequential QComboBox cluster

```text
Legacy: [Scope QComboBox] [Type QComboBox] [Group QComboBox] [Sort QComboBox] [<] [>] [Apply]
  ↓ Interaction Recomposition Pass
Map one user intent → keep independent semantic axes → drop derived values → demote rare overrides
  ↓
Recomposed:
  [Searchable Primary QComboBox / Mode Segmented Group]  [Read-only derived context]  [Filter Summary ▼ → QPopover]  [Direct Prev/Next]
  ↓ Trigger (click / shortcut / selection)
Immediate selection update → local pending badge → coalesced async request → inline swap without modal reset
```

Rules:
- synchronize toolbar button, menu item and shortcut through one shared `QAction` (or `QActionGroup` for mutually exclusive modes);
- separate `currentTextChanged` (filter/preview) from `activated` / commit when changes trigger costly backend fetches;
- keep rare overrides in a trigger-anchored `QFrame` (`Qt::Popup`) or toggleable `QDockWidget`, never permanently compressing the main view.

## 2. Master–detail & filtered large model (`QAbstractItemModel`)

```text
User types in filter QLineEdit (or changes facet toggle)
  ↓ immediate / short 120–180 ms debounce
QSortFilterProxyModel invalidates filter without destroying selection identity
  ↓
View keeps active model index (or persistent row key) centered/selected if still matched
  ├─ Selection remains visible → detail inspector stays synchronized
  ├─ Filtered out → detail shows neutral "Filtered out by current query" with [Clear filters]
  └─ Empty match → list viewport shows reason + reset action; keyboard focus stays in filter
```

Rules:
- never rebuild hundreds of child `QWidget` cards on filter change; use `QTreeView`/`QTableView`/`QListView` with `QStyledItemDelegate`;
- Up/Down arrow traversal moves selection at 0 ms animation tax; debounce expensive secondary detail fetches when scrolling rapidly (`100–150 ms`).

## 3. Off-thread async load with revision token & context preservation

```text
User changes active parameter / view / item
  ↓ immediate (GUI thread)
Increment uint64_t requestRevision_ + cancel/obsolete prior worker token
  ↓
Keep previous valid canvas/table visible + show subtle local busy indicator on affected region
  ↓ worker thread (QThread / QtConcurrent / async RPC)
Result arrives on GUI thread via queued signal
  ├─ result.revision != requestRevision_ → discard silently (stale response)
  ├─ success → clear pending badge, swap model/pixmap/scene atomically
  └─ error/timeout → retain previous valid content (if compatible) or show inline banner + [Retry]
```

Rules:
- never call `QEventLoop::exec()` nested modal loops to fake synchronous RPC on the GUI thread;
- disable only conflicting commit actions during pending mutations while leaving pan, cancel, close and unrelated panels responsive.

## 4. Contextual popover, inspector & `QDockWidget` lifecycle

```text
User activates secondary control (click trigger / Alt+shortcut)
  ↓ immediate
Open trigger-anchored popup (`Qt::Popup`) or reveal scoped dock without moving central canvas center
  ↓
User adjusts filters/options (preview live or explicit [Apply] for heavy mutations)
  ↓ Esc / click outside / Enter
Close popover → restore keyboard focus cleanly to trigger button → reflect compact summary ("Filters: 2")
```

Rules:
- popovers dismiss on `Esc` and outside clicks, and return focus to the invoking control;
- `QDockWidget` visibility/geometry persists via `saveState()`/`restoreState()` with sensible minimum sizes so docks cannot crush the central canvas at 1280×720.

## 5. Direct manipulation & `QWheelEvent` normalization

```text
QWheelEvent / Drag / Scrub input
  ├─ Mouse wheel → angleDelta().y() in 120-unit notches → discrete logical step
  └─ High-res trackpad → non-zero pixelDelta() → accumulate residual until logical threshold
  ↓
Pointer zoom anchors world point under event->position() (or globalPosition()) before/after transform
  ↓ during continuous drag/scrub
Fast lightweight preview (0 ms lag) + coalesce/throttle expensive recalculation
  ↓ release / idle (or Esc to revert drag)
Commit high-resolution update; if wheel/drag stays active, keep keyboard shortcuts (+/-, Arrows) exact
```

Rules:
- consume `QWheelEvent` (`accept()`) only when the active viewport/control intentionally handles it; never hijack parent `QScrollArea` scrolling unintentionally;
- enforce activation drag threshold (`QApplication::startDragDistance()`) before leaving click semantics;
- never require trackpad pinch or hover-only handles for core actions.

## 6. Inline edit, multi-step setup & reversible commit

```text
Click / F2 on editable item or open setup workflow
  ↓
Pre-populate automatic/derived defaults cleanly; show source/unit next to input
  ↓ live validation on focus/edit
Invalid input keeps typed text intact + shows field-level message (no modal QMessageBox interrupt)
  ↓ Enter / explicit Commit
Save / apply async; on failure keep draft open + offer [Retry] / [Revert to saved]
  ↓ Esc during inline edit
Cancel edit cleanly and restore prior model value without mutating backend
```

Rules:
- use `QStyledItemDelegate` (`createEditor` / `setEditorData` / `setModelData`) for table/tree inline editing;
- separate preview from commit when commit triggers expensive regeneration or disk/DB writes.

## 7. Multi-window, HiDPI (100–200%), reduced motion & keyboard completeness

```text
Keyboard-only / HiDPI / Reduced-motion acceptance path
  ↓
Tab / Shift+Tab traverses logical QWidget::setTabOrder with clear focus rect (never suppressed via CSS)
  ↓
Arrow keys navigate lists, tabs and timelines instantaneously (0 ms animation delay)
  ↓
DPI scale 100% / 125% / 150% / 200% + window resize (1920×1080 → 1280×720 → 900×600)
  ├─ No clipped labels, truncated numeric columns or overlapping toolbar controls
  └─ Toolbars/inspectors adapt or wrap cleanly while central canvas retains usable area
```

Rules:
- drive icon sizes, paddings and spacing from font/metric tokens (`QFontMetrics`, `QStyle::PM_*`) rather than fixed pixel `setFixedSize` boxes;
- respect platform reduced-motion settings by disabling non-essential `QPropertyAnimation` durations while preserving immediate visual state feedback;
- never bind destructive actions (`Delete`, `Clear`, `Reset`) adjacent to frequent navigation shortcuts without confirmation or undo.
