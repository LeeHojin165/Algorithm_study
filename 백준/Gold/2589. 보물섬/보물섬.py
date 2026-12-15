# 보물섬 지도르 보물을 찾아 나선다.

#육지 L 바다 W
# 상하좌우로 이웃한 육지로만 가능
# 한 칸 이동하는데 한시간, 보물은 서로 간에 최단 거리로 이동하는데 있어 가장 긴 시간이 걸리는
# 육지 두 곳에 나뉘어 묻혀있다. 육지를 나타내는 두 곳 사이를 최단 거리로 이동하려면
# 같은 곳을 두 번 이상 지나가거나, 멀리 돌아가서는 안된다.
#
from collections import deque
import sys
input = sys.stdin.readline

def main():
    n, m = map(int, input().split())

    matrix = [input().rstrip() for _ in range(n)]

    dr = [-1,1,0,0]
    dc = [0,0,-1,1]

    result = 0

    # 가장 거리가 먼 두 곳의 시간
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == 'L':

                distance = [[-1] * m for _ in range(n)]
                distance[i][j] = 0

                q = deque([(i,j)])

                max_dist = 0
                while q:
                    r, c = q.popleft()

                    max_dist = distance[r][c]

                    for dir in range(4):
                        nr = r + dr[dir]
                        nc = c + dc[dir]

                        if 0<=nr<n and 0<=nc<m and matrix[nr][nc] == 'L' and distance[nr][nc] == -1:
                            distance[nr][nc] = distance[r][c] + 1
                            q.append((nr,nc))

                # for row in distance:
                #     print(row)
                # print()
                result = max(max_dist,result)


    sys.stdout.write(str(result) + '\n')


main()