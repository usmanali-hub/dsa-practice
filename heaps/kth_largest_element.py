"""Kth Largest Element in an Array (easy/medium border, usually listed easy here).

Find the kth largest element in an unsorted array (kth largest, not kth distinct).

Approach: keep a min-heap of size k. Push each number; whenever the heap grows past k, pop the
smallest - after scanning every number, the heap holds exactly the k largest seen, and its root
(the smallest of those) is the kth largest overall. Avoids a full O(n log n) sort when k is small.
Time O(n log k), space O(k).
"""

from __future__ import annotations

import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and len(nums)")
    heap: list[int] = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
