"""Surrounded Regions (medium).

Given an m x n matrix board containing 'X' and 'O', capture all regions that are 4-directionally
surrounded by 'X'. A region is captured by flipping all 'O's into 'X's in that surrounded region.

Any 'O' that is on the border of the board or connects to a border 'O' via a 4-directional path
of 'O's cannot be surrounded and must not be flipped.

Approach: boundary-connected flood fill.
Instead of inspecting internal regions and checking whether their paths escape to an edge,
we walk inward from the border: every 'O' on the four edges is an escape point. We flood-fill
from all border 'O's and temporarily mark reachable safe cells as 'S'. Then we scan the grid:
- Any remaining 'O' was unreachable from the border and is therefore surrounded: flip to 'X'.
- Any 'S' was connected to the border: restore to 'O'.
Time O(rows * cols), space O(rows * cols) for the DFS/BFS stack. Modifies board in-place.
"""

from __future__ import annotations


def solve_surrounded_regions(board: list[list[str]]) -> None:
    if not board or not board[0]:
        return

    rows, cols = len(board), len(board[0])
    stack: list[tuple[int, int]] = []

    # Collect all border 'O' cells as starting points
    for r in range(rows):
        if board[r][0] == "O":
            stack.append((r, 0))
        if board[r][cols - 1] == "O":
            stack.append((r, cols - 1))

    for c in range(cols):
        if board[0][c] == "O":
            stack.append((0, c))
        if board[rows - 1][c] == "O":
            stack.append((rows - 1, c))

    # Mark all escape routes reachable from borders
    while stack:
        r, c = stack.pop()
        if 0 <= r < rows and 0 <= c < cols and board[r][c] == "O":
            board[r][c] = "S"
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    stack.append((nr, nc))

    # Flip surrounded 'O' -> 'X', restore border-connected 'S' -> 'O'
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"
            elif board[r][c] == "S":
                board[r][c] = "O"
