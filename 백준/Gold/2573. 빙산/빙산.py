# 지구 온난화로 인해 북극의 빙산이 녹고 있다.
from collections import deque
import sys

input = sys.stdin.readline
# 그림 1과 같이 2차원 배열에 표시

# 빙산 이외의 바다에 해당되는 칸에는 0이 저장됨
# 일년마다 동서남북 네 방향으로 붙어있는 0이 저장된 칸의 개수만큼 줄어든다.

# 한덩어리의 빙산이 주어질 때 두 덩어리 이상으로 분리되는 최초의 시간을 구하는 프로그램 작성

n, m = map(int, input().split())

matrix = [list(map(int, input().split())) for _ in range(n)]
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

year = 0

ices = []
for r in range(n):
    for c in range(m):
        if matrix[r][c] != 0:
            ices.append((r, c))

while True:

    adds = []
    year += 1
    # 돌면서 녹는 빙산 변화량 계산
    for r, c in ices:
        if matrix[r][c] != 0:
            cnt = 0
            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < n and 0 <= nc < m and matrix[nr][nc] == 0:
                    cnt += 1
            adds.append((r, c, cnt))

    # 변화량 적용
    for row, col, cnt in adds:
        matrix[row][col] -= cnt
        if matrix[row][col] <= 0:
            matrix[row][col] = 0

    #빙산 제거
    ices = [(r,c) for r,c in ices if matrix[r][c]]

    # bfs 돌리면서 한덩어리가 아니면 break
    # for row in matrix:
    #     print(row)
    # print()

    willVisit = set(ices)
    if ices:
        row = ices[0][0]
        col = ices[0][1]
        q = deque([(row, col)])
        willVisit.remove((row,col))
        while q:
            r, c = q.popleft()

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if (nr,nc) in willVisit and matrix[nr][nc] != 0:
                    willVisit.remove((nr,nc))
                    q.append((nr, nc))

        # 아직 방문 할애가 남아있으면 break
        if willVisit:
            break
    else:
        year = 0
        break

print(year)

# 시간 복잡도 개선 방안
# 1. 배열에서 remove하지 말고 새로 만들 것. remove는 인덱스 일일히 찾아서 없애야해서 시간 오래걸림