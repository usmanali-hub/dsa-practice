"""0/1 Knapsack (medium).

Given item weights, item values, and a weight capacity, return the maximum total value achievable
by choosing a subset of items (each item used at most once - the "0/1" in the name) whose total
weight doesn't exceed the capacity.

Approach: bottom-up dynamic programming over (item, remaining capacity) pairs, collapsed to a
single rolling array of size capacity+1. ``dp[w]`` holds the best value achievable using the items
considered so far with exactly up to w capacity. For each new item, updating ``dp[w]`` to
``max(dp[w], dp[w - weight] + value)`` - "skip this item" vs. "take it, plus the best already-solved
answer for the capacity left over after taking it" - is the same recurrence shape as ``coin_change``,
except each item can only be used once rather than unlimited times. That's exactly why the capacity
loop must run **backwards** (high to low) for each item: a forward loop would let ``dp[w - weight]``
already reflect this same item being used in reaching the smaller capacity, effectively allowing it
to be picked twice (coin_change's forward loop is correct there precisely because unlimited reuse is
the point). Time O(items * capacity), space O(capacity).
"""

from __future__ import annotations


def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    if len(weights) != len(values):
        raise ValueError("weights and values must be the same length")
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]
