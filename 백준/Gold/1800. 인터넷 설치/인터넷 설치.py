from collections import defaultdict
import heapq


n, p, k = map(int, input().split())

graph = defaultdict(list)

for _ in range(p):

    v1, v2, w = map(int, input().split())
    graph[v1].append((v2, w))
    graph[v2].append((v1, w))


q = []

maxSave = [[float('inf')] * (k+1) for _ in range(n+1)]

#시작노드의 최댓값은 0 아직 0

for i in range(k+1):
    maxSave[1][i] = 0

#현재 최댓값, 현재 노드, 무효화 횟수
heapq.heappush(q,(0,1,0))

while q:
    cur_max , cur_node, free_cnt = heapq.heappop(q)

    #다음 노드로 넘어갈때
    for nxt in graph[cur_node]:
        nxt_node = nxt[0]
        nxt_cost = nxt[1]

        # 현재 최댓값보다 다음 인터넷 선이 비용이 크면
        if cur_max < nxt_cost:
            #무효화가 남아있고, 무효화 했을때 기존의 최댓값보다 작으면 무효화 하면서 cur_max 유지
            if free_cnt < k and cur_max < maxSave[nxt_node][free_cnt+1]:
                maxSave[nxt_node][free_cnt+1] = cur_max
                heapq.heappush(q,(cur_max,nxt_node,free_cnt+1))
            #무효화 안하고 새로운 최댓값을 갱신하는 경우
            if nxt_cost < maxSave[nxt_node][free_cnt]:
                maxSave[nxt_node][free_cnt] = nxt_cost
                heapq.heappush(q,(nxt_cost,nxt_node,free_cnt))
        #작을 때는 무효화 할 필요가 없으니 그냥 다음 노드의 기존 최댓값과 비교한다.
        else:
            if cur_max < maxSave[nxt_node][free_cnt]:
                maxSave[nxt_node][free_cnt] = cur_max
                heapq.heappush(q, (cur_max, nxt_node, free_cnt))



if min(maxSave[n]) != float('inf'):
    print(min(maxSave[n]))
else:
    print(-1)