n = int(input())
p = list(map(int, input().split()))
dp = p[:]

for i in range(n):
    for j in range(i):
        if p[j] < p[i]:
            dp[i] = max(dp[i], dp[j] + p[i])
print(max(dp))