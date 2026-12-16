"""3Sum (medium).

Given an integer array, return all unique triplets [a, b, c] (as sets of values, not indices) that
sum to zero.

Approach: sort the array first, then fix each element in turn as the smallest of a triplet and use
a two-pointer sweep over the rest for the other two - the classic 3Sum-via-sorted-two-pointers
reduction. Sorting also makes duplicate-skipping straightforward: skip over a repeated "first"
value entirely (it would only reproduce triplets already found), and after a valid triplet, skip
past any repeated values at both the low and high pointers before continuing the sweep.

Time: O(n^2) - O(n log n) sort plus an O(n) two-pointer sweep for each of n starting positions.
Space: O(1) extra beyond the sort and the output (ignoring the sort's own space).
"""

from __future__ import annotations


def three_sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    n = len(nums)
    triplets: list[list[int]] = []

    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if nums[i] > 0:
            break  # smallest value is already positive; no triplet summing to 0 is possible

        low, high = i + 1, n - 1
        while low < high:
            total = nums[i] + nums[low] + nums[high]
            if total < 0:
                low += 1
            elif total > 0:
                high -= 1
            else:
                triplets.append([nums[i], nums[low], nums[high]])
                low += 1
                high -= 1
                while low < high and nums[low] == nums[low - 1]:
                    low += 1
                while low < high and nums[high] == nums[high + 1]:
                    high -= 1

    return triplets
