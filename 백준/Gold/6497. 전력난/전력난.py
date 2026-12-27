import sys
input = sys.stdin.readline


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def solve():
    while True:
        m, n = map(int, input().split())

        if m == 0 and n == 0:
            break

        edges = []
        total = 0
        for _ in range(n):
            x, y, z = map(int, input().split())
            total += z
            edges.append((z, x, y))

        edges.sort(key=lambda x:x[0])
        parent = list(range(n + 1))
        part = 0
        count = 0

        for z, x, y in edges:
            px, py = find(parent, x), find(parent, y)

            if px != py:
                parent[px] = py
                count += 1
                part += z
                if count == m - 1:
                    break

        print(total-part)

solve()