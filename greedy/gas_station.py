"""Gas Station (medium).

There are n gas stations in a circle, each with gas[i] fuel and costing
cost[i] fuel to drive from station i to station i+1 (wrapping around).
Starting with an empty tank at some station, return the starting station
index that lets a trip complete the full circle, or -1 if no such start
exists. The answer is guaranteed unique if it exists.

Greedy approach: if the total gas across all stations is less than the
total cost, no starting point can work at all - return -1 immediately.
Otherwise, walk the stations once, tracking a running tank total starting
from a candidate start index 0. Whenever the running total goes negative at
station i, the current candidate start cannot reach past i - and crucially,
neither can *any* station between the current candidate and i: each of
those would arrive at i with a tank that's a prefix sum no larger than the
current candidate's (since the current candidate accumulated the most
favorable possible surplus up to that point). So the next candidate start
is pushed all the way to i + 1, and the running total resets to 0. Because
the overall total is non-negative (checked up front), exactly one such walk
suffices to find the unique valid start.

Time: O(n), one pass.
Space: O(1).
"""

from __future__ import annotations


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    total_surplus = 0
    running_surplus = 0
    start = 0

    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total_surplus += diff
        running_surplus += diff
        if running_surplus < 0:
            start = i + 1
            running_surplus = 0

    return start if total_surplus >= 0 else -1
