n, k = map(int, input().split())

dp = [[0] * (n + 1) for _ in range(k + 1)]
for i in range(n + 1):
    dp[0][i] = 1

for i in range(1, n + 1):
    coin = int(input())
    for w in range(1, k + 1):
        dp[w][i] = dp[w][i-1]
        if w >= coin:
            dp[w][i] += dp[w-coin][i]
print(dp[k][n])