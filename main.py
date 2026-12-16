import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        adj = [[] for _ in range(n)]
        hubs = [next(it) for _ in range(s)]
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            if u != v:
                adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        # multi-source Dijkstra; zero-weight roads handled by the heap order
        for h in hubs:
            if dist[h] > 0:
                dist[h] = 0
                heap.append((0, h))
        count = 0
        total = 0
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            count += 1
            total += d
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        out.append(f"{count} {total}")
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    lines = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
