"""Rotate Array (medium).

Given an array, rotate it to the right by k steps, in place (no second array of the same size).

Triple-reversal trick: rotating the whole array right by k is the same as reversing the whole
array, then reversing the first k elements, then reversing the remaining n-k elements. Each
reversal is O(n) and in place, and together they produce exactly the rotated order without any
extra array - e.g. [1,2,3,4,5,6,7] rotated by k=3: reverse all -> [7,6,5,4,3,2,1], reverse first 3
-> [5,6,7,4,3,2,1], reverse the rest -> [5,6,7,1,2,3,4].

`k` is normalized with `% n` first since rotating by a multiple of the array's length is a no-op,
and this also keeps the reversal slice bounds valid when k > n.

Time: O(n), three linear-time reversals.
Space: O(1) extra (in-place, aside from the input itself).
"""

from __future__ import annotations


def rotate_array(nums: list[int], k: int) -> list[int]:
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    if k == 0:
        return nums

    nums.reverse()
    nums[:k] = reversed(nums[:k])
    nums[k:] = reversed(nums[k:])
    return nums
