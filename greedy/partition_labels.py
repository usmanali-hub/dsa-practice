"""Partition Labels (medium).

Given a string s, partition it into as many parts as possible so that each letter appears in at
most one part, and return the list of part lengths. (Every occurrence of a letter must stay within
a single part, so a letter that appears both near the start and far later forces everything
between those two occurrences into the same part.)

Greedy approach: first record the last index at which each letter appears anywhere in the string.
Then scan left to right, tracking the furthest "end" any letter seen so far requires (the max of
their last-occurrence indices). Whenever the current index reaches that furthest-required end, the
current partition can be closed here - every letter seen in it has had its last occurrence
accounted for, so this is the earliest safe cut point. Record the partition's length and start the
next one from the following index.

Time: O(n), one pass to record last occurrences plus one pass to partition.
Space: O(1) extra (the last-occurrence map has at most 26 entries for lowercase letters).
"""

from __future__ import annotations


def partition_labels(s: str) -> list[int]:
    last_occurrence = {char: i for i, char in enumerate(s)}

    partitions: list[int] = []
    start = 0
    end = 0
    for i, char in enumerate(s):
        end = max(end, last_occurrence[char])
        if i == end:
            partitions.append(end - start + 1)
            start = i + 1

    return partitions
