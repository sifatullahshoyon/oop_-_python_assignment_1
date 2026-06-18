n = input()

arr = list(map(int, input().split()))

freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

remove_count = 0

for num in freq:
    count = freq[num]

    if count == num:
        continue

    elif count > num:
        remove_count += count - num

    else:
        remove_count += count

print(remove_count)