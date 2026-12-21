n = int(input())

dp = [[0] * 3 for _ in range(n + 1)]
a = [0] + [int(input()) for _ in range(n)]

for i in range(1, n+1):
    dp[i][0] = max(dp[i-1])
    dp[i][1] = dp[i-1][0] + a[i]
    dp[i][2] = dp[i-1][1] + a[i]
    
print(max(dp[n]))