import sys
from collections import deque

input = sys.stdin.readline

T = int(input())

for tc in range(T):
    w, h = map(int, input().split())

    matrix = [list(input().rstrip()) for _ in range(h)]

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    visited = [[False] * w for _ in range(h)]

    sangn = []
    fire = []
    for i in range(h):
        for j in range(w):
            if matrix[i][j] == '@':
                sangn.append((i, j))
                visited[i][j] = True

            elif matrix[i][j] == '*':
                fire.append((i, j))

    sangn_q = deque(sangn)
    fire_q = deque(fire)

    result = 0

    time = 0
    while sangn_q:

        # 불 먼저 확산 시키고, 상근이가 이동
        # 불이 상근이 칸으로 오고 상근이가 이동하는게 가능함
        time += 1
        # 불 확산
        for _ in range(len(fire_q)):
            r, c = fire_q.popleft()

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < h and 0 <= nc < w and (matrix[nr][nc] == '.' or matrix[nr][nc] == '@'):
                    matrix[nr][nc] = '*'
                    fire_q.append((nr, nc))

        flag = False
        # 상근이 이동
        for _ in range(len(sangn_q)):
            r, c = sangn_q.popleft()

            if r == 0 or r == h-1 or c == 0 or c == w-1:
                flag = True
                result = time
                break

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < h and 0 <= nc < w and not visited[nr][nc] and matrix[nr][nc] == '.':
                    visited[nr][nc] = True


                    sangn_q.append((nr, nc))

        # for row in matrix:
        #     print(row)
        # print()

        if flag:
            break

    if result == 0:
        print("IMPOSSIBLE")
    else:
        print(result)
