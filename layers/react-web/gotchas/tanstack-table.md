# TanStack Table

## Interactive cells flicker on every render

- `flexRender(columnDef.cell, ctx)` renders a `cell` function **as a React component**. Columns
  rebuilt on a render (a `useMemo` whose dependency changes: a callback, a `?? []` or
  `Object.values()` fallback, an `isUpdating` flag) give every cell a new component type: React
  **remounts every cell**, and selects or inputs flicker, close, or lose focus and state.
- The same remount hides in tests: plain inline cells rebuilt on each render (the parent re-renders
  as other queries resolve) replace the DOM nodes, so a row or cell found by a story and clicked a
  moment later is detached, and the row's `onClick` never fires (no error, the assertion on the
  navigation just times out).
- Define the columns **once** (module constant, or a memo on `t` only) with named cell components,
  and pass what changes through a React context (or `table.options.meta`) that the cells read.
- Regression test: render, keep `getAllByRole('combobox')`, re-render with new props, check they
  are the same nodes (`toBe`).

## A number column sorts descending on the first click

- **`column.toggleSorting()` with no argument starts a number column in descending order**
  (TanStack Table 8.21): with `sortDescFirst` unset, the first direction is picked from the first
  row's value, descending for a number, ascending for a string. A header that should sort every
  column ascending first then flips only on its number columns, and `manualSorting` does not
  change it (the state still goes through `toggleSorting`).
- Set `sortDescFirst: false` in `useReactTable` options (or on the column def). With
  `enableSortingRemoval: false`, clicks then go ascending → descending → ascending.

## The page freezes on the first sort

- **A `data` array rebuilt on every render (`data: sortRows(rows, sort)`, `rows.filter(…)`) makes
  an endless render loop** (TanStack Table 8.21, React 18): each new `data` recomputes the core
  row model, which queues `resetPageIndex()` (`autoResetPageIndex`, on by default without
  `manualPagination`), a state update that renders again with yet another `data`. It starts as
  soon as the array stops being the same reference (e.g. a client sort that copies only once a
  column is sorted). A real click runs it at sync priority and freezes the tab; a simulated click
  (Testing Library, Storybook) lets it yield, so tests stay green.
- Keep `data` stable: `useMemo` on its real inputs. `autoResetPageIndex: false` also stops it on a
  table with no pagination, but leaves the extra row-model rebuilds.
- Regression test in a browser story under `StrictMode`: count commits with a React `Profiler`,
  click a sort, wait, check the count stops growing.

## A flexible column stays narrow, with blanks between the fixed ones

- **Every header gets a width when the table reads `column.columnDef.size` (or `getSize()`)**
  (TanStack Table 8.21): the default sizing (`size: 150`, `minSize: 20`, `maxSize:
  Number.MAX_SAFE_INTEGER`) is merged into each `columnDef`, so `if (columnDef.size)` is always
  true. Every column is fixed at 150px, and with `table-layout: fixed` (MUI Joy `Table`, 5.0 beta)
  the leftover width is spread in proportion: the column meant to take the room stays narrow while
  blanks open between the short ones.
- Declare a fixed width somewhere TanStack does not fill: augment `ColumnMeta` with
  `width?: number` (`declare module '@tanstack/react-table'`), set the header's `width` only from
  `columnDef.meta?.width`, and leave the flexible column without one.
- Regression test in a browser story: measure the headers' `getBoundingClientRect().width` and
  check the flexible column is wider than the fixed ones.

## A fixed-width column shrinks anyway with `table-layout: auto`

- In a `width: 100%` table with `table-layout: auto` (set on MUI Joy's `Table` so headers are not
  clipped), a `width` on a `th` is only a preference: when the columns' widths add up to more than
  the container, Chrome shrinks them to fit instead of overflowing, and the scroll box never
  scrolls. `min-width` on a table cell is ignored.
- Give the header's **content** a minimum width equal to the column's, less the cell's padding:
  `minWidth: calc(<width>px - 2 * var(--TableCell-paddingX, 0px))` on a box inside the `th`
  (MUI Joy 5.0 beta, Chromium). Without the padding term the column comes out 2 × padding wider.
