"""N-Queens (hard).

Place n queens on an n x n board so none attacks another (no shared row, column, or diagonal), and
return every valid board as a list of strings ('Q' and '.').

Approach: backtracking one row at a time, placing exactly one queen per row (which rules out
same-row conflicts by construction) and tracking which columns and which diagonals are already
occupied in three sets, so checking whether a column/column is safe is O(1) instead of rescanning
placed queens. A cell's two diagonals are identified by the constants ``row - col`` (every cell on
the same "/"-direction has equal row-col... actually "\"-direction anti-diagonal: row - col) and
``row + col`` (the "/"-direction diagonal) - both constant along their respective diagonal, which
is the standard trick for O(1) diagonal-conflict checks. Time O(n!) in the worst case (same
combinatorial shape as the classic board-backtracking bound), space O(n) for the recursion stack
and the three tracking sets.
"""

from __future__ import annotations


def solve_n_queens(n: int) -> list[list[str]]:
    results: list[list[str]] = []
    columns: set[int] = set()
    diagonals: set[int] = set()  # row - col
    anti_diagonals: set[int] = set()  # row + col
    queen_col_per_row: list[int] = []

    def backtrack(row: int) -> None:
        if row == n:
            results.append(_render(queen_col_per_row, n))
            return
        for col in range(n):
            if col in columns or (row - col) in diagonals or (row + col) in anti_diagonals:
                continue
            columns.add(col)
            diagonals.add(row - col)
            anti_diagonals.add(row + col)
            queen_col_per_row.append(col)

            backtrack(row + 1)

            columns.discard(col)
            diagonals.discard(row - col)
            anti_diagonals.discard(row + col)
            queen_col_per_row.pop()

    backtrack(0)
    return results


def _render(queen_col_per_row: list[int], n: int) -> list[str]:
    return ["".join("Q" if c == col else "." for c in range(n)) for col in queen_col_per_row]
