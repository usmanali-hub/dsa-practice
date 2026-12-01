"""Task Scheduler (medium).

Given a list of tasks (each a letter) and a cooldown ``n`` (the same task can't run again until
``n`` other slots have passed, idle or not), return the minimum number of time units to run them
all.

Approach: a max-heap of remaining counts, grouped into rounds of size ``n + 1``. Each round, pop
up to ``n + 1`` of the currently most frequent tasks, run one unit of each, and push back any with
remaining count. The task(s) that are still most frequent are always scheduled first, which is
what keeps any single task from needing to wait more rounds than necessary. A round that pops
fewer than ``n + 1`` tasks (nothing left to fill the gap) still costs a full ``n + 1`` units unless
it is the very last round, which is where the idle slots come from. Time O(total * log 26), space
O(26).
"""

from __future__ import annotations

import heapq
from collections import Counter


def least_interval(tasks: list[str], n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    counts = Counter(tasks)
    heap = [-c for c in counts.values()]
    heapq.heapify(heap)

    time = 0
    while heap:
        round_tasks = []
        for _ in range(n + 1):
            if heap:
                round_tasks.append(heapq.heappop(heap))
        for count in round_tasks:
            if count + 1 < 0:  # still has remaining occurrences after this unit
                heapq.heappush(heap, count + 1)
        # A full-width round only when more work remains; otherwise just the work actually done.
        time += (n + 1) if heap else len(round_tasks)
    return time
