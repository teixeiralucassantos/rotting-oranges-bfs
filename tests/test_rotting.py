import random
from collections import deque

import pytest

from rotting_oranges_bfs import GridError, minutes_to_rot_all


def _brute_force_minutes(grid):
    rows, cols = len(grid), len(grid[0])
    g = [row[:] for row in grid]
    time_rotten = {}
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if g[r][c] == 2:
                queue.append((r, c))
                time_rotten[(r, c)] = 0
            elif g[r][c] == 1:
                fresh += 1

    while queue:
        r, c = queue.popleft()
        t = time_rotten[(r, c)]
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] == 1:
                g[nr][nc] = 2
                time_rotten[(nr, nc)] = t + 1
                queue.append((nr, nc))

    if fresh == 0:
        return 0
    if any(g[r][c] == 1 for r in range(rows) for c in range(cols)):
        return -1
    return max(time_rotten.values()) if time_rotten else 0


class TestKnownExamples:
    def test_a_fully_resolvable_grid(self):
        grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        assert minutes_to_rot_all(grid) == 4

    def test_an_unreachable_fresh_orange(self):
        grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
        assert minutes_to_rot_all(grid) == -1

    def test_no_fresh_oranges_needs_zero_minutes(self):
        assert minutes_to_rot_all([[0, 2]]) == 0

    def test_an_all_empty_grid_needs_zero_minutes(self):
        assert minutes_to_rot_all([[0, 0, 0]]) == 0


class TestGridValidation:
    def test_an_empty_grid_is_rejected(self):
        with pytest.raises(GridError):
            minutes_to_rot_all([])

    def test_a_ragged_grid_is_rejected(self):
        with pytest.raises(GridError):
            minutes_to_rot_all([[1, 2], [3]])


class TestRandomStressAgainstBruteForce:
    def test_many_random_grids_match_a_timestamped_bfs_reference(self):
        """The core correctness property: enqueuing every rotten
        orange simultaneously as BFS sources must match an
        independently implemented BFS that explicitly timestamps
        when each cell rots - confirming multiple initial rot
        sources are correctly treated as spreading during the same
        minute, not sequentially."""
        rng = random.Random(1)
        for _ in range(200):
            rows, cols = rng.randint(1, 6), rng.randint(1, 6)
            grid = [[rng.choice([0, 0, 1, 1, 2]) for _ in range(cols)] for _ in range(rows)]
            assert minutes_to_rot_all(grid) == _brute_force_minutes(grid)
