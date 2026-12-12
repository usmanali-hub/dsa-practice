"""Best Time to Buy and Sell Stock II (easy).

Given daily stock prices, you may buy and sell as many times as you like, but must sell a held
share before buying again (no holding more than one share at a time), and can only hold or sell one
share you already bought. Return the maximum total profit achievable.

Greedy approach: sum every day-to-day price increase (prices[i+1] - prices[i] whenever it's
positive). This is equivalent to buying the day before every local upswing and selling at its peak,
and it's optimal because any profitable multi-day hold can be decomposed into its individual daily
up-moves without losing any profit - buying at the start of an upswing and selling at its end nets
exactly the sum of the daily gains along the way, so there's never a reason to skip capturing a
single day's gain when it's positive.

Time: O(n), one pass.
Space: O(1).
"""

from __future__ import annotations


def max_profit(prices: list[int]) -> int:
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit
