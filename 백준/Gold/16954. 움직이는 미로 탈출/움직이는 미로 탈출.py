import sys
from collections import deque

input = sys.stdin.readline


def solve():
    n = 8
    matrix = [list(input().rstrip()) for _ in range(n)]

    # 7,0에 있다가 0,7까지 이동해야함

    # 8방향
    dr = [-1, -1, -1, 0, 0, 0, 1, 1, 1]
    dc = [-1, 0, 1, -1, 0, 1, -1, 0, 1]

    # 벽 위치
    wall_pos = []
    # 벽은 #이고 움직일 수 있음

    for r in range(n):
        for c in range(n):
            if matrix[r][c] == '#':
                wall_pos.append((r, c))

    wall_q = deque(wall_pos)
    o_q = deque([(7, 0)])

    result = 0

    while o_q:

        isFinish = False
        # 욱제가 먼저 이동
        for _ in range(len(o_q)):
            r, c = o_q.popleft()

            if r == 0 and c == n - 1:
                result = 1
                isFinish = True
                break

            for dir in range(9):
                nr = r + dr[dir]
                nc = c + dc[dir]
                if 0 <= nr < n and 0 <= nc < n and matrix[nr][nc] == '.':
                    o_q.append((nr, nc))

        if isFinish:
            break

        wall_q = deque(sorted(wall_q,reverse=True))
        # 그다음 벽이 이동하면서 만약에 o_q에 있는 좌표에 가면 플레이어를 지움
        for _ in range(len(wall_q)):
            r, c = wall_q.popleft()

            matrix[r][c] = '.'

            nr = r + 1
            nc = c

            if 0 <= nr < n and 0 <= nc < n:
                matrix[nr][nc] = '#'
                wall_q.append((nr, nc))

        new_q = deque([])

        for pos in o_q:
            if pos not in wall_q:
                new_q.append(pos)

        o_q = new_q.copy()

        # print(wall_q)
        # print(o_q)
        #
        # for row in matrix:
        #     print(row)
        # print()

    print(result)


solve()
