"""Shortest Path Blitz — fastest exact solver (Python 3.13 stdlib only).

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
stdin/stdout are NOT used.

Method (one Dijkstra per distinct source, never per query):
  * Edges packed into single ints (w << 15) | v and stored as flat
    per-node lists — one pass over the input, no CSR counting passes.
  * Queries grouped by source; repeated (s, t) pairs answered once.
  * Distances kept in stamp arrays (dist/seen/tmark + generation counter),
    so a new source costs O(1) setup instead of a fresh N-list.
  * Early stop: a source's search ends the moment its last distinct
    target is settled.
  * Tiny weights (max w <= 2): Dial's algorithm on a circular bucket
    array of size maxw + 1 — no heap at all, O(1) per relaxation.
  * Otherwise binary-heap Dijkstra with packed (d << 15) | u entries.
  * Exact integer arithmetic throughout — no floats anywhere, so
    answers past 2**53 stay exact. s == t answers 0 without searching.
"""

import os
from heapq import heappush, heappop


def main():
    # The harness puts exactly one case file in /input.
    name = None
    for fn in os.listdir("/input"):
        if fn.endswith(".in"):
            name = fn
            break
    if name is None:
        return
    with open("/input/" + name, "rb") as f:
        data = f.read().split()
    a = list(map(int, data))
    n = a[0]
    m = a[1]
    q = a[2]

    # One pass: pack every edge as (w << 15) | v into its source's list.
    # Nodes are numbered 0..N-1 with N <= 25000 < 2**15, so 15 bits hold v.
    adj = [[] for _ in range(n)]
    maxw = 0
    idx = 3
    for _ in range(m):
        u = a[idx]
        v = a[idx + 1]
        w = a[idx + 2]
        idx += 3
        adj[u].append((w << 15) | v)
        if w > maxw:
            maxw = w

    # Group queries by source, deduplicating (s, t) pairs on the fly.
    # by_src[s] maps target t -> list of answer indices asking for it.
    ans = [-1] * q
    by_src = {}
    qb = 3 + 3 * m
    for qi in range(q):
        s = a[qb + 2 * qi]
        t = a[qb + 2 * qi + 1]
        if s == t:
            ans[qi] = 0
            continue
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            li = d.get(t)
            if li is None:
                d[t] = [qi]
            else:
                li.append(qi)

    if by_src:
        dist = [0] * n
        seen = [0] * n
        tmark = [0] * n
        gen = 0
        if maxw <= 2:
            _solve_dial(adj, by_src, ans, dist, seen, tmark, maxw)
        else:
            _solve_heap(adj, by_src, ans, dist, seen, tmark)

    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(out.encode())


def _solve_heap(adj, by_src, ans, dist, seen, tmark):
    """Binary-heap Dijkstra per distinct source, early stop at last target."""
    gen = 0
    push = heappush
    pop = heappop
    for s, tans in by_src.items():
        if not adj[s]:
            continue  # no outgoing edge: every target stays -1
        gen += 1
        for t in tans:
            tmark[t] = gen
        dist[s] = 0
        seen[s] = gen
        heap = [s]  # packed entry (0 << 15) | s
        need = len(tans)
        while heap:
            e = pop(heap)
            d = e >> 15
            u = e & 32767
            if d != dist[u]:
                continue  # stale heap entry
            if tmark[u] == gen:
                for qi in tans[u]:
                    ans[qi] = d
                need -= 1
                if need == 0:
                    break
            for pe in adj[u]:
                nd = d + (pe >> 15)
                v = pe & 32767
                if seen[v] != gen or nd < dist[v]:
                    seen[v] = gen
                    dist[v] = nd
                    push(heap, (nd << 15) | v)


def _solve_dial(adj, by_src, ans, dist, seen, tmark, maxw):
    """Dial's algorithm per distinct source (max edge weight <= 2).

    All distances sitting in the buckets lie within [d, d + C] of the
    current distance d (C = maxw), so a circular array of C + 1 buckets
    is enough and every relaxation is O(1) with no heap. The scan for
    the next non-empty bucket advances d monotonically, at most
    C * (N - 1) steps over the whole run.
    """
    nb = maxw + 1
    gen = 0
    for s, tans in by_src.items():
        if not adj[s]:
            continue  # no outgoing edge: every target stays -1
        gen += 1
        for t in tans:
            tmark[t] = gen
        dist[s] = 0
        seen[s] = gen
        # Fresh buckets per source: an early exit (need == 0) can leave
        # unprocessed entries behind, and they must never leak into the
        # next source's run.
        buckets = [[] for _ in range(nb)]
        buckets[0].append(s)
        total = 1  # entries sitting in buckets (stale ones included)
        d = 0
        need = len(tans)
        while total > 0:
            b = buckets[d % nb]
            while b:
                u = b.pop()
                total -= 1
                if dist[u] != d:
                    continue  # stale bucket entry
                if tmark[u] == gen:
                    for qi in tans[u]:
                        ans[qi] = d
                    need -= 1
                    if need == 0:
                        total = 0
                        break
                for pe in adj[u]:
                    nd = d + (pe >> 15)
                    v = pe & 32767
                    if seen[v] != gen or nd < dist[v]:
                        seen[v] = gen
                        dist[v] = nd
                        buckets[nd % nb].append(v)
                        total += 1
            while total > 0:
                d += 1
                if buckets[d % nb]:
                    break


if __name__ == "__main__":
    main()
