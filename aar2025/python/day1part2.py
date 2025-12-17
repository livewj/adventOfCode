file = open('day1.txt', 'r')
lines = file.readlines()

current_index = 50
counter = 0

for line in lines:
    dir = line[0]
    steps = int(line[1:])
    rounds = steps // 100
    actual_steps = steps % 100
    counter += rounds
    if dir == 'L':
        new_index = current_index - actual_steps
        if new_index < 0:
            new_index = 99 - abs(new_index) + 1
            if new_index != 0 and current_index != 0:
                counter += 1
        current_index = new_index
    if dir == 'R':
        new_index = current_index + actual_steps
        if new_index > 99:
            new_index = new_index - 99 - 1
            if new_index != 0 and current_index != 0:
                counter += 1
        current_index = new_index
    if current_index == 0:
        counter += 1

print(counter)
#6634