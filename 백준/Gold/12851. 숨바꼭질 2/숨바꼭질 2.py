import sys
from collections import deque

input = sys.stdin.readline

n, k = map(int, input().split())

q = deque([(0, n)])
visited = [False] * 100001

result = float('inf')
cnt = 0

while q:
    time, pos = q.popleft()

    if time > result:
        continue

    visited[pos] = True
    if pos == k:
        if result == float('inf'):

            result = time
            cnt += 1
            #print(q)
        elif time == result:
            cnt += 1

    npos = pos - 1
    if 0 <= npos <= 100000 and not visited[npos]:
        q.append((time + 1, npos))

    npos = pos + 1

    if 0 <= npos <= 100000 and not visited[npos]:
        q.append((time + 1, npos))

    npos = pos * 2

    if 0 <= npos <= 100000 and not visited[npos]:
        q.append((time + 1, npos))

print(result)
print(cnt)
