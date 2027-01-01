import math
import sys

input = sys.stdin.readline


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]

    return x

def union(parent,a,b):
    ra, rb = find(parent,a), find(parent,b)

    if ra == rb:
        return False
    else:
        parent[ra] = rb
        return True


def solve():
    n, m = map(int, input().split())

    edges = []

    gods = []
    for _ in range(n):
        x, y = map(int, input().split())
        gods.append((x, y))

    for i in range(n):
        for j in range(i + 1, n):
            a = gods[i]
            b = gods[j]
            c = math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

            edges.append((c, i+1, j+1))

    edges.sort()


    parent = list(range(n + 1))
    total = 0
    cnt = 0

    components = n
    for _ in range(m):
        a, b = map(int, input().split())
        if union(parent,a,b):
            components -= 1

    # print(parent)
    # print(edges)

    for c, a, b in edges:

        if components == 1:
            break

        if union(parent,a,b):
            total += c
            components -= 1



    print(f"{round(total, 2) :.2f}")


solve()
