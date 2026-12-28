import sys
from collections import deque
from itertools import combinations
input = sys.stdin.readline

# 0 빈칸 1은 벽 2는 바이러스
# 2가 바이러스를 놓을 수 있는 칸이라고 했을 때 바이러스를 퍼뜨릴 수 있는 최소 시간
def solve():
    result= float('inf')
    n,m= map(int, input().split())

    matrix = [list(map(int, input().split())) for _ in range(n)]

    dr = [-1,1,0,0]
    dc = [0,0,-1,1]

    virus_pos = []
    void_pos = []
    for r in range(n):
        for c in range(n):
            if matrix[r][c] == 2:
                virus_pos.append((0,r,c))
                void_pos.append((r, c))
            elif matrix[r][c] == 0:
                void_pos.append((r,c))


    for com in combinations(virus_pos,m):
        min_val = 0
        # 이 세 좌표에서 바이러스를 퍼뜨림
        q = deque([])

        for i in range(m):
            q.append(com[i])
        visited = set()
        for i in range(m):
            visited.add((com[i][1], com[i][2]))


        while q:
            time,r,c = q.popleft()

            min_val = time

            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]
                if 0<=nr<n and 0<=nc<n and (nr,nc) not in visited and (matrix[nr][nc] == 0 or matrix[nr][nc] == 2):
                    visited.add((nr,nc))
                    q.append((time+1,nr,nc))

        isNotFull = False
        for r,c in void_pos:
            if (r,c) not in visited:
                isNotFull = True
                break

        if isNotFull:
            continue
        else:
            result = min(min_val,result)

    if result == float('inf'):
        print(-1)
    else:
        print(result)

solve()
