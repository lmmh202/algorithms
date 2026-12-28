INF = 10 ** 9
n, k = map(int, input().split())

coins = [0] + [int(input()) for _ in range(n)]
dp = [[INF] * (n + 1) for _ in range(k + 1)]

for i in range(n + 1):
    dp[0][i] = 0

for i in range(1, k + 1):
    for j in range(1, n + 1):
        if coins[j] > i:
            dp[i][j] = dp[i][j-1]
        else:
            # 쓸때와 안쓸때 중 더 작은 경우
            dp[i][j] = min(dp[i][j-1], dp[i - coins[j]][j] + 1)

print(dp[k][n] if dp[k][n] != INF else -1)