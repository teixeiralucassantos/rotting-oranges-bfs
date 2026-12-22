"""Rotting oranges, built from scratch via multi-source BFS: on a
grid where each cell is empty (0), a fresh orange (1), or a rotten
orange (2), every minute each rotten orange rots its 4-directional
fresh neighbors. Finds the minimum number of minutes until no cell
has a fresh orange left, or -1 if some fresh orange can never be
reached."""

from __future__ import annotations

from collections import deque

__all__ = ["minutes_to_rot_all", "GridError"]

_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

EMPTY, FRESH, ROTTEN = 0, 1, 2


class GridError(ValueError):
    pass


def minutes_to_rot_all(grid: list[list[int]]) -> int:
    """Returns the minimum number of minutes until every fresh
    orange has rotten, or -1 if at least one fresh orange is
    permanently unreachable from any rotten one.

    All rotten oranges are enqueued *simultaneously* as BFS sources
    (rather than running a separate BFS from each one in turn),
    because that is what correctly models "every rotten orange
    spreads rot to its neighbors during the very same minute": a
    single BFS level processed in one pass corresponds to exactly
    one minute passing, regardless of how many rotten oranges exist
    at the start - a fresh orange adjacent to two different rotten
    oranges still only takes one minute to rot, not one minute per
    source.
    """
    if not grid or any(len(row) != len(grid[0]) for row in grid):
        raise GridError("grid must be non-empty and rectangular")

    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh_count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ROTTEN:
                queue.append((r, c))
            elif grid[r][c] == FRESH:
                fresh_count += 1

    if fresh_count == 0:
        return 0

    minutes = 0
    grid = [row[:] for row in grid]

    while queue and fresh_count > 0:
        minutes += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in _DIRECTIONS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == FRESH:
                    grid[nr][nc] = ROTTEN
                    fresh_count -= 1
                    queue.append((nr, nc))

    return minutes if fresh_count == 0 else -1
