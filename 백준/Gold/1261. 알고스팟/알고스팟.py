import sys
from collections import deque
input = sys.stdin.readline
import heapq
# 미로는 nxm 크기, 알고스팟 운영진은 여러명이지만, 모두 같은 방에 있어야 한다.

# 벽을 부술 수 있고, 벽을 최소 몇개 부숴야하는지
def solve():
    m,n=map(int,input().split())
    #print(n,m)
    matrix = [list(map(int, input().rstrip())) for _ in range(n)]

    dr = [-1,1,0,0]
    dc = [0,0,-1,1]
    q = []
    heapq.heappush(q,(0,0,0))
    visited = [[False] * m for _ in range(n)]
    visited[0][0] = True

    result = float('inf')

    while q:
        cnt, r,c = heapq.heappop(q)
        #print(r,c)
        if r == n-1 and c == m-1:
            result = cnt
            break


        for dir in range(4):
            nr = r + dr[dir]
            nc = c + dc[dir]

            if 0<=nr<n and 0<=nc<m and not visited[nr][nc]:
                if matrix[nr][nc] == 1:
                    visited[nr][nc] = True
                    heapq.heappush(q,(cnt+1,nr,nc))
                elif matrix[nr][nc] == 0:
                    visited[nr][nc] = True
                    heapq.heappush(q,(cnt,nr, nc))

    print(result)
solve()
