import sys
input = sys.stdin.readline

def find(parent,x):
    if parent[x] != x:
        parent[x] = find(parent,parent[x])
    return parent[x]

def solve():
    n, m = map(int,input().split())

    edges = []

    for _ in range(m):
        a,b,c = map(int,input().split())
        edges.append((c,a,b))

    parent = list(range(n+1))
    edges.sort()
    total = 0
    count = 0
    #최소 스패닝 트리를 만들고 가장 비쌌던 c를 뺴면 됨
    max_c = 0
    for c, a, b in edges:
        ra, rb = find(parent,a), find(parent,b)

        if ra != rb:
            parent[ra] = rb
            count += 1
            total += c
            max_c = max(c, max_c)
            if count == n-1:
                break

    print(total-max_c)



solve()