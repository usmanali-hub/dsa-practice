"""Assign Cookies (easy).

Each child i has a greed factor g[i] - the minimum cookie size that will
content them. Each cookie j has a size s[j]. A cookie can satisfy a child
only if its size is at least that child's greed factor, and each cookie can
go to at most one child. Return the maximum number of children that can be
content.

Greedy approach: sort both lists. Walk the sorted cookies from smallest to
largest, and for each cookie try to satisfy the least-greedy unsatisfied
child first. If the smallest remaining cookie can satisfy the least-greedy
remaining child, use it on them (giving a bigger cookie to a less-greedy
child would only waste capacity that a greedier child might have needed).
If it can't satisfy even the least-greedy child, no later (greedier) child
can be satisfied by it either, so discard the cookie and move to the next,
larger one.

Time: O(n log n + m log m) for the two sorts, O(n + m) for the single pass.
Space: O(1) beyond the sort.
"""

from __future__ import annotations


def find_content_children(greed: list[int], sizes: list[int]) -> int:
    greed_sorted = sorted(greed)
    sizes_sorted = sorted(sizes)

    child = 0
    content = 0
    for size in sizes_sorted:
        if child == len(greed_sorted):
            break
        if size >= greed_sorted[child]:
            content += 1
            child += 1
    return content
