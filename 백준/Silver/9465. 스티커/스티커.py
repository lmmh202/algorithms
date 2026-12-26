t = int(input())

for i in range(t):
    n = int(input())
    row1 = [0] + list(map(int, input().split()))
    row2 = [0] + list(map(int, input().split()))
    
    dp = [[0] * (n+1) for _ in range(3)]
    for j in range(1, n + 1):
        dp[1][j] = max(dp[0][j-1], dp[2][j-1]) + row1[j]
        dp[2][j] = max(dp[0][j-1], dp[1][j-1]) + row2[j]
        dp[0][j] = max(dp[0][j-1], dp[1][j-1], dp[2][j-1])
    print(max(dp[0][n], dp[1][n], dp[2][n]))