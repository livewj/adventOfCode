file = open('day1.txt', 'r')
lines = file.readlines()

current_index = 50
counter = 0

def calculate_new_index_l(i):
    return 99 - abs(i) + 1

def calculate_new_index_r(i):
    return i - 99 - 1

for line in lines:
    print(line)
    dir = line[0]
    steps = int(line[1:])
    if dir == 'L':
        new_index = current_index - steps
        while new_index < 0:
            new_index = calculate_new_index_l(new_index)
        current_index = new_index
    if dir == 'R':
        new_index = current_index + steps
        while new_index > 99:
            new_index = calculate_new_index_r(new_index)
        current_index = new_index
    if current_index == 0:
        counter += 1

print(counter)