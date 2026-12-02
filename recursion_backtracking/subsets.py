"""Subsets (medium).

Given a list of distinct integers, return every possible subset (the power set), in any order.

Approach: classic backtracking. At each index, branch two ways - include the current element or
don't - and record the current partial subset at every call, not just at the leaves, since every
prefix along the way is itself a valid subset. A copy of the running list is appended at entry so
later mutation (append/pop as the recursion continues) doesn't retroactively change subsets
already recorded. Time O(n * 2^n) (2^n subsets, O(n) to copy each), space O(n) for the recursion
stack excluding the output.
"""

from __future__ import annotations


def subsets(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(index: int) -> None:
        result.append(list(current))
        for i in range(index, len(nums)):
            current.append(nums[i])
            backtrack(i + 1)
            current.pop()

    backtrack(0)
    return result
