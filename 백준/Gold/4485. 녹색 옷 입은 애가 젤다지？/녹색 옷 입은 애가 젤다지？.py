# 녹색 옷 입은 애가 젤다지?

# 화폐의 단위는 루피

# 검정색 루피는 소지한 루피가 감소

# nxn 크기의 동굴 제일 왼쪽[0][0]

# n-1,n-1 까지 이동해야함
# 잃는 금액 최소화


# 다익스트라 거리 최소화하기

import heapq

results = []
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]
while True:
    n = int(input())

    if n == 0:
        break

    matrix = [list(map(int, input().split())) for _ in range(n)]

    q = []
    distance = [[float('inf')] * n for _ in range(n)]
    distance[0][0] = matrix[0][0]

    heapq.heappush(q, (matrix[0][0], 0, 0))

    while q:
        cost, r, c = heapq.heappop(q)

        if cost > distance[r][c]:
            continue

        if r == n-1 and c == n-1:
            break

        for dir in range(4):

            nr = r + dr[dir]
            nc = c + dc[dir]

            if 0 <= nr < n and 0 <= nc < n:
                new_cost = cost + matrix[nr][nc]
                if new_cost < distance[nr][nc]:
                    distance[nr][nc] = new_cost
                    heapq.heappush(q,(new_cost,nr,nc))
    results.append(distance[n-1][n-1])


for i in range(len(results)):
    print(f"Problem {i + 1}: {results[i]}")
