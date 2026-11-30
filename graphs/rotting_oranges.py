"""Rotting Oranges (medium).

You are given an m x n grid where each cell has one of three values:
- 0: empty cell
- 1: fresh orange
- 2: rotten orange

Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
Return the minimum number of minutes that must elapse until no cell has a fresh orange.
If this is impossible, return -1.

Approach: multi-source BFS starting simultaneously from all initially rotten oranges (minute 0).
Single-source BFS from each rotten orange independently would repeatedly recount propagation steps;
queueing all rotten oranges at the start processes each level of the rot wave in lockstep,
matching the passage of minutes. We track the remaining fresh orange count so we can terminate
immediately when all fresh oranges rot or report -1 if any remain unreachable when the queue empties.
Time O(rows * cols), space O(rows * cols).
"""

from __future__ import annotations

from collections import deque


def oranges_rotting(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    queue: deque[tuple[int, int]] = deque()
    fresh = 0

    # Scan the grid once: collect all rot sources and count fresh oranges
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    minutes = 0
    # Process the infection wave layer by layer
    while queue and fresh > 0:
        minutes += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))

    return minutes if fresh == 0 else -1
