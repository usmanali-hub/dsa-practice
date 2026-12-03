"""Palindrome Partitioning (medium).

Given a string, return every way to partition it into substrings that are all palindromes.

Approach: backtracking over cut points. At each position, try every prefix of the remaining
suffix that is itself a palindrome, take it as the next piece, and recurse on what's left; when
nothing remains, the current list of pieces is a complete valid partition. Checking "is this
prefix a palindrome" before recursing - rather than recursing first and discarding bad results
after - prunes whole branches of non-palindromic prefixes immediately instead of exploring them.
Time O(n * 2^n) worst case (2^n partitions of an all-same-character string, O(n) per palindrome
check), space O(n) for the recursion stack.
"""

from __future__ import annotations


def _is_palindrome(s: str) -> bool:
    return s == s[::-1]


def partition(s: str) -> list[list[str]]:
    result: list[list[str]] = []
    current: list[str] = []

    def backtrack(start: int) -> None:
        if start == len(s):
            result.append(list(current))
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if _is_palindrome(piece):
                current.append(piece)
                backtrack(end)
                current.pop()

    backtrack(0)
    return result
