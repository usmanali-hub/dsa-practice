"""Reorganize String (medium).

Rearrange the characters of ``s`` so no two adjacent characters are the same, or report that it's
impossible.

Approach: a max-heap on character counts. Repeatedly pop the two currently most frequent distinct
characters, append one of each to the result (never the same character twice in a row), and push
back whatever remains of each. Popping two at a time, not one, is what guarantees the result
never repeats consecutively even with ties, since the second-most-frequent character is always
available to interleave against the most frequent one - no feasible arrangement can ever be
missed by greedily taking the top two. Impossible exactly when one character's count exceeds
``(len(s) + 1) // 2``, checked up front rather than discovered by running out of partners
mid-build. Time O(n log k) for k distinct characters, space O(k).
"""

from __future__ import annotations

import heapq
from collections import Counter


def reorganize_string(s: str) -> str:
    counts = Counter(s)
    if counts and max(counts.values()) > (len(s) + 1) // 2:
        return ""

    heap = [(-count, char) for char, count in counts.items()]
    heapq.heapify(heap)

    result: list[str] = []
    while heap:
        count1, char1 = heapq.heappop(heap)
        result.append(char1)
        if not heap:
            # Nothing left to interleave with; only fine if char1 was the very last character.
            if count1 + 1 != 0:
                return ""
            break
        count2, char2 = heapq.heappop(heap)
        result.append(char2)
        if count1 + 1 < 0:
            heapq.heappush(heap, (count1 + 1, char1))
        if count2 + 1 < 0:
            heapq.heappush(heap, (count2 + 1, char2))
    return "".join(result)
