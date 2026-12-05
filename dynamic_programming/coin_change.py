"""Coin Change (medium).

Given an array of coin denominations and a target amount, return the fewest number of coins needed
to make up that amount using an unlimited supply of each denomination, or -1 if it can't be made.

Approach: bottom-up dynamic programming over every amount from 0 to the target. ``dp[a]`` holds the
fewest coins needed to make amount ``a``, seeded as "unreachable" (``amount + 1``, a value no real
answer can reach, used instead of infinity so the final check is a plain comparison) except
``dp[0] = 0`` (zero coins for zero amount). For each amount, trying every coin that fits and taking
the best of "skip this coin" vs. "use one of this coin plus however many it takes for the
remainder" builds up every reachable amount from smaller, already-solved ones - this is what makes
it dynamic programming rather than plain recursion: each subproblem is solved once and reused via
the table instead of recomputed in every branch that needs it. A greedy "always use the largest
coin that fits" would be wrong here (e.g. coins [1, 3, 4] for amount 6: greedy picks 4+1+1 = 3
coins, but 3+3 = 2 coins is better), which is exactly the case this approach does get right. Time
O(amount * len(coins)), space O(amount).
"""

from __future__ import annotations


def coin_change(coins: list[int], amount: int) -> int:
    if amount < 0:
        raise ValueError("amount must be non-negative")
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1
