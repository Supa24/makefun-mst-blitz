import os


def main():
    name = os.listdir('/input')[0]
    toks = open('/input/' + name, 'rb').read().split()
    n = int(toks[0])
    m = int(toks[1])
    if m < n - 1:
        answer = -1
    else:
        # Pack each edge into one int (w, u, v) so sorting is a fast
        # C-level sort of plain ints; u and v fit in 16 bits (n <= 50000).
        edges = [w << 32 | u << 16 | v
                 for u, v, w in zip(map(int, toks[2::3]),
                                    map(int, toks[3::3]),
                                    map(int, toks[4::3]))
                 if u != v]
        edges.sort()
        parent = [-1] * n  # root holds negative component size
        total = 0
        need = n - 1
        for e in edges:
            u = e >> 16 & 65535
            v = e & 65535
            pu = parent[u]
            while pu >= 0:
                u = pu
                pu = parent[u]
            pv = parent[v]
            while pv >= 0:
                v = pv
                pv = parent[v]
            if u != v:
                if parent[u] > parent[v]:
                    u, v = v, u
                parent[u] += parent[v]
                parent[v] = u
                total += e >> 32
                need -= 1
                if not need:
                    break
        answer = total if not need else -1
    open('/output/' + name[:-2] + 'out', 'w').write(str(answer) + '\n')


main()
