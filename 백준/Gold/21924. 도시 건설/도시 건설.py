import sys
from collections import defaultdict
input = sys.stdin.readline

def find(parent,x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def solve():
    n, m = map(int, input().split())

    edges = []
    result = 0
    for _ in range(m):
        a,b,c = map(int,input().split())
        result += c
        edges.append((c,a,b))

    edges.sort()
    parent = list(range(n+1))
    total = 0
    cnt = 0

    for c,a,b in edges:
        ra, rb = find(parent,a), find(parent,b)

        if ra != rb:
            parent[ra] = parent[rb]
            total += c
            cnt += 1
            if cnt == n-1:
                break

    result -= total
    if cnt == n-1:
        print(result)
    else:
        print(-1)







solve()