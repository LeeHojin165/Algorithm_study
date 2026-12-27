# 치즈가 있다.
# 2변 이상이 공기와 접촉한 것은 한시간만에 녹아 없어진다.
# 치즈가 모두 녹아 없어지는데에 걸리는 정확한 시간


# 예상 풀이
import sys
from collections import deque

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())

    matrix = [list(map(int, input().split())) for _ in range(n)]

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    #
    cheese = []
    for r in range(1, n - 1):
        for c in range(1, m - 1):
            if matrix[r][c] == 1:
                cheese.append((r, c))


    # 4 방향증 공기(0)이 2개 이상이면 녹은애 리시트에 추가
    result = 0
    while cheese:
        result += 1

        melting_cheese = []
        out_cheese = []
        q = deque([(0,0)])
        visited = [[False] * m for _ in range(n)]
        visited[0][0] = True


        while q:
            r,c = q.popleft()

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if 0<= nr < n and 0<= nc < m and not visited[nr][nc]:
                    if matrix[nr][nc] == 0:
                        visited[nr][nc] = True
                        q.append((nr,nc))
                    else:
                        # 치즈면 지금 4방향을 탐색하는게 아닌 나중에 하면서 visited인, 즉
                        # 외부 공기까지여야함
                        out_cheese.append((nr,nc))


        for r, c in out_cheese:
            air_cnt = 0
            for d in range(4):
                tr = r + dr[d]
                tc = c + dc[d]
                if matrix[tr][tc] == 0 and visited[tr][tc]:
                    air_cnt += 1

            if air_cnt >= 2:
                melting_cheese.append((r,c))

        for r, c in melting_cheese:
            matrix[r][c] = 0

        # for row in matrix:
        #     print(row)

        new_cheese = []

        for r,c in cheese:
            if (r,c) not in melting_cheese:
                new_cheese.append((r,c))

        cheese = new_cheese[:]

    print(result)

solve()
