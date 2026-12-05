"""House Robber (easy).

Houses are arranged in a line, each with some amount of money. Adjacent houses can't both be
robbed (a connected alarm triggers). Return the maximum total that can be robbed.

Approach: bottom-up dynamic programming. ``best[i]`` is the most that can be robbed using only the
first i houses. At house i, either it's skipped (``best[i] = best[i-1]``) or it's robbed, adding its
money to the best total that didn't already use house i-1 (``best[i] = money[i] + best[i-2]``); the
answer at each step is the larger of the two. Only the previous two running totals are ever needed,
so two rolling variables replace a full table of size n - the same shape as ``climbing_stairs``'
Fibonacci-style recurrence, just with a value attached to each step instead of a fixed +1. Time
O(n), space O(1).
"""

from __future__ import annotations


def house_robber(money: list[int]) -> int:
    prev2, prev1 = 0, 0  # best total using the first i-2, i-1 houses
    for amount in money:
        prev2, prev1 = prev1, max(prev1, prev2 + amount)
    return prev1
