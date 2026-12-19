n = int(input())

# p[i] = i번째까지 왔을 때 최대 합(부분합)
arr = list(map(int, input().split()))

p = [0] * n
p[0] = arr[0]

for i in range(1, n):
    if p[i-1] < 0:
        p[i] = arr[i]
    else:
        p[i] = p[i-1] + arr[i]

print(max(p))
