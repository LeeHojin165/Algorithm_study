# .은 비어있는곳 물 지역은 * 돌은 X
# 굴은 D 고슴도치는 S로
# 물도 매 분마다 비어있는 칸으로 확장
import sys
from collections import deque

input = sys.stdin.readline


def solve():
    result = 0

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    R, C = map(int, input().split())
    matrix = [list(input().rstrip()) for _ in range(R)]

    sq = deque([])
    waterq = deque([])
    svisited = [[False] * C for _ in range(R)]

    # 물과 고슴도치의 이동을 같이 기록해야하나,
    for r in range(R):
        for c in range(C):
            if matrix[r][c] == 'S':
                sq.append((0, r, c))
                svisited[r][c] = True
            elif matrix[r][c] == '*':
                waterq.append((r, c))

    # 물 먼저 확장하고 고슴도치 이동
    while sq:

        for _ in range(len(waterq)):
            wr, wc = waterq.popleft()

            for dir in range(4):
                nr = wr + dr[dir]
                nc = wc + dc[dir]

                if 0 <= nr < R and 0 <= nc < C and matrix[nr][nc] == '.':
                    matrix[nr][nc] = '*'
                    waterq.append((nr, nc))


        for _ in range(len(sq)):
            dist, sr, sc = sq.popleft()

            #print(sr,sc,matrix[sr][sc])
            if matrix[sr][sc] == 'D':
                result = dist
            for dir in range(4):
                nr = sr + dr[dir]
                nc = sc + dc[dir]


                if 0 <= nr < R and 0 <= nc < C and not svisited[nr][nc] and (matrix[nr][nc] == '.' or matrix[nr][
                    nc] == 'D'):

                    svisited[nr][nc] = True
                    sq.append((dist+1,nr, nc))

    if result == 0:
        print('KAKTUS')
    else:
        print(result)

solve()
