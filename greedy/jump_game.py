"""Jump Game (medium).

Given an array of non-negative integers where each element is the maximum
jump length from that position, determine whether it's possible to reach
the last index starting from index 0.

Greedy approach: track the furthest index reachable so far. Walk the array
left to right; if the current index is ever beyond the furthest reachable
index, the end is unreachable (we got stuck before we could reach this far).
Otherwise update the furthest reachable index to max(furthest, i + nums[i]).
There's no need to track *which* jumps to take, or to try every combination
of jump lengths - only the single furthest-reach frontier matters, since any
index within it is reachable by some sequence of jumps and a bigger reach is
always at least as good as a smaller one.

Time: O(n), one pass.
Space: O(1).
"""

from __future__ import annotations


def can_jump(nums: list[int]) -> bool:
    furthest = 0
    for i, step in enumerate(nums):
        if i > furthest:
            return False
        furthest = max(furthest, i + step)
    return True
