
import sys
from array import array

input = sys.stdin.readline

def solve():
    n, k = map(int, input().split())
    s = input().strip()

    adj = [[] for _ in range(n)]

    for _ in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        adj[u].append(v)
        adj[v].append(u)

    parent = [-1] * n
    order = [0]

    for u in order:
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)

    dp0 = [None] * n
    dp1 = [None] * n
    sz = [1] * n

    ans = 1
    NEG = -1

    for u in reversed(order):
        a = array('i', [NEG]) * (k + 1)
        b = array('i', [NEG]) * (k + 1)

        a[0] = b[0] = 1

        for v in adj[u]:
            if parent[v] != u:
                continue

            x = dp0[v]
            y = dp1[v]

            wd = (ord(s[u]) - ord(s[v])) % 26
            wu = (ord(s[v]) - ord(s[u])) % 26

            na = array('i', a)
            nb = array('i', b)

            lim1 = min(k, 25 * (sz[u] - 1))
            lim2 = min(k, 25 * (sz[v] - 1))

            for c1 in range(lim1 + 1):
                av = a[c1]
                bv = b[c1]

                if av < 1 and bv < 1:
                    continue

                max_c2 = min(lim2, k - c1)

                for c2 in range(max_c2 + 1):
                    xv = x[c2]
                    if xv < 1:
                        continue

                    nc = c1 + c2 + wd

                    if nc <= k:
                        val = av + xv
                        if av > 0 and val > na[nc]:
                            na[nc] = val

                        val = bv + xv
                        if bv > 0 and val > nb[nc]:
                            nb[nc] = val

                    if av > 0 and y[c2] > 0:
                        nc = c1 + c2 + wu
                        if nc <= k:
                            val = av + y[c2]
                            if val > nb[nc]:
                                nb[nc] = val

            a, b = na, nb
            sz[u] += sz[v]

            dp0[v] = None
            dp1[v] = None

        dp0[u] = a
        dp1[u] = b

        ans = max(ans, max(b))

    print(ans)


t = int(input())
for _ in range(t):
    solve()
