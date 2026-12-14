import sys
from collections import deque
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
matrix = [list(map(int, input().rstrip())) for _ in range(n)]

# nxm 행렬
# 최단 경로로 이동, 벽 부수기 허용 한개까지

# bfs인데, 상태가 두개임 벽을 부쉈는지 안부쉈는지

q = deque([(1, 0, 0, 0)])
visited = [[[False] * 2 for _ in range(m)] for _ in range(n)]
visited[0][0][0] = False

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]
result = float('inf')
while q:
    dist, r, c, CrashWallCnt = q.popleft()

    if r == n - 1 and c == m - 1:
        result = min(result, dist)
        break

    for dir in range(4):
        nr = r + dr[dir]
        nc = c + dc[dir]

        if 0 <= nr < n and 0 <= nc < m :
            # 벽이 아니면
            if matrix[nr][nc] == 0 and not visited[nr][nc][CrashWallCnt]:
                # 그냥 거리 1늘리면서 끝남
                visited[nr][nc][CrashWallCnt] = True
                q.append((dist + 1, nr, nc, CrashWallCnt))
            # 벽이면
            elif CrashWallCnt < 1 and matrix[nr][nc] == 1 and not visited[nr][nc][CrashWallCnt + 1]:
                visited[nr][nc][CrashWallCnt + 1] = True
                q.append((dist + 1, nr, nc, CrashWallCnt + 1))

if result == float('inf'):
    print(-1)
else:
    print(result)