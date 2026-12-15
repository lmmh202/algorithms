T = int(input())

MAX = 30
dp = [[0] * MAX for _ in range(MAX)]

for m in range(MAX):
    dp[0][m] = 1
for n in range(MAX):
    for m in range(n, MAX):
        dp[n][m] = dp[n-1][m-1] + dp[n][m-1]

for i in range(T):
    n, m = map(int, input().split())
    print(dp[n][m])