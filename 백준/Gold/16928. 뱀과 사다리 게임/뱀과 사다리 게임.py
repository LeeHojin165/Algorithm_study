# 주사위를 조작해 내가 원하는 수가 나오게 만들 수 있으면 몇 번만에 도착점에 도착할 수 있을까

# 게임 정육면체 주사위를 사용하며, 주사위의 각 면에는 1부터 6까지 수가 하나씩 적혀있다.

# 게임은 크기가 10x10이고, 총 100칸

# 도착한 칸이 사디리면, 사다리를 타고 위로 올라간다. 뱀이 있는 칸에 도착하면,
# 뱀을 따라서 내려간다. 사다리를 이용해 이동한 칸의 번호는 원래 있던 칸의 번호보다 크고,
# 뱀은 작아진다.

# 게임의 목표는 1번부터 100번까지 도착하는 것

# 주사위를 굴려야 하는 횟수의 최솟값
import heapq

n, m = map(int, input().split())

ladders = [0] * 100
#사다리
for _ in range(n):
    x,y = map(int, input().split())
    #x번에 도착하면 y번으로 이동
    ladders[x] = y

snakes = [0] * 100
#뱀
for _ in range(m):
    # u번에 도착하면 v번으로 이동
    u,v= map(int,input().split())
    snakes[u] = v

# 예상 풀이
# 다익스트라, 사다리를 이용하면 더 빨리 갈수도 있음 주사위의 모든 경우의 수 던한 값을 큐에 넣는다.
# 근데 그 더한 값이 사다리나 뱀에 속하면 넘어간 뒤 큐에 넣는다.

q = []
# 1번에서 시작 주사위를 최소 몇번 굴렸는지
heapq.heappush(q,(0,1))
distance = [float('inf')] * 101
distance[1] = 0

while q:
    cnt, pos = heapq.heappop(q)

    if pos == 100:
        break

    if distance[pos] < cnt:
        continue

    #주사위 1부터 6까지 더함
    for dice in range(1,7):


        npos = pos + dice

        #사다리가 있으면
        if 0<= npos < 100 and ladders[npos] != 0:
            npos = ladders[npos]
        elif 0<= npos < 100 and snakes[npos] != 0:
            npos = snakes[npos]


        if 0<= npos < 101 and distance[npos] > cnt + 1:
            distance[npos] = cnt + 1
            heapq.heappush(q,(cnt+1,npos))

print(distance[100])




