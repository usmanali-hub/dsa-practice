"""Generate Parentheses (medium).

Given n pairs of parentheses, return every well-formed combination.

Approach: backtracking tracking two counts - how many '(' and ')' have been placed so far. A '('
can always be added as long as fewer than n have been used; a ')' can only be added when it
wouldn't outnumber the '(' placed before it (``close < open``), which is exactly the condition
that keeps every prefix balanced (never more closes than opens at any point) without needing to
validate the string after the fact. A result is recorded once both counts reach n. Time O(4^n /
sqrt(n)) (the nth Catalan number, times O(n) to build each string - the usual bound for this
problem), space O(n) for the recursion stack.
"""

from __future__ import annotations


def generate_parentheses(n: int) -> list[str]:
    if n < 1:
        raise ValueError("n must be at least 1")
    result: list[str] = []
    current: list[str] = []

    def backtrack(open_count: int, close_count: int) -> None:
        if open_count == n and close_count == n:
            result.append("".join(current))
            return
        if open_count < n:
            current.append("(")
            backtrack(open_count + 1, close_count)
            current.pop()
        if close_count < open_count:
            current.append(")")
            backtrack(open_count, close_count + 1)
            current.pop()

    backtrack(0, 0)
    return result
