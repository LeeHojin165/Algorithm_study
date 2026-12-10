#우리 나라는 가족 혹은 친척들 사이의 관계를 촌수라는 단위로 표현함
# 이러한 촌수는 다음과 같은 방식으로 계산
# 나 와 아버지는 1촌, 할아버지는 2촌, 나와 아버지 형제는 3촌

# 부모 자식들 간의 관계가 주어졌을 때, 두 사람의 촌수를 계산하는 프로그램
from collections import defaultdict

def dfs(node, end,graph,cnt,visited):

    if node == end:
        return cnt

    for nxt in graph[node]:
       # print(nxt)
        if not visited[nxt]:
            visited[nxt] = True
            result = dfs(nxt,end,graph,cnt+1,visited)
            if result != -1:
                return result

    return -1

n = int(input())
#둘째줄
#촌수를 계산해야 하는 서로 다른 두 사람의 번호
p1, p2 = map(int,input().split())
#셋째줄
#부모 자식들 간의 관계의 개수 m이 주어진다.
m = int(input())
#넷째줄
graph = defaultdict(list)
for _ in range(m):
    x,y = map(int,input().split())
    graph[x].append(y)
    graph[y].append(x)


visited = [False] * (n+1)
visited[p1] = True

result = dfs(p1,p2,graph,0,visited)
if result is None:
    result = -1
print(result)




