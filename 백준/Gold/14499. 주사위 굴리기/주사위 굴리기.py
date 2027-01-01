import sys

input = sys.stdin.readline


def roll_dice(dice, dir):
    new_dice = [row[:] for row in dice]

    # 우
    if dir == 0:
        new_dice[1][0] = dice[3][1]
        new_dice[1][1] = dice[1][0]
        new_dice[1][2] = dice[1][1]
        new_dice[3][1] = dice[1][2]

    # 좌
    elif dir == 1:
        new_dice[1][0] = dice[1][1]
        new_dice[1][1] = dice[1][2]
        new_dice[1][2] = dice[3][1]
        new_dice[3][1] = dice[1][0]

    # 상
    elif dir == 2:
        for i in range(3):
            new_dice[i][1] = dice[i + 1][1]
        new_dice[3][1] = dice[0][1]

    elif dir == 3:
        for i in range(1, 4):
            new_dice[i][1] = dice[i - 1][1]
        new_dice[0][1] = dice[3][1]

    return new_dice


def solve():
    n, m, r, c, k = map(int, input().split())

    matrix = [list(map(int, input().split())) for _ in range(n)]

    dice = [[0, 0, 0] for _ in range(4)]

    # dice = [[0,2,0],[4,1,3],[0,5,0],[0,6,0]]
    # dice = roll_dice(dice, 3)
    #
    # for row in dice:
    #     print(row)
    # return
    commands = list(map(int, input().split()))
    # 우좌상하
    dr = [0, 0, -1, 1]
    dc = [1, -1, 0, 0]

    for command in commands:
        dir = command - 1
        nr = r + dr[dir]
        nc = c + dc[dir]

        if not 0 <= nr < n or not 0 <= nc < m:
            continue

        dice = roll_dice(dice, dir)

        # 굴려서 아래에 있는 칸이 0이면 주사위 바닥면의 수가 칸에 복사
        # 아니면 칸의 수가 주사위로 복사
        if matrix[nr][nc] == 0:
            matrix[nr][nc] = dice[3][1]
        else:
            dice[3][1] = matrix[nr][nc]
            matrix[nr][nc] = 0

        # 상단에 쓰여있는 값을 출력
        print(dice[1][1])

        r = nr
        c = nc
        # for row in dice:
        #     print(row)
        # print()
        #
        # for row in matrix:
        #     print(row)
        # print()


solve()
