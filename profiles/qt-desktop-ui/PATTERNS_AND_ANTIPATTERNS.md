# Qt Desktop UI/UX Patterns and Anti-patterns

## Pattern: semantic tokens via `QPalette` and `QProxyStyle`

Centralize surface, border, text, accent and status colors in a single theme/palette layer and drive shared spacing/hitboxes via `QProxyStyle` or layout helpers. Use QSS only for small targeted overrides.

**Good:** central `QPalette` + 4 px spacing helper + clean `QProxyStyle` metrics.
**Bad:** 800-line global `.qss` file full of `#objectName` selectors and hardcoded `#hex` margins.

## Pattern: `QAction` as single command owner

Bind menus, toolbar buttons, context actions and keyboard shortcuts to the same `QAction` (or `QActionGroup` for exclusive modes). Updating `setEnabled` / `setChecked` / `setText` on the action updates every trigger automatically.

## Pattern: Model/View + delegates for data density

Back catalogs, logs, layers and comparison grids with `QAbstractItemModel`, `QSortFilterProxyModel` and `QStyledItemDelegate`. Use tabular numerals (`font-variant` / monospace-width digits or explicit metric alignment) and right-align numeric columns.

## Pattern: revision-token async workers

Keep I/O, decoding and heavy geometry out of the GUI thread. Attach a monotonic `requestRevision` to every request; ignore stale completions, preserve valid prior content during loading and attach pending/retry UI directly to the affected widget or row.

## Pattern: contextual `Qt::Popup` and `QDockWidget` disclosure

Keep secondary filters, layer parameters and rare overrides in a trigger-anchored popup or dockable inspector that closes on `Esc` and restores focus to its trigger, leaving maximum viewport area for the primary canvas.

## Pattern: Interaction Recomposition before Qt widget swap

When a toolbar or dock forces `QComboBox → QComboBox → QSpinBox → Apply`, map the operator intent first: display derived context as read-only text, expose frequent 2–4 modes as a compact toggle/segmented bar, move rare toggles into a popover and bind ordered axes to a direct scrubber or stepper.

## Pattern: font-relative HiDPI geometry

Compute row heights, minimum control widths and spacing from `QFontMetrics` / `QStyle` metrics so 100%, 125%, 150% and 200% DPI scaling never clips labels or breaks alignment.

---

# Anti-patterns

## GUI-thread blocking / nested `QEventLoop`

Running synchronous file/DB/RPC calls or `QEventLoop::exec()` inside slots, freezing repaint, cancel and window movement.

## Unprotected async race conditions

Showing stale worker results when the user already switched selection, model or search text while the previous request was in flight.

## `QWidget` card-wall explosion

Creating hundreds of nested `QFrame` + `QVBoxLayout` cards inside a `QScrollArea` where `QListView`/`QTreeView` with a delegate gives instant scroll, selection, keyboard navigation and accessibility.

## Web/React cargo cult in Qt

Simulating Tailwind cards, floating CSS pills, drop-shadows, glassmorphism or hover-reveal buttons inside desktop Qt Widgets, or using huge padding that hides real data density.

## Subclass proliferation

Inventing dozens of custom `QWidget` subclasses for minor visual variants instead of using properties, `QStyle` options or reusable delegates.

## Toolbar / dock bloat

Exposing every backend parameter permanently around the central widget until a 1280×720 window loses most of its work canvas.

## Disabled focus indicator

Writing `*:focus { outline: none; }` in QSS without an equally clear keyboard focus cue.

## Fixed-pixel `setFixedSize` traps

Hardcoding fixed pixel widths/heights on text-bearing buttons, labels and table headers that break under Russian localization or 150–200% HiDPI scaling.

## Animation tax on operator keys

Adding `QPropertyAnimation` delays to `Up`/`Down` list selection, `Left`/`Right` frame stepping, tab switching or popup dismissal.
