"""Plus One (easy).

Given a non-negative integer represented as an array of its digits (most significant digit first),
add one to the number and return the resulting array of digits.

Walk the digits from the end: if a digit is less than 9, incrementing it is enough and we're done -
no carry propagates further. If it's 9, it becomes 0 and the carry continues to the digit to its
left. If the carry runs off the front of the array (e.g. [9, 9, 9] -> [1, 0, 0, 0]), prepend a 1.

Time: O(n), one pass from the end (plus, rarely, building a new list of length n+1).
Space: O(1) extra beyond the output array in the common case; O(n) in the all-nines case.
"""

from __future__ import annotations


def plus_one(digits: list[int]) -> list[int]:
    result = digits[:]
    for i in range(len(result) - 1, -1, -1):
        if result[i] < 9:
            result[i] += 1
            return result
        result[i] = 0
    return [1, *result]
