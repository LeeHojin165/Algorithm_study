# 주사위가 이동 방향으로 한 칸 굴러간다. 만약, 이동 방향에 칸이 없다면
# 이동 방향을 반대로 한 다음 한 칸 굴러간다.
# x,y칸에 대한 점수 획득
# 주사위의 아랫면에 있는 정수 A와 주사위가 있는 칸의 정수 B를 비교해 이동방향 결정

#  a > b 90도 시계
# a < b 90도 반시계
# 같으면 그대로

# 연속해서 이동할 수 있는 칸의 개수를 C라고 할때
# C * B가 해당 점수

import sys
from collections import deque

input = sys.stdin.readline


def roll_dice(dice, dir):
    new_dice = [row[:] for row in dice]
    # 주사위 전개도를 2차원 배열 위에 두고, 굴러가는걸 구현하면 되지 않을까
    # 상
    if dir == 0:
        for i in range(4):
            if i != 3:
                new_dice[i][1] = dice[i + 1][1]
            else:
                new_dice[i][1] = dice[0][1]

        return new_dice
    # 우
    elif dir == 1:

        new_dice[1][0] = dice[3][1]
        new_dice[1][1] = dice[1][0]
        new_dice[1][2] = dice[1][1]
        new_dice[3][1] = dice[1][2]

        return new_dice
    # 하
    elif dir == 2:

        for i in range(4):
            if i != 0:
                new_dice[i][1] = dice[i - 1][1]
            else:
                new_dice[0][1] = dice[3][1]
        return new_dice
    # 좌
    elif dir == 3:
        new_dice[1][2] = dice[3][1]
        new_dice[1][1] = dice[1][2]
        new_dice[1][0] = dice[1][1]
        new_dice[3][1] = dice[1][0]

        return new_dice


def solve():
    n, m, k = map(int, input().split())

    matrix = [list(map(int, input().split())) for _ in range(n)]

    # 이동에서 획득하는 점수의 합
    result = 0

    # 상우하좌
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]

    # 주사위 전개도
    dice = [[0, 2, 0], [4, 1, 3], [0, 5, 0], [0, 6, 0]]
    # 처음 방향 동(우)
    cur_dir = 1

    cur_r, cur_c = 0, 0

    for _ in range(k):
        # 주사위가 이동방향으로 굴러간다.

        r = cur_r + dr[cur_dir]
        c = cur_c + dc[cur_dir]

        if not 0 <= r < n or not 0 <= c < m:
            cur_dir = (cur_dir + 2) % 4

        r = cur_r + dr[cur_dir]
        c = cur_c + dc[cur_dir]

        # 굴러간 주사위 전개도를 반영한다.
        dice = roll_dice(dice, cur_dir)

        # for row in dice:
        #     print(row)
        # print()

        # 주사위가 도착한 칸 (x,y)에 대한 점수를 획득한다.
        # 점수는 해당 칸에서 동서남북으로 같은 숫자가 있으면 그걸 센다.
        C = 1
        q = deque([(r, c)])
        visited = [[False] * m for _ in range(n)]
        visited[r][c] = True

        while q:
            rw, cl = q.popleft()

            for dir in range(4):
                nr = rw + dr[dir]
                nc = cl + dc[dir]

                if 0 <= nr < n and 0 <= nc < m and matrix[nr][nc] == matrix[r][c] and not visited[nr][nc]:
                    C += 1
                    visited[nr][nc] = True
                    q.append((nr, nc))

        score = C * matrix[r][c]
        #print(f"cur_dir {cur_dir}")
        #print(f"r: {r+1} c:{c+1} {matrix[r][c]}")
        result += score

        # 주사위의 아랫면에 있는 정수 A와 칸에 있는 정수를 비교해 이동 방향을 결정

        # 주사위 전개도를 2차원 배열 위에 두고, 굴러가는걸 구현하면 되지 않을까

        # dice[3][1]에 있는게 아랫면에 있는 A
        A = dice[3][1]
        B = matrix[r][c]

        #print(f"A {A} B {B}")
        # 90도 시계 방향으로 회전
        if A > B:
            cur_dir = (cur_dir + 1) % 4

        # 90도 반시계 방향으로 회전
        elif A < B:
            cur_dir = (cur_dir - 1) % 4


        cur_r = r
        cur_c = c
    print(result)


solve()
