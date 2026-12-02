"""Word Search (medium).

Given a 2D grid of letters and a word, return whether the word can be built by moving to
horizontally/vertically adjacent cells, never reusing the same cell twice within one path.

Approach: DFS from every starting cell whose letter matches the word's first character.
Backtracking proper: a visited cell is marked (overwritten with a sentinel) before recursing into
its neighbours and restored immediately after, so the same path never reuses a cell but a
*different* path through that cell later is still allowed. Stopping as soon as any start finds the
word avoids searching paths that can't improve the answer. Time O(rows * cols * 4^len(word)) worst
case, space O(len(word)) for the recursion stack.
"""

from __future__ import annotations


def exist(board: list[list[str]], word: str) -> bool:
    if not word:
        return True
    if not board or not board[0]:
        return False
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, index: int) -> bool:
        if index == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
            return False

        saved = board[r][c]
        board[r][c] = "#"  # mark visited for this path only
        found = (
            dfs(r + 1, c, index + 1)
            or dfs(r - 1, c, index + 1)
            or dfs(r, c + 1, index + 1)
            or dfs(r, c - 1, index + 1)
        )
        board[r][c] = saved  # restore so other paths can still use this cell
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
