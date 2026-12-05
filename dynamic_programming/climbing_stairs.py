"""Climbing Stairs (easy).

You're climbing a staircase of n steps. Each move you can climb either 1 or 2 steps. Return how
many distinct ways you can reach the top.

Approach: bottom-up dynamic programming. The number of ways to reach step i is the number of ways
to reach step i-1 (then take one step) plus the number of ways to reach step i-2 (then take two
steps) - this is exactly the Fibonacci recurrence, since reaching the top by a final 1-step or a
final 2-step are the only two options and they're mutually exclusive. Only the previous two values
are ever needed, so this keeps two rolling variables instead of a full table of size n. Time O(n),
space O(1).
"""

from __future__ import annotations


def climbing_stairs(n: int) -> int:
    if n < 1:
        raise ValueError("n must be at least 1")
    if n <= 2:
        return n
    prev2, prev1 = 1, 2  # ways to reach step 1, ways to reach step 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1
