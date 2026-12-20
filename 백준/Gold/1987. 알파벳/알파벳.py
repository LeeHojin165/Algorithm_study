#input = open("./input.txt", "r").readline
from collections import deque

R, C = map(int, input().split())
board = [list(map(str, input().strip())) for _ in range(R)]

answer = 0
visit = [[-1]*C for _ in range(R)]
queue = deque([(0, 0)])
visit[0][0] = 1

dx = [0, 0, 1, -1]
dy = [1, -1, 0, 0]
def dfs(x, y, visit, arr):
    global answer
    if answer < len(arr): answer = len(arr)
    if len(arr) >= 26: return
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        if (0 <= nx < R) and (0 <= ny < C) and (visit[nx][ny] == -1) and (board[nx][ny] not in arr):
            visit[nx][ny] = 1
            dfs(nx, ny, visit, arr+board[nx][ny])
            visit[nx][ny] = -1


dfs(0, 0, visit, board[0][0])
print(answer)