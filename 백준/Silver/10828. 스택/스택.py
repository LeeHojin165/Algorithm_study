n = int(input())

stack = []
result = []
for _ in range(n):
    command = input()
    if command[:4] == 'push':
        x = command[5:]
        stack.append(int(x))
    elif command[:3] == 'pop':
        if stack:
            result.append(stack.pop())
        else:
            result.append(-1)
    elif command[:4] == 'size':
        result.append(len(stack))
    elif command[:5] == 'empty':
        if stack:
            result.append(0)
        else:
            result.append(1)
    elif command[:3] == 'top':
        if stack:
            result.append(stack[-1])
        else:
            result.append(-1)


for re in result:
    print(re)
