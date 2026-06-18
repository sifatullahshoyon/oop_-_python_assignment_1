import sys
n = int(input())

numbers = list(map(int, input().split()))

min_count = sys.maxsize

for num in numbers:

    count = 0

    while num % 2 == 0:
        count += 1
        num //= 2

    if count < min_count:
        min_count = count

print(min_count)