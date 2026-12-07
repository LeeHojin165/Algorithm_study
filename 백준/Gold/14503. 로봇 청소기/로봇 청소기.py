from collections import deque

n, m = map(int, input().split())

r,c,d = map(int, input().split())

matrix = [list(map(int, input().split())) for _ in range(n)]

#델타 방향 상 우 하 좌
dr = [-1,0,1,0]
dc = [0,1,0,-1]

#초기 위치와 방향
queue = deque([(r,c,d)])
visited = [[False] * m for _ in range(n)]
visited[r][c] = True

while queue:

    row, col, cur_dir = queue.popleft()

    # 현재 칸이 청소되지 않은 경우, 현재 칸을 청소한다.
    if not visited[row][col]:
        visited[row][col] = True

    # 주변에 청소되지 않은 빈칸이 있는지 체크하는 Flag
    isGo = False

    # 현재 방향을 기준으로 반시계 방향으로 돌면서 not visited면 앞으로 간다.
    for rot in range(1,5):
        nxt_dir = (cur_dir - rot) % 4

        nr = row + dr[nxt_dir]
        nc = col + dc[nxt_dir]
        # 청소되지 않은 빈 칸이 있는 경우
        if 0 <= nr < n and 0 <= nc < m and matrix[nr][nc] != 1 and not visited[nr][nc]:
            #전진한다.
            isGo = True
            queue.append((nr,nc,nxt_dir))
            break

    #전진했으면 다음으로
    if isGo:
        continue
    #아니면 4칸중 청소되지 않은 빈칸이 없는 경우임
    else:
        #바라 보는 방향을 유지한 채 한 칸 후진한 게 벽이면 끝, 아니면 후진
        nr = row - dr[cur_dir]
        nc = col - dc[cur_dir]

        if 0 <= nr < n and 0 <= nc < m and matrix[nr][nc] != 1:
            queue.append((nr,nc,cur_dir))


result = 0
for i in range(n):
    for j in range(m):
        if visited[i][j]:
            result += 1


print(result)