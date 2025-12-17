import numpy as np

file = open('day2.txt', 'r')
line = file.readline()
ranges = line.split(',')
invalid_ids = []

for r in ranges:
    numbers = r.split('-')
    first_id = int(numbers[0])
    last_id = int(numbers[1])
    ids = np.arange(first_id, last_id + 1)
    for id in ids:
        id = str(id)
        group_sizes = np.arange(1, int((len(id) / 2)) + 1)
        for n in group_sizes:
            if len(id) % n == 0:
                # divide id into groups of length n
                groups = []
                for i in range(0, len(id), n):
                    groups.append(id[i:i + n])
                if len(set(groups)) == 1:  # check if groups are equal
                    invalid_ids.append(int(id))
                    break  # only add to list once

print(invalid_ids, sum(invalid_ids))
