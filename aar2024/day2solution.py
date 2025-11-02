data = open('day2.txt', 'r')
lines = data.readlines()


total_reports = len(lines)
unsafe_reports = 0

def is_safe(row):
    distance = []
    for i in range(len(row) - 1):
        distance.append(int(row[i+1]) - int(row[i]))
    if set(distance) <= {1, 2, 3} or set(distance) <= {-1, -2, -3}:
        return True
    return False

safe_count = 0

for line in lines:
    row = line.split()
    if is_safe(row):
        safe_count += 1

print(safe_count)

#del 2
safe_count = 0

for line in lines:
    row = line.split()
    is_any_safe = False
    for i in range(len(row)):
        #remove i'th element from row
        modified_row = row[:i] + row[i + 1:]
        if is_safe(modified_row):
            #row becomes safe by removing one element -> row is considered safe
            is_any_safe = True
    if is_any_safe:
        safe_count += 1

print(safe_count)

