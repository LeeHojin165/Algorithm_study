# 이분 그래프

# 정점의 집합을 둘로 분할하여, 각 집합에 속한 정점끼리느 서로 인접하지 않도록
# 분할할 수 있을 때, 그러한 그래프를 이분 그래프라고 부른다

# 그래프가 입력으로 주어질때, 이 그래프가 이분 그래프 인지 아닌지 판별하는 프로그램 작성
from collections import defaultdict, deque
import sys
input = sys.stdin.readline
k = int(input())

def bfs(start_node, graph, visited,n):

    q = deque([(start_node)])
    visited[start_node] = 0

    while q:
        cur = q.popleft()


        for nxt in graph[cur]:

            #아직 칠해지지 않았으면
            if visited[nxt] < 0:

                if visited[cur] == 1:
                    visited[nxt] = 0
                    q.append((nxt))
                elif visited[cur] == 0:
                    visited[nxt] = 1
                    q.append((nxt))

            else:
                #방문 한곳이면 현재의 번호와 같은지 확인
                if visited[nxt] == visited[cur]:
                    #같으면 NO
                    return 'NO'

    return 'YES'





for tc in range(k):
    v, e = map(int, input().split())

    graph = defaultdict(list)
    for _ in range(e):
        v1, v2 = map(int, input().split())
        graph[v1].append(v2)
        graph[v2].append(v1)

    visited = [-1] * (v+1)
    result = 'YES'
    for i in range(1,v+1):
        if visited[i] < 0:
            res = bfs(i,graph, visited,v)
            if res == 'NO':
                result = 'NO'
    print(result)


