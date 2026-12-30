n = int(input())

stack = []
last = 0
answer = []
ok = True

for _ in range(n):
    x = int(input())
    
    for i in range(last + 1, x + 1):
        stack.append(i)
        answer.append("+")
    last = max(last, x)
    
    if stack[-1] == x:
        stack.pop()
        answer.append("-")
    else:
        ok = False
        break

print("\n".join(answer) if ok else "NO")