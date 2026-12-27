import sys
import heapq
input = sys.stdin.readline

def find(parent,x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def solve():
    n = int(input())

    matrix = [list(map(int ,input().split())) for _ in range(n)]

    edges = []
    for i in range(n):
        for j in range(n):
            if i < j:
                edges.append((matrix[i][j],i,j))

    edges.sort()
    parent = list(range(n+1))
    total = 0
    cnt = 0

    for c, a, b in edges:
        ra, rb = find(parent,a), find(parent,b)
        if ra != rb:
            parent[ra] = rb
            cnt+=1
            total+=c
            if cnt == n-1:
                break

    print(total)
solve()