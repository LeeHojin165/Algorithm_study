import sys
input = sys.stdin.readline

T, W = map(int, input().split())
tree = [0] + [int(input()) for _ in range(T)]

dp = [[0] * (W + 1) for _ in range(T + 1)]

for t in range(1, T + 1):
    for w in range(W + 1):
        pos = 1 if w % 2 == 0 else 2
        catch = 1 if tree[t] == pos else 0

        if w == 0:
            dp[t][w] = dp[t - 1][w] + catch
        else:
            dp[t][w] = max(dp[t - 1][w], dp[t - 1][w - 1]) + catch

print(max(dp[T]))