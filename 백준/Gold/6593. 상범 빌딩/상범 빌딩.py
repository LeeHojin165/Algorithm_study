import sys
from collections import deque

input = sys.stdin.readline


def solve():
    # 상범 빌딩에 갇힘, 탈출하는 가장 빠른 길은?
    # 각 변의 길이가 1인 정육면체로 이루어져 있다.
    # 각 정육면체는 금으로 이루어짐
    # 인접한 6개의 칸으로 이동

    dr = [-1, 1, 0, 0, 0, 0]
    dc = [0, 0, -1, 1, 0, 0]
    dl = [0, 0, 0, 0, -1, 1]

    while True:

        L, R, C = map(int, input().rstrip().split())

        if L == 0 and R == 0 and C == 0:
            break

        tensor = []
        for _ in range(L):
            tensor.append([input().rstrip() for _ in range(R)])
            input()

        result = 0

        for k in range(L):
            for i in range(R):
                for j in range(C):
                    if tensor[k][i][j] == 'S':
                        q = deque([(0,k,i,j)])
                        visited = [[[False] * C for _ in range(R)] for _ in range(L)]
                        visited[k][i][j] = True

                        while q:
                            dist, l, r, c = q.popleft()
                            #print(dist,L,R,C)
                            if tensor[l][r][c] == 'E':
                                #print(dist)
                                result = dist

                            for dir in range(6):
                                nl = l + dl[dir]
                                nr = r + dr[dir]
                                nc = c + dc[dir]

                                if 0<=nl<L and 0<=nr<R and 0<=nc<C and not tensor[nl][nr][nc] == '#' and not visited[nl][nr][nc]:
                                    visited[nl][nr][nc] = True
                                    q.append((dist+1,nl,nr,nc))

                        break

        if result != 0:
            print(f'Escaped in {result} minute(s).')
        else:
            print("Trapped!")
        # 3차원 bfs


solve()
