import os
from heapq import heappop, heappush

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]
    q = a[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = a[idx]
        v = a[idx + 1]
        w = a[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    # Group queries by source, then by target (repeated pairs share one answer).
    by_src = {}
    for qi in range(q):
        s = a[idx]
        t = a[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    # Versioned distance/seen arrays: no per-source allocation, no dict hashing.
    # dist holds this source's distances only where seen == mark.
    dist = [0] * n
    seen = [0] * n
    mark = 0
    pop = heappop
    push = heappush
    for s, targets in by_src.items():
        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        rem = len(targets)
        while heap:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            if u in targets:
                for qi in targets[u]:
                    ans[qi] = d
                rem -= 1
                if rem == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))

    stem = name.rsplit(".", 1)[0] if "." in name else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


main()
