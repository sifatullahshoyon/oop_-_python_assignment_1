s = input()

balance = 0
start = 0
result = []

for idx, ch in enumerate(s):
    if ch == 'R':
        balance += 1
    else:
        balance -= 1

    if balance == 0:
        result.append(s[start:idx+1])
        start = idx + 1

print(len(result))
for part in result:
    print(part)

