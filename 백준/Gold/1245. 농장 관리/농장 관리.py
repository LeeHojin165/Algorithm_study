import sys
from collections import deque

input = sys.stdin.readline


def solve():
    # 산봉오리의 정의, 같은 높이를 가지는격자들의 집합
    # 그리고 인접한 격자들의 높이가 더 낮아야함
    n, m = map(int, input().split())

    result = 0

    matrix = [list(map(int, input().split())) for _ in range(n)]

    dr = [-1, -1, -1, 0, 0, 1, 1, 1]
    dc = [-1, 0, 1, -1, 1, -1, 0, 1]
    visited = [[False] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):

            if visited[i][j] or matrix[i][j] == 0:
                continue

            q = deque([(i, j)])
            visited[i][j] = True
            mountain = [(i, j)]

            while q:
                r, c = q.popleft()

                for dir in range(8):
                    nr = r + dr[dir]
                    nc = c + dc[dir]

                    if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc] and matrix[i][j] == matrix[nr][nc]:
                        visited[nr][nc] = True
                        mountain.append((nr, nc))
                        q.append((nr, nc))

            # 그리고 그 주변을 둘러보며 자기보다 더 큰게 있으면 산봉우리가 아님
            isTop = True

            for r, c in mountain:

                for dir in range(8):
                    nr = r + dr[dir]
                    nc = c + dc[dir]

                    if 0 <= nr < n and 0 <= nc < m:
                        if matrix[nr][nc] > matrix[i][j]:
                            isTop = False
                            break

                if not isTop:
                    break

            if isTop:
                #print(mountain)
                result += 1
    print(result)


solve()
