n = int(input())

T = [0] * (n+2)
P = [0] * (n+2)
for i in range(1, n+1):
    T[i], P[i] = map(int, input().split())
# dp[i] = i일부터 끝까지의 최대 수익, dp[n+1] = 0
dp = [0] * (n+2)
for i in range(n, 0, -1):
    dp[i] = dp[i+1]
    if i + T[i] <= n + 1:
        dp[i] = max(dp[i], P[i] + dp[i + T[i]])
print(dp[1])