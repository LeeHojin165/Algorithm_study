import sys
from collections import deque

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())

    matrix = [list(map(int, input().split())) for _ in range(n)]
    # s초 뒤 x,y에 존재하는 바이러스
    s, x, y = map(int, input().split())

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    q = deque([])
    for r in range(n):
        for c in range(n):
            if matrix[r][c] != 0:
                q.append((matrix[r][c], r, c))

    q = deque(sorted(q))
    time = 0
    while q:
        if time == s:
            break

        for _ in range(len(q)):
            virus, r, c = q.popleft()

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < n and 0 <= nc < n and matrix[nr][nc] == 0:
                    matrix[nr][nc] = virus
                    q.append((virus, nr, nc))

        time += 1

    # for row in matrix:
    #     print(row)
    # print()
    print(matrix[x - 1][y - 1])


solve()
