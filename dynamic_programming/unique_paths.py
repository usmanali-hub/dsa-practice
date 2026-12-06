"""Unique Paths (medium).

A robot starts at the top-left corner of an ``m`` x ``n`` grid and can only move right or down.
Return how many distinct paths it can take to reach the bottom-right corner.

Approach: bottom-up dynamic programming over the grid. ``dp[r][c]`` is the number of ways to reach
cell (r, c): it can only have arrived from directly above or directly left (the only two moves
allowed), so ``dp[r][c] = dp[r-1][c] + dp[r][c-1]`` - each cell's answer is built from two
already-solved smaller subproblems, the same combining-of-prior-answers shape as every other problem
in this folder, just over a 2D table instead of a 1D one. The top row and left column are the base
case: there's exactly one way to reach any of them (keep moving in the only direction available),
so they're seeded to 1 rather than computed from a cell that doesn't exist. Only the previous row is
ever needed to compute the next one, so the table is collapsed to a single rolling row of length n.
Time O(m * n), space O(n).
"""

from __future__ import annotations


def unique_paths(m: int, n: int) -> int:
    if m < 1 or n < 1:
        raise ValueError("m and n must each be at least 1")
    row = [1] * n  # the top row: exactly one way to reach each cell (move right the whole way)
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]  # dp[r][c] = dp[r-1][c] (row[c] before update) + dp[r][c-1]
    return row[-1]
