"""Subarray Sum Equals K (medium).

Given an array of integers (which may include negatives) and an integer k, return the number of
contiguous subarrays whose elements sum to exactly k.

Prefix-sum approach: as we scan left to right, keep a running prefix sum and a hash map counting how
many times each prefix sum value has been seen so far. For the current prefix sum `total`, any
earlier prefix sum equal to `total - k` marks the start of a subarray ending here that sums to k, so
we add that count to the answer. Seed the map with {0: 1} to correctly count subarrays that start at
index 0. This avoids the O(n^2) approach of checking every (start, end) pair directly.

Time: O(n), one pass with O(1) hash map operations.
Space: O(n), for the prefix-sum counts.
"""

from __future__ import annotations

from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    prefix_counts: defaultdict[int, int] = defaultdict(int)
    prefix_counts[0] = 1

    total = 0
    count = 0
    for num in nums:
        total += num
        count += prefix_counts[total - k]
        prefix_counts[total] += 1

    return count
