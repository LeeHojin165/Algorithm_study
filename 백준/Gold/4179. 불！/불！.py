import sys
from collections import deque

input = sys.stdin.readline


def solve():
    R, C = map(int, input().split())

    matrix = [list(input().rstrip()) for _ in range(R)]

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    fire = []
    Jpos = []

    visited = [[False] * C for _ in range(R)]
    for r in range(R):
        for c in range(C):
            if matrix[r][c] == 'F':
                fire.append((r, c))
            elif matrix[r][c] == 'J':
                Jpos.append((r, c))
                visited[r][c] = True

    fire_q = deque(fire)
    J_q = deque(Jpos)

    result = 0
    time = 0
    while J_q:
        # 불을 먼저 확산 시킴
        #

        for _ in range(len(fire_q)):
            r, c = fire_q.popleft()

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < R and 0 <= nc < C and (matrix[nr][nc] == '.' or matrix[nr][nc] == 'J'):
                    matrix[nr][nc] = 'F'
                    fire_q.append((nr, nc))

        # for row in matrix:
        #     print(row)
        # print()

        isEscape = False

        for _ in range(len(J_q)):
            r, c = J_q.popleft()

            if r == 0 or r == R - 1 or c == 0 or c == C - 1:
                isEscape = True
                result = time
                break

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0 <= nr < R and 0 <= nc < C and not visited[nr][nc] and matrix[nr][nc] == '.':
                    visited[nr][nc] = True
                    J_q.append((nr, nc))

        if isEscape:
            time += 1
            result = time
            break
        else:
            time += 1

    if result == 0:
        print('IMPOSSIBLE')
    else:
        print(result)


solve()
