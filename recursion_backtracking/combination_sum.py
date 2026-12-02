"""Combination Sum (medium).

Given a list of distinct positive candidates and a target, return every combination of candidates
that sums exactly to target. The same candidate may be reused any number of times; combinations
that are reorderings of each other count as one.

Approach: backtracking over a sorted candidate list, with a `start` index that only ever moves
forward or stays put (never backward) between recursive calls - reusing the same index lets a
candidate be picked again, while never revisiting an earlier index is what rules out duplicate
combinations in a different order without needing to dedupe the output afterward. Sorting first
lets the loop break as soon as a candidate exceeds the remaining target, pruning the rest of that
branch instead of recursing into calls that can only fail. Time O(n^(target/min_candidate)) worst
case (genuinely combinatorial), space O(target/min_candidate) for the recursion stack.
"""

from __future__ import annotations


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(list(current))
            return
        for i in range(start, len(candidates)):
            candidate = candidates[i]
            if candidate > remaining:
                break  # sorted, so every later candidate is too big as well
            current.append(candidate)
            backtrack(i, remaining - candidate)  # i, not i + 1: candidates can repeat
            current.pop()

    backtrack(0, target)
    return result
