t = int(input())

def find(parent,x):
    if parent[x] != x:
        parent[x] = find(parent,parent[x])
    return parent[x]

for tc in range(1,t+1):
    n, m = map(int,input().split())

    edges = []
    for _ in range(m):
        a,b = map(int,input().split())
        edges.append((a,b))

    parent = list(range(n+1))
    count = 0

    for a, b in edges:
        ra, rb = find(parent,a), find(parent,b)
        if ra != rb:
            parent[ra] = rb
            count += 1
            if count == n-1:
                break

    print(count)
