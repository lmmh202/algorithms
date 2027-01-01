import sys
input = sys.stdin.readline

left = list(input().strip())
right = []
n = int(input())

for i in range(n):
    cmd = input().split()
    if cmd[0] == "P":
        left.append(cmd[1])
    elif cmd[0] == "L" and left:
        right.append(left.pop())
    elif cmd[0] == "B" and left:
        left.pop()
    elif cmd[0] == "D" and right:
        left.append(right.pop())

print("".join(left + right[::-1]))