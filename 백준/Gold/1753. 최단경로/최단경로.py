from collections import defaultdict
import heapq
import sys
input = sys.stdin.readline
V,E = map(int,input().split())

k = int(input())

graph = defaultdict(list)
for _ in range(E):
    # u 에서 v로 가중치 w
    u,v,w = map(int, input().split())
    graph[u].append((w,v))

distance = [float('inf')] * (V+1)

q = []
heapq.heappush(q, (0,k))
distance[k] = 0

while q:
    cost, node = heapq.heappop(q)


    if cost > distance[node]:
        continue

    for w,nxt_node in graph[node]:
        nxt_cost = cost + w
        if nxt_cost < distance[nxt_node]:
            distance[nxt_node] = nxt_cost
            heapq.heappush(q,(nxt_cost,nxt_node))

# 서로 다른 두 정점 사이에 간선이 여러개면 안되나

# 그러면 다음 간선중에서 가중치가 가장 작은걸 골라야 되나
for i in range(1,V+1):
    if distance[i] == float('inf'):
        print("INF")
    else:
        print(distance[i])