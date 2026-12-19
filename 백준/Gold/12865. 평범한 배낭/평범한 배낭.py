n, k = map(int, input().split())

items = [(0, 0)] + [tuple(map(int, input().split())) for _ in range(n)]
dp = [[0] * (k+1) for _ in range(n+1)]

for i in range(1, n+1):
    w, v = items[i]
    for j in range(k+1):
        dp[i][j] = dp[i-1][j]    # i번째 물건 안넣기
        if j >= w:
            dp[i][j] = max(dp[i][j], dp[i-1][j-w] + v)
print(dp[n][k])