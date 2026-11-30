"""Last Stone Weight (easy).

Repeatedly smash the two heaviest stones together: if they're equal both vanish, otherwise the
lighter one vanishes and the heavier one is reduced by the lighter one's weight. Return the weight
of the stone left at the end, or 0 if none remain.

Approach: a max-heap (Python's heapq is a min-heap, so store negated weights) always gives the two
current heaviest stones in O(log n). Repeating until at most one stone remains costs one heap pop
(or two) per round. Time O(n log n), space O(n).
"""

from __future__ import annotations

import heapq


def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        heaviest = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if heaviest != second:
            heapq.heappush(heap, -(heaviest - second))
    return -heap[0] if heap else 0
