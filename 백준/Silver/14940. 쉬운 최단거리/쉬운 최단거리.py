from collections import deque

n, m = map(int, input().split())

# 목표 지점에서 모든 지점까지의 거리, 0은 갈수 없는 땅, 1은 갈 수 있음 갈 수 있는데 도달 못하는 땅이면 -1 출력

matrix = [list(map(int, input().split())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]
q = deque([])
for i in range(n):
    for j in range(m):

        if matrix[i][j] == 2:
            q.append((i, j, 0))

            visited[i][j] = True
            matrix[i][j] = 0
            break

while q:
    r, c, dist = q.popleft()

    for dir in range(4):
        nr = r + dr[dir]
        nc = c + dc[dir]

        if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc] and matrix[nr][nc] == 1:
            visited[nr][nc] = True
            matrix[nr][nc] = dist + 1
            q.append((nr, nc, dist + 1))

# 두번째면 1인 애들을 -1로 바꿈
for i in range(n):
    for j in range(m):
        if not visited[i][j] and matrix[i][j] == 1:
            matrix[i][j] = -1

for r in range(n):
    for c in range(m):
        print(matrix[r][c], end=" ")
    print()
