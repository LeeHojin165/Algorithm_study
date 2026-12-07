import sys
input = sys.stdin.readline

n, m, t = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

# 공청기 위치: 항상 0열, 위아래로 두 칸 차지
top = next(r for r in range(n) if matrix[r][0] == -1)
bot = top + 1


def spread():
    # 확산은 "동시에" 일어나므로 변화량을 별도 배열에 모았다가 한 번에 반영
    add = [[0] * m for _ in range(n)]
    for r in range(n):
        for c in range(m):
            if matrix[r][c] < 5:  # 5 미만이면 //5 == 0 → 확산 없음 (-1 포함)
                continue
            amount = matrix[r][c] // 5
            cnt = 0
            for d in range(4):
                nr, nc = r + dr[d], c + dc[d]
                if 0 <= nr < n and 0 <= nc < m and matrix[nr][nc] != -1:
                    add[nr][nc] += amount
                    cnt += 1
            add[r][c] -= amount * cnt
    for r in range(n):
        for c in range(m):
            matrix[r][c] += add[r][c]


def circulate():
    # 바람 방향의 "반대 순서"로 값을 당겨오면 덮어쓰기 문제 없이 한 칸씩 밀 수 있음

    # 위쪽: 반시계 (오른쪽 → 위 → 왼쪽 → 아래 → 공청기)
    for r in range(top - 1, 0, -1):        # 0열: 아래로 내려옴 (공청기로 빨려들어감)
        matrix[r][0] = matrix[r - 1][0]
    for c in range(0, m - 1):              # 0행: 왼쪽으로
        matrix[0][c] = matrix[0][c + 1]
    for r in range(0, top):                # 마지막 열: 위로
        matrix[r][m - 1] = matrix[r + 1][m - 1]
    for c in range(m - 1, 1, -1):          # 공청기 행: 오른쪽으로
        matrix[top][c] = matrix[top][c - 1]
    matrix[top][1] = 0                     # 공청기에서 나온 깨끗한 바람

    # 아래쪽: 시계 (오른쪽 → 아래 → 왼쪽 → 위 → 공청기)
    for r in range(bot + 1, n - 1):        # 0열: 위로 올라옴
        matrix[r][0] = matrix[r + 1][0]
    for c in range(0, m - 1):              # 마지막 행: 왼쪽으로
        matrix[n - 1][c] = matrix[n - 1][c + 1]
    for r in range(n - 1, bot, -1):        # 마지막 열: 아래로
        matrix[r][m - 1] = matrix[r - 1][m - 1]
    for c in range(m - 1, 1, -1):          # 공청기 행: 오른쪽으로
        matrix[bot][c] = matrix[bot][c - 1]
    matrix[bot][1] = 0


for _ in range(t):
    spread()
    circulate()

print(sum(map(sum, matrix)) + 2)  # 공청기 -1 두 칸 보정