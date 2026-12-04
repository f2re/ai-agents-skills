---
name: qt-ui-ux-flows
description: End-to-end Qt Widgets/QML/C++ UI/UX flows covering non-blocking off-thread async loads, revision tokens, Model/View master-detail, Interaction Recomposition, contextual popovers/docks, wheel/drag normalization, inline editing and HiDPI/keyboard completeness.
---

# Qt UI/UX Flows

Use this skill when designing, auditing or implementing end-to-end desktop interactions in **Qt Widgets / QML / C++**. Combine with `qt-cpp-design-system` for tokens/primitives and see [`profiles/qt-desktop-ui/`](../../../profiles/qt-desktop-ui/README.md) for the full profile, worked flows and fail-fast gate.

Do **not** route browser/HTML/CSS/JS products (such as Docomator) here; use `offline-web-interface-engineering` for local web stacks.

## Core operational contracts

### 1. Recompose control clusters before mapping to Qt widgets

When 3+ adjacent Qt controls (`QComboBox`, `QSpinBox`, `QCheckBox`, `QPushButton`) implement one frequent task:
1. state the single operator intent;
2. separate independent semantic axes from derived metadata;
3. keep frequent 2–4 modes as a direct `QButtonGroup` / segmented bar, primary selection as searchable combo/rail, derived metadata as read-only context and rare overrides inside a `Qt::Popup` popover or `QDockWidget`;
4. wire menu items, toolbars and `QShortcut` through shared `QAction` instances.

### 2. Off-thread async + revision-token safety

Every I/O, DB or heavy computation path obeys:
- `intent → immediate GUI feedback → increment requestRevision_ → cancel/ignore prior worker → worker thread → queued slot checks revision → atomic swap or local error + [Retry]`.
- Never run synchronous RPC or nested `QEventLoop::exec()` on the GUI thread.
- Keep previous valid canvas/table content visible with local pending feedback rather than wiping the view with a global spinner.

### 3. Model/View master-detail & selection identity

- Back large catalogs, logs or layer lists with `QAbstractItemModel` + `QSortFilterProxyModel` + `QStyledItemDelegate`, not hundreds of nested `QWidget` cards in a `QScrollArea`.
- Preserve active selection identity and scroll position across filtering; debounce expensive secondary detail fetches (`100–150 ms`) during fast Arrow key traversal while keeping list row highlight instant (`0 ms`).

### 4. Popovers, docks & inline edit boundaries

- Anchor filter/parameter popovers (`Qt::Popup`) to their invoking button, dismiss on `Esc`, and return focus cleanly to the trigger.
- Persist `QDockWidget` layout with `saveState()`/`restoreState()` and guard central canvas minimum size at `1280×720` and `900×600`.
- Keep inline editing (`QStyledItemDelegate`) reversible with `Esc`, validating inline without modal `QMessageBox` interruptions and preserving user input on recoverable failure.

### 5. Pointer, `QWheelEvent`, HiDPI & keyboard completeness

- Normalize `QWheelEvent::pixelDelta()` (high-resolution trackpads) vs `angleDelta()` (120-unit wheel notches); consume wheel events only when intentionally handled.
- Compute spacing/metrics from `QFontMetrics` and `QStyle` rather than hardcoding pixel `setFixedSize` boxes so `100–200%` DPI scaling and translations never clip.
- Maintain logical `QWidget::setTabOrder`, visible focus cues (never strip focus outlines in QSS), and `0 ms` animation delay on Arrow/Tab/Space/Esc.

## Patterns

- Shared `QAction` / `QActionGroup` as single command and shortcut owner.
- Monotonic `requestRevision_` token discarding stale worker responses while keeping valid prior view visible.
- `QAbstractItemModel` + `QSortFilterProxyModel` + `QStyledItemDelegate` preserving selection across filter updates.
- Trigger-anchored `Qt::Popup` / toggleable `QDockWidget` returning focus on `Esc`.
- `QWheelEvent` `pixelDelta` vs `angleDelta` normalization and font/metric-relative HiDPI layouts.

## Anti-patterns

- Blocking the GUI thread with synchronous RPC/I/O or nested `QEventLoop::exec()`.
- Mapping 5 cluttered combos one-to-one into a new Qt dialog instead of running Interaction Recomposition.
- Populating scroll areas with dynamic `QWidget` cards for large datasets.
- Allowing stale worker completions to overwrite newer user selections.
- Hiding focus indicators in QSS, fixing pixel widths on localized labels, or adding `QPropertyAnimation` tax to keyboard navigation.
- Copying web/Tailwind card shadows, floating pills or DOM architectures literally into Qt.
