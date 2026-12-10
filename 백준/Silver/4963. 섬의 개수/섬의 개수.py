# 지도의 너비w와 높이 h가 주어진다. 1은 땅 0은 바다 섬의 개수 출력
from collections import deque

results = []
while True:
    w, h = map(int, input().split())

    if w == 0 and h == 0:
        break

    matrix = [list(map(int, input().split())) for i in range(h)]

    visited = [[False] * w for _ in range(h)]
    # 8방향
    dr = [-1, -1, -1, 0, 0, 1, 1, 1]
    dc = [-1, 0, 1, -1, 1, -1, 0, 1]

    result = 0
    for r in range(h):
        for c in range(w):
            if matrix[r][c] == 1 and not visited[r][c]:
                q = deque([(r, c)])
                visited[r][c] = True

                while q:
                    cur_r, cur_c = q.popleft()

                    for dir in range(8):
                        nr = cur_r + dr[dir]
                        nc = cur_c + dc[dir]

                        if 0 <= nr < h and 0 <= nc < w and matrix[nr][nc] == 1 and not visited[nr][nc]:
                            visited[nr][nc] = True
                            q.append((nr, nc))
                result += 1

    results.append(result)

for re in results:
    print(re)
