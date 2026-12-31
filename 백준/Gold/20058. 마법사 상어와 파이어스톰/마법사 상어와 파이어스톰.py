# 파이어볼과 토네이도를 조합해 파이어스톰 시전 가능
# 파이어스톰을 크기가 2n x 2n인 격자로 나누어진 얼음판에서 연습

# A[r][c]가 0인 경우 얼음이 없다
# 파이어스톰은 격자를 2L 2L 크기의 부분 격자로 나눈다.
# 그 후 부분 격자를 시계 방향으로 90도 회전시킨다.
# 이후 얼음이 있는 칸 3개 또는 그 이상과 인접해있지 않은 칸은 얼음의 양이 1
# 줄어든다. => 얼음이 3칸 이상 인접해 있지 않으면 얼음의 양이 1 줄어듦

# 파이어스톰을 총 Q번 시전, 모든 파이어스톰을 시전한 후
# 남아있는 얼음 A[r][c]의 합, 남아있는 얼음 중 가장 큰 덩어리가 차지하는 칸의 개수

import sys
from collections import deque

input = sys.stdin.readline


def rotate_90(grid):
    grid = list(map(list, zip(*grid[::-1])))

    return grid


def solve():
    n, q = map(int, input().split())

    N = 2 ** n
    # 2n개의 줄에는 격자의 각 칸에 있는 얼음의 양이 주어진다.
    matrix = [list(map(int, input().split())) for _ in range(2 ** n)]

    level_list = list(map(int, input().split()))

    # 얼음의 합
    total_ice = 0


    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    for L in level_list:
        # q단계까지 파이어스톰 시전해버림
        # 2**L만큼 자르기
        # 돌리기
        for i in range(0, N, 2 ** L):
            for j in range(0, N, 2 ** L):
                grid = [row[j:j + 2 ** L] for row in matrix[i:i + 2 ** L]]

                # print(grid)
                grid = rotate_90(grid)

                for r in range(2 ** L):
                    for c in range(2 ** L):
                        matrix[i + r][j + c] = grid[r][c]

        # for row in matrix:
        #     print(row)
        # print()
        #
        # print('돌리기')
        # 녹이기
        melting_ice = []
        for r in range(N):
            for c in range(N):
                if matrix[r][c] != 0:
                    cnt = 0
                    for dir in range(4):
                        nr = r + dr[dir]
                        nc = c + dc[dir]
                        if 0 <= nr < N and 0 <= nc < N and matrix[nr][nc] != 0:
                            cnt += 1

                    if cnt < 3 and matrix[r][c] > 0:
                        melting_ice.append((r,c))

        for r,c in melting_ice:
            matrix[r][c] -= 1

        # for row in matrix:
        #     print(row)
        # print()
        #
        # print("녹이기")
    # 마지막에 가장 큰 덩어리가 차지하는 칸의 개수 세기

    big_cnt = 0
    visited = [[False] * N for _ in range(N)]
    for r in range(N):
        for c in range(N):
            if matrix[r][c] != 0:
                total_ice += matrix[r][c]
                if not visited[r][c]:
                    q = deque([(r, c)])
                    visited[r][c] = True
                    cnt = 1
                    while q:
                        rw, cl = q.popleft()

                        for dir in range(4):
                            nr = rw + dr[dir]
                            nc = cl + dc[dir]

                            if 0 <= nr < N and 0 <= nc < N and not visited[nr][nc] and matrix[nr][nc] != 0:
                                cnt += 1
                                visited[nr][nc] = True
                                q.append((nr, nc))

                    big_cnt = max(cnt, big_cnt)

    print(total_ice)
    print(big_cnt)


solve()
