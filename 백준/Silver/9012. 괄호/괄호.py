n = int(input())

for _ in range(n):
    stack = []
    ok = True
    str = input()
    for i in range(len(str)):
        if str[i] == "(":
            stack.append(str[i])
        elif str[i] == ")" and len(stack) == 0:
            ok = False
            break
        elif str[i] == ")" and stack[-1] == "(":
            stack.pop()
    print("YES" if len(stack) == 0 and ok else "NO")