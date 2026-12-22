"""Multi-source BFS rot propagation in a grid, built from scratch."""

from .rotting import EMPTY, FRESH, ROTTEN, GridError, minutes_to_rot_all

__version__ = "0.1.0"

__all__ = ["minutes_to_rot_all", "GridError", "EMPTY", "FRESH", "ROTTEN"]
