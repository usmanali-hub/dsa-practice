"""Permutations (medium).

Given a list of distinct integers, return every possible ordering of them.

Approach: backtracking with a "used" set instead of removing/reinserting from the input list - at
each recursive call, try every not-yet-used number as the next element, append it, recurse, then
remove it (undo) before trying the next candidate. Recording the full `current` list only once it
reaches the target length (unlike subsets, where every prefix is itself a valid answer) is what
makes this permutations rather than subsets of varying length. Time O(n * n!) (n! permutations,
O(n) to copy each), space O(n) for the recursion stack and the "used" set.
"""

from __future__ import annotations


def permute(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    current: list[int] = []
    used: set[int] = set()

    def backtrack() -> None:
        if len(current) == len(nums):
            result.append(list(current))
            return
        for num in nums:
            if num in used:
                continue
            used.add(num)
            current.append(num)
            backtrack()
            current.pop()
            used.discard(num)

    backtrack()
    return result
