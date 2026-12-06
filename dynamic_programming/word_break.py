"""Word Break (easy).

Given a string and a dictionary of words, return whether the string can be segmented into a
space-separated sequence of one or more dictionary words (each word may be reused any number of
times).

Approach: bottom-up dynamic programming over string positions. ``dp[i]`` is True if ``s[:i]`` (the
prefix of length i) can be fully segmented into dictionary words. ``dp[0] = True`` is the base case
(the empty prefix is trivially "segmented" - nothing to split). For each position i, checking every
earlier position j where ``dp[j]`` is already True and ``s[j:i]`` is a dictionary word extends an
already-solved segmentable prefix by one more word, which is what makes this DP rather than trying
every possible split recursively (there are exponentially many of those, with enormous
re-computation of the same sub-strings). The answer is ``dp[len(s)]``: can the whole string be
segmented. Time O(n^2) (checking every pair of positions, each substring lookup O(1) against a word
set), space O(n) for the table.
"""

from __future__ import annotations


def word_break(s: str, word_dict: list[str]) -> bool:
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]
