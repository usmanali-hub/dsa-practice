"""Pacific Atlantic Water Flow (medium).

Given an m x n grid of heights, water can flow from a cell to a neighbor with height <= its own
(flowing downhill or on the flat). The Pacific touches the top and left edges, the Atlantic the
bottom and right edges. Return every cell from which water can reach both oceans.

Approach: flood-fill backwards from each ocean's border cells, walking uphill (to a neighbor with
height >= the current cell's, which is the reverse of water's actual downhill direction) instead
of forward from every interior cell - checking "can this cell reach the ocean" for every one of
the grid's cells independently would be O((rows*cols)^2) in the worst case; growing outward from
each ocean once is O(rows*cols). A cell reachable in both flood fills is in the answer.
Time O(rows * cols), space O(rows * cols).
"""

from __future__ import annotations


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    if not heights or not heights[0]:
        return []
    rows, cols = len(heights), len(heights[0])

    def reachable_from(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        seen: set[tuple[int, int]] = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in seen
                    and heights[nr][nc] >= heights[r][c]
                ):
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific_starts = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
    atlantic_starts = [(rows - 1, c) for c in range(cols)] + [
        (r, cols - 1) for r in range(rows)
    ]

    pacific = reachable_from(pacific_starts)
    atlantic = reachable_from(atlantic_starts)

    return [[r, c] for r, c in sorted(pacific & atlantic)]
