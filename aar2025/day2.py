import numpy as np

file = open('day2.txt', 'r')
line = file.readline()
ranges = line.split(',')
invalid_ids = 0

for r in ranges:
    numbers = r.split('-')
    first_id = int(numbers[0])
    last_id = int(numbers[1])
    ids = np.arange(first_id, last_id + 1)
    for id in ids:
        id = str(id)
        if len(id) % 2 == 0:
            middle = int(len(id) / 2)
            a = id[:middle]
            b = id[middle:]
            if (a == b):
                invalid_ids += int(id)

print(invalid_ids)
