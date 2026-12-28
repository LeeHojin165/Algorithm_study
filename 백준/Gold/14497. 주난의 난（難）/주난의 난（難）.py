import sys
from collections import deque

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())

    x1, y1, x2, y2 = map(int, input().split())

    x1, y1, x2, y2 = x1 - 1, y1 - 1, x2 - 1, y2 - 1
    matirx = [list(input().rstrip()) for _ in range(n)]


    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    # 한번의 점프를 bfs로 접근

    result = 0
    isFind = False
    while True:

        visited = [[False] * m for _ in range(n)]
        visited[x1][y1] = True
        q = deque([(x1, y1)])
        while q:
            r, c = q.popleft()

            if r == x2 and c == y2:
                isFind = True
                break

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]
                if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc]:
                    if matirx[nr][nc] == '0':
                        visited[nr][nc] = True
                        q.append((nr, nc))
                    elif matirx[nr][nc] == '1':
                        visited[nr][nc] = True
                        matirx[nr][nc] = '0'
                    elif matirx[nr][nc] == '#':
                        visited[nr][nc] = True
                        q.append((nr, nc))



        if isFind:
            result += 1
            break
        else:
            result += 1

    print(result)


solve()
