"""Maximum Subarray (easy).

Given an array of integers (possibly negative), return the largest possible sum of a contiguous
subarray (at least one element).

Approach: Kadane's algorithm - a one-pass bottom-up dynamic program. ``best_ending_here`` is the
largest sum of any subarray that ends exactly at the current index: either it extends the previous
best subarray by adding the current element, or - if the previous best was negative and would only
drag the sum down - it restarts fresh from the current element alone. That's the recurrence
``best_ending_here = max(num, best_ending_here + num)``, built from the immediately preceding
subproblem the same way ``climbing_stairs`` and ``house_robber`` are; the answer overall is the
largest ``best_ending_here`` seen at any index, not necessarily the last one, since the best
subarray doesn't have to end at the final element. Time O(n), space O(1).
"""

from __future__ import annotations


def maximum_subarray(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must contain at least one element")
    best_ending_here = best_overall = nums[0]
    for num in nums[1:]:
        best_ending_here = max(num, best_ending_here + num)
        best_overall = max(best_overall, best_ending_here)
    return best_overall
