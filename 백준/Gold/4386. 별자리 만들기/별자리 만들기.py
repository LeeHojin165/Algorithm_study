import math
import sys
input = sys.stdin.readline

def find(parent,x):
    while parent[x] !=x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def solve():
    n = int(input())

    stars = [tuple(map(float,input().split())) for _ in range(n)]

    edges = []
    for i in range(n):
        for j in range(i+1,n):
            a = stars[i]
            b = stars[j]
            c = math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
            edges.append((c,i,j))

    edges.sort()
    parent = list(range(n+1))
    total = 0
    cnt = 0

    for c, a, b in edges:
        ra, rb = find(parent,a) , find(parent,b)

        if ra != rb:
            parent[ra] = rb
            total += c
            cnt += 1
            if cnt == n-1:
                break


    if cnt == n-1:
        print(round(total,2))
    else:
        print(-1)







solve()