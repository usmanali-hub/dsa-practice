"""Missing Number (easy).

Given an array containing n distinct numbers taken from the range [0, n], return the one number in
that range that is missing from the array.

Gauss-sum approach: the sum of every integer from 0 to n is n * (n + 1) // 2. Subtract the actual
sum of the array from that expected sum; whatever remains is the missing number, since every other
value cancels out.

Time: O(n), one pass to sum the array.
Space: O(1).
"""

from __future__ import annotations


def missing_number(nums: list[int]) -> int:
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)
