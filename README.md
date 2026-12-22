# rotting-oranges-bfs

Rotting oranges, built entirely from scratch via multi-source BFS:
on a grid of empty/fresh/rotten cells, finds the minimum number of
minutes until every fresh orange has rotten, or -1 if some fresh
orange is permanently unreachable.

## Decisions worth knowing

- **Every rotten orange is enqueued simultaneously as a BFS
  source**, rather than running a separate BFS from each one in
  turn - this correctly models "every rotten orange spreads rot to
  its neighbors during the very same minute." A fresh orange
  adjacent to two different rotten oranges still only takes one
  minute to rot, not one minute per source; processing one BFS
  level at a time corresponds to exactly one minute passing,
  regardless of how many rotten oranges exist at the start.
- **The grid is copied before mutation** (`grid = [row[:] for row
  in grid]`), so calling `minutes_to_rot_all` never changes the
  caller's original grid - matching the behavior callers generally
  expect from a pure function, as opposed to one with a surprising
  side effect on its input.
- **Fresh-orange count is tracked as a running total**, decremented
  as each cell rots, rather than re-scanning the grid every minute
  to check whether any fresh oranges remain - this is what keeps
  the whole operation O(rows * cols) instead of O((rows * cols)^2)
  in the worst case.

## Usage

```python
from rotting_oranges_bfs import minutes_to_rot_all

minutes_to_rot_all([[2, 1, 1], [1, 1, 0], [0, 1, 1]])  # 4
minutes_to_rot_all([[2, 1, 1], [0, 1, 1], [1, 0, 1]])  # -1 (unreachable)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a warehouse-crate
scenario, a multi-source grid where two rotten oranges spread
simultaneously, a sealed-off unreachable orange, grid validation,
and 200 random grids matched against an independently implemented
BFS that explicitly timestamps when each cell rots.

- `test_many_random_grids_match_a_timestamped_bfs_reference` is
  the strongest available correctness check - confirming multiple
  initial rot sources are correctly treated as spreading during
  the same minute, not sequentially, by comparing against a
  reference that tracks exact rot timestamps.
- The multi-source demo scenario (two rotten oranges at opposite
  ends of a row) is the most concrete illustration of why this
  needs *multi*-source BFS specifically.

## Known limitations

- The grid must be non-empty and rectangular (every row the same
  length); `GridError` is raised otherwise.
- Only the three states 0 (empty), 1 (fresh), 2 (rotten) are
  recognized; any other value in the grid is treated as neither
  fresh nor rotten (effectively like empty) rather than being
  explicitly rejected.
