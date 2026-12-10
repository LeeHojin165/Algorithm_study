# r,g,b 중 하나를 색칠한 그림, 그림은 몇 개의 구역으로 나뉨, 상하좌우 인접 글자는 같은 구역에 속한다

# 적녹색약은 빨간색과 초록색의 차이를 느끼지 못한다

# 구역의 수를 적녹색약인 사람과 아닌 사람이 봤을 때의 구역의 수

from collections import deque

n = int(input())

# 적록색약은 R과 G가 같은색
matrix = [list(input()) for _ in range(n)]

# 색약 O
visitedO = [[False] * n for _ in range(n)]

# 색약 X
visitedX = [[False] * n for _ in range(n)]

resultO = 0
resultX = 0
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

for i in range(n):
    for j in range(n):
        if not visitedO[i][j]:
            q = deque([(i, j, matrix[i][j])])
            visitedO[i][j] = True

            while q:
                r, c, color = q.popleft()

                for dir in range(4):
                    nr = r + dr[dir]
                    nc = c + dc[dir]

                    if 0 <= nr < n and 0 <= nc < n and not visitedO[nr][nc]:

                        if color in ['R', 'G'] and matrix[nr][nc] in ['R', 'G']:
                            visitedO[nr][nc] = True
                            q.append((nr, nc, matrix[nr][nc]))

                        elif color == 'B' and matrix[nr][nc] == 'B':
                            visitedO[nr][nc] = True
                            q.append((nr, nc, matrix[nr][nc]))
            resultO += 1

        if not visitedX[i][j]:
            q = deque([(i, j, matrix[i][j])])
            visitedX[i][j] = True

            while q:
                r, c, color = q.popleft()

                for dir in range(4):
                    nr = r + dr[dir]
                    nc = c + dc[dir]

                    if 0 <= nr < n and 0 <= nc < n and not visitedX[nr][nc] and color == matrix[nr][nc]:
                        visitedX[nr][nc] = True
                        q.append((nr, nc, matrix[nr][nc]))
            resultX += 1

print(resultX, resultO)