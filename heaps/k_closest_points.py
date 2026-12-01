"""K Closest Points to Origin (easy/medium).

Given a list of 2D points, return the k points closest to the origin (0, 0), in any order.

Approach: a bounded max-heap of size k, same pattern as find_kth_largest but inverted - push
negated squared distances (skipping the sqrt, which doesn't change the ordering), and pop the
farthest whenever the heap grows past k. What remains after scanning every point is exactly the k
closest. Time O(n log k), space O(k).
"""

from __future__ import annotations

import heapq


def k_closest(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    if not 1 <= k <= len(points):
        raise ValueError("k must be between 1 and len(points)")
    heap: list[tuple[int, tuple[int, int]]] = []
    for x, y in points:
        neg_dist_sq = -(x * x + y * y)
        heapq.heappush(heap, (neg_dist_sq, (x, y)))
        if len(heap) > k:
            heapq.heappop(heap)
    return [point for _, point in heap]
