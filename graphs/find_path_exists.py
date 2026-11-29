"""Find if Path Exists in Graph (easy).

Given n nodes labelled 0 to n-1, a list of bidirectional edges, and a source and destination,
return whether a path exists between them.

Approach: union-find (disjoint set union). Union every edge's two endpoints, then check whether
source and destination end up in the same set. Path-compression on find and union-by-size keep
each operation close to O(1) amortised, so the whole thing runs in effectively linear time in the
number of edges - faster to reason about here than a BFS/DFS would be, since "are these two nodes
connected at all" is exactly what union-find is for, with no need to reconstruct the path itself.
Time O((V + E) * alpha(V)), space O(V).
"""

from __future__ import annotations


class _UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]


def valid_path(n: int, edges: list[list[int]], source: int, destination: int) -> bool:
    if source == destination:
        return True
    uf = _UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.find(source) == uf.find(destination)
