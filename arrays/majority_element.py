"""Majority Element (easy).

Given an array of size n, return the element that appears more than floor(n/2) times. The problem
guarantees such an element always exists.

Boyer-Moore voting approach: track a single candidate and a count. Walk the array; if count is 0,
adopt the current element as the new candidate. Increment count when the current element matches
the candidate, decrement otherwise. Because the majority element appears more than every other
element combined, it can never be fully "cancelled out" by non-matching elements, so whatever
candidate survives to the end is guaranteed to be the majority element - no need to actually count
anything until the very end (the guarantee that a majority exists means a final verification pass
isn't even necessary here, though a general-purpose version without that guarantee would add one).

Time: O(n), one pass.
Space: O(1).
"""

from __future__ import annotations


def majority_element(nums: list[int]) -> int:
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    assert candidate is not None
    return candidate
