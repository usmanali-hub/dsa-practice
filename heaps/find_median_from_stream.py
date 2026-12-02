"""Find Median from Data Stream (hard).

Support two operations as numbers arrive one at a time: ``add_num(n)`` and ``find_median()``.

Approach: keep two heaps that between them hold every number seen so far, balanced so their sizes
never differ by more than one. ``low`` is a max-heap (Python's heapq is min-only, so values are
negated) holding the smaller half; ``high`` is a min-heap holding the larger half. Every value in
``low`` is <= every value in ``high``, so the median is always at the top of one or both heaps -
no scan, no sort, ever. Each ``add_num`` pushes into one heap and, if that unbalances the sizes by
more than one, moves the top of the larger heap over to the other. Time O(log n) per add, O(1) per
median lookup, space O(n).
"""

from __future__ import annotations

import heapq


class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []  # max-heap (negated) of the smaller half
        self._high: list[int] = []  # min-heap of the larger half

    def add_num(self, num: int) -> None:
        if self._low and num > -self._low[0]:
            heapq.heappush(self._high, num)
        else:
            heapq.heappush(self._low, -num)

        # Rebalance so sizes never differ by more than one.
        if len(self._low) > len(self._high) + 1:
            heapq.heappush(self._high, -heapq.heappop(self._low))
        elif len(self._high) > len(self._low) + 1:
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def find_median(self) -> float:
        if not self._low and not self._high:
            raise ValueError("no numbers added yet")
        if len(self._low) == len(self._high):
            return (-self._low[0] + self._high[0]) / 2
        return float(-self._low[0]) if len(self._low) > len(self._high) else float(self._high[0])
