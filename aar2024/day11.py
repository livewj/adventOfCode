# document = open('day11.txt', 'r')
# line = document.readline()
# numbers = line.split()

# n = 25
# for i in range(n):
#     print(i)
#     new_line = []
#     for number in numbers:
#         if int(number) == 0:
#             new_line.append('1')
#             continue
#         if len(number) > 1 and len(number) % 2 == 0:
#             midpoint = len(number) // 2
#             number1 = number[:midpoint]
#             new_line.append(number1)
#             number2 = number[midpoint:]
#             # remove leading zeroes TODO
#             # 072 -> 72
#             if len(number2) > 1:
#                 number2 = number2.lstrip('0') or '0'
#             new_line.append(number2)
#             continue
#         else:
#             new_line.append(str(int(number)*2024))
#     numbers = new_line
#
# print(numbers)
# print(len(numbers))

# Part Two
# Lagre steiner gruppert på nummer som dict med stone-number og antall steiner med dette tallet
# beregn neste rad
# lag liste med oppdateringer med nytt antall steiner
# husk å trekke fra dersom en stein med et tall forsvinner (value: 0)

document = open('day11.txt', 'r')
line = document.readline()
numbers = line.split()

n = 75

# Add initial stones
# key: Number written on stone
# value: Number of stones with same key (number) written on them
total_stones = {}
for number in numbers:
    if number in total_stones:
        total_stones[number] += 1
    else:
        total_stones[number] = 1

for _ in range(n):
    updates = {}
    for k, v in total_stones.items():
        # Remove current stone from updates
        if k in updates:
            updates[k] -= v
        else:
            updates[k] = -v

        if k == '0':
            if '1' in updates:
                updates['1'] += v
            else:
                updates['1'] = v
            continue
        if len(k) % 2 == 0:
            l, r = k[:len(k)//2], k[len(k)//2:]
            l_strip = str(int(l))
            r_strip = str(int(r))
            if l_strip in updates:
                updates[l_strip] += v
            else:
                updates[l_strip] = v
            if r_strip in updates:
                updates[r_strip] += v
            else:
                updates[r_strip] = v
        else:
            tmp = str(int(k)*2024)
            if tmp in updates:
                updates[tmp] += v
            else:
                updates[tmp] = v

    # Update total_stones with new values
    for k, v in updates.items():
        if k in total_stones:
            total_stones[k] += v
        else:
            total_stones[k] = v
        # Remove stones there are none of
        if total_stones[k] == 0:
            total_stones.pop(k)

# Total number of stones
print(sum(total_stones.values()))
