# 바이러스 확산을 막기 위해 연구소에 벽을 세운다

# n x m인 직사각형, 새로 세울 수 있는 벽은 3개,

# 2는 바이러스 1은 벽 0은 빈칸

# 바이러스가 다 퍼진 뒤에 0인 곳을 안전 영역이라고 하고,

# 안전 영역 크기의 최댓값을 구하는 프로그램

# 연구소 크기 자체가 작아서 벽을 완탐으로 돌려도 될거 같음
from collections import deque
import sys

def bfs(matrix):
    global n, m

    visited = [[False] * m for _ in range(n)]
    q = deque([])
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    for r in range(n):
        for c in range(m):
            # 바이러스면 퍼트린다.
            if matrix[r][c] == 2:
                q.append((r, c))
                visited[r][c] = True

    #바이러스 확산
    while q:
        row, col = q.popleft()

        for dir in range(4):
            nr = row + dr[dir]
            nc = col + dc[dir]
            if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc] and matrix[nr][nc] != 1:
                visited[nr][nc] = True
                q.append((nr,nc))

    #남은 안전영역의 개수 세기
    cnt = 0
    for r in range(n):
        for c in range(m):
            if matrix[r][c] == 0 and not visited[r][c]:
                cnt += 1

    return cnt


def backtrack(matrix,visited, wall_cnt):
    global n, m, result
    if wall_cnt == 3:
        # for row in matrix:
        #     print(row)
        # print()
        result = max(bfs(matrix),result)
        return
    else:
        for r in range(n):
            for c in range(m):
                if matrix[r][c] == 0 and not visited[r][c]:
                    matrix[r][c] = 1
                    visited[r][c] = True
                    backtrack(matrix,visited, wall_cnt + 1)
                    matrix[r][c] = 0
                    visited[r][c] = False
    return

n, m = map(int, input().split())

matrix = [list(map(int, input().split())) for _ in range(n)]
result = -1
# 백트래킹 안에 bfsㄷㄷ
visited = [[False] * m for _ in range(n)]
backtrack(matrix, visited,0)
print(result)