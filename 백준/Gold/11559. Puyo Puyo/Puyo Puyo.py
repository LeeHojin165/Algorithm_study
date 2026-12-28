# 연쇄가 몇 번 연속으로 일어날지 계산

# 같은 색 뿌요가 4개 이상 상하좌우로 연결되어 있으면 1연쇄

# 그리고 없어지면 중력에 의해 떨어진뒤 다시 연쇄 계산
import sys
from collections import deque

input = sys.stdin.readline


def solve():
    matrix = [list(input().rstrip()) for _ in range(12)]

    n, m = 12, 6
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]

    puyo = []
    # 연쇄 삭제
    for r in range(12):
        for c in range(6):
            if matrix[r][c] != '.':
                puyo.append((r, c))

    result = 0
    while puyo:
        # 배열을 돌면서 4개 이상 뭉쳐진 애들만 따로 모아서 puyo 배열에서 빼고
        remov_puyo = []
        visited = set()

        for row, col in puyo:
            if (row, col) not in visited:
                val = matrix[row][col]
                temp = []
                visited.add((row, col))
                q = deque([(row, col)])
                temp.append((row, col))

                cnt = 1
                while q:
                    r, c = q.popleft()

                    for dir in range(4):
                        nr = r + dr[dir]
                        nc = c + dc[dir]
                        if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited and matrix[nr][nc] == val:
                            visited.add((nr, nc))
                            q.append((nr, nc))
                            temp.append((nr, nc))
                            cnt += 1

                if cnt >= 4:

                    remov_puyo += temp

        #print(remov_puyo)
        if remov_puyo:
            result += 1
            for row, col in remov_puyo:
                matrix[row][col] = '.'

            new_puyo = []

            for row, col in puyo:
                if (row,col) not in remov_puyo:
                    new_puyo.append((row,col))

            puyo = new_puyo[:]

            # 중력으로 인한 추락을 구현
            # 우선 행을 기준으로 내림차순
            puyo.sort(key=lambda x:x[0],reverse=True )
            #print(puyo)
            #break
            new_puyo = []
            puyo_q = deque(puyo)
            for _ in range(len(puyo_q)):
                row,col = puyo_q.popleft()
                # 만약에 밑에가 . 이면 바닥이나, 다른 뿌요를 만날때까지 떨어뜨린다.
                val = matrix[row][col]
                xrow,xcol = row,col
                if row == 11:
                    continue

                while row < 11 and matrix[row+1][col] == '.':
                    row += 1
                matrix[xrow][xcol] = '.'
                matrix[row][col] = val
                new_puyo.append((row,col))

            puyo = new_puyo[:]
            # for row in matrix:
            #     print(row)
            # print()
            # print(puyo_q)
        else:
            break

    print(result)

solve()
