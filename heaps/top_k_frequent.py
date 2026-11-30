"""Top K Frequent Elements (medium).

Given an integer array, return the k most frequent elements, in any order.

Approach: count frequencies with a dict, then keep a min-heap of size k keyed by frequency - the
same "bounded heap" pattern as find_kth_largest, applied to (frequency, value) pairs instead of
raw values, so the heap only ever holds the current top-k candidates rather than every distinct
value. Time O(n log k), space O(n) for the counts.
"""

from __future__ import annotations

import heapq
from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if k <= 0:
        return []
    counts = Counter(nums)
    heap: list[tuple[int, int]] = []
    for value, freq in counts.items():
        heapq.heappush(heap, (freq, value))
        if len(heap) > k:
            heapq.heappop(heap)
    return [value for _, value in heap]
