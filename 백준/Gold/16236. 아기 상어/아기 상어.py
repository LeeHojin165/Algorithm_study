import sys
import heapq
from collections import deque

input = sys.stdin.readline

# nxn 크기의 공간에 물고기 m마리 아기 상어 1마리
# 아기 상어와 물고기는 모두 크기를 가짐, 크기가 자연수
# 아기 상어의 크기는 2, 1초에 상하좌우로 인접한 한칸씩 이동

# 아기 상어는 자신의 크기보다 큰 물고기가 있는 칸은 지나갈 수 없고,
# 나머지 칸은 모두 지나갈 수 있다.
# 아기 상어는 자신의 크기보다 작은 물고기만 먹을 수 있다.
# 크기가 큰 물고기는 먹는거x, 지나가는거 o

# 이동할지 결정하는 방법
# 물고기가 공간에 없으면 엄마 상어에게 도움 요청
# 먹을 수 있는 물고기가  1마리면 먹으러 감
# 1마리보다 많으면 가장 가까운 물고기를 먹으러 감
#   거리는 아기 상어가 있는 칸에서 물고기가 있는 칸으로 이동할 때, 지나가는 칸의 개수의 최소값
#   거리가 가까운 물고리가 많다면 가장 위의 물고기, 그중에서도 가장 왼쪽

# 아기 상어는 이동과 동시에 물고기를 먹는다

# 아기 상어는 자신의 크기와 같은 수의 물고기를 먹을 때마다 크기가 1증가

# 아기 상어가 더 이상 잡아먹을 물고기가 없을 때까지 몇 초 걸리는지

n = int(input())

matrix = [list(map(int, input().split())) for _ in range(n)]

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

# 한 바퀴 돌면서 상어 위치와 물고기 위치 파악

sharkR = 0
sharkC = 0
fishes = []

for r in range(n):
    for c in range(n):
        if matrix[r][c] == 9:
            sharkR = r
            sharkC = c

for r in range(n):
    for c in range(n):
        if matrix[r][c] != 0 and matrix[r][c] != 9:
            # 거리
            fishSize = matrix[r][c]
            fishes.append((fishSize, r, c))

sharkSize = 2
eatFishCnt = 0
time = 0


def bfs(sharkR, sharkC, fishR, fishC, matrix, n):
    global sharkSize
    visited = [[False] * n for _ in range(n)]
    q = []
    visited[sharkR][sharkC] = True

    heapq.heappush(q, (0, sharkR, sharkC))
    while q:
        dist, r, c = heapq.heappop(q)

        if r == fishR and c == fishC:
            return dist

        for dir in range(4):
            nr = r + dr[dir]
            nc = c + dc[dir]
            if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                if matrix[nr][nc] == 0:
                    visited[nr][nc] = True
                    heapq.heappush(q, (dist + 1, nr, nc))
                elif sharkSize >= matrix[nr][nc]:
                    visited[nr][nc] = True
                    heapq.heappush(q, (dist + 1, nr, nc))

    return -1


while fishes:

    # 거리는 상어의 위치가 계속 달라지니까 새로 계산해야됨
    ableToEat = []
    for fish in fishes:
        fishSize = fish[0]
        fishR = fish[1]
        fishC = fish[2]
        if fishSize < sharkSize:
            # 거리를 단순하게 맨하탄이 아니라 bfs로 재야겠네
            dist = bfs(sharkR, sharkC, fishR, fishC, matrix, n)
            if dist != -1:
                heapq.heappush(ableToEat, (dist, fishR, fishC,fishSize))

    if not ableToEat:
        break
    # 이동한 거리만큼 시간에 추가
    dist, fishR, fishC, fishSize= heapq.heappop(ableToEat)

    # 이동
    matrix[sharkR][sharkC] = 0
    sharkR = fishR
    sharkC = fishC
    matrix[sharkR][sharkC] = 9

    # for row in matrix:
    #     print(row)
    # 물고기 먹음
    fishes.remove((fishSize, fishR, fishC))
    # 만약 크기 증가 할당량을 채운면 크기가 증가
    eatFishCnt += 1
    if eatFishCnt == sharkSize:
        # 크기 1 증가하고
        sharkSize += 1
        # 먹은 물고기 초기화
        eatFishCnt = 0

    # 이동한만큼 시간 추가
    time += dist

print(time)
