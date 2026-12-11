import heapq

n, k = map(int, input().split())

LIMIT = 100001
distance = [float('inf')] * LIMIT

q = []
distance[n] = 0
heapq.heappush(q, (0, n))

while q:
    time, pos = heapq.heappop(q)
    if pos == k:
        break

    if distance[pos] < time:
        continue

    npos = pos - 1
    if 0 <= npos < LIMIT and distance[npos] > time + 1:
        distance[npos] = time + 1
        heapq.heappush(q,(time + 1,npos))

    npos = pos + 1
    if 0 <= npos < LIMIT and distance[npos] > time + 1:
        distance[npos] = time + 1
        heapq.heappush(q,(time + 1,npos))

    if pos != 0:
        npos = pos * 2
        if 0 <= npos < LIMIT and distance[npos] > time:
            distance[npos] = time
            heapq.heappush(q,(time,npos))

result = distance[k]
print(result)
