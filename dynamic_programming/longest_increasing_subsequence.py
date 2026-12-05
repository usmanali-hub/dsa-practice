"""Longest Increasing Subsequence (medium).

Given an array of integers, return the length of the longest strictly increasing subsequence
(elements don't need to be contiguous, just in increasing order and in their original relative
order).

Approach: bottom-up dynamic programming. ``dp[i]`` is the length of the longest increasing
subsequence that *ends* at index i. For each index i, checking every earlier index j and - whenever
``nums[j] < nums[i]`` - extending the subsequence ending at j by one (``dp[i] = dp[j] + 1``) builds
up every index's answer from already-solved smaller subproblems, which is what makes it DP rather
than checking every subsequence directly (there are exponentially many of those). Every index
starts at ``dp[i] = 1`` (the element on its own is a subsequence of length 1), and the overall
answer is the largest value anywhere in the table, not necessarily the last one (the longest
subsequence doesn't have to end at the final element). Time O(n^2) (the classic DP form - there's an
O(n log n) patience-sorting variant using binary search, not used here since it obscures the actual
recurrence this practice problem is meant to drill), space O(n) for the table.
"""

from __future__ import annotations


def longest_increasing_subsequence(nums: list[int]) -> int:
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
