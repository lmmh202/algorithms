n = int(input())
s = set(map(int, input().split()))

k = int(input())
l = list(map(int, input().split()))

for i in range(k):
    print(1 if l[i] in s else 0) 