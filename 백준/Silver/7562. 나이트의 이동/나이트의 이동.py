from collections import deque
t= int(input())

dr = [-1,-2,-2,-1,1,2,2,1]
dc = [-2,-1,1,2,-2,-1,1,2]

for tc in range(t):

    i = int(input())
    sr, sc = map(int,input().split())
    er, ec = map(int, input().split())

    visited = [[False] * i for _ in range(i)]
    queue = deque([(sr,sc, 0)])

    result = float('inf')
    while queue:
        r, c, cnt = queue.popleft()
        #rint(r,c)

        if r == er and c == ec:
            result = cnt
            break

        if result < cnt:
            continue

        for dir in range(8):
            nr = r + dr[dir]
            nc = c + dc[dir]

            if 0<= nr < i and 0<= nc < i and not visited[nr][nc]:
                visited[nr][nc] = True
                queue.append((nr,nc,cnt+1))

    print(result)