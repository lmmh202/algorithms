n, k = map(int, input().split())

dp = [0] * (k + 1)
dp[0] = 1                          # 0원: 아무것도 안 낸다

for _ in range(n):
    coin = int(input())
    for w in range(coin, k + 1):   # 작은 금액부터
        dp[w] += dp[w - coin]

print(dp[k])