def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

# def find_trailheads(map):
#     trailheads = []
#     for i, row in enumerate(map):
#         for j, element in enumerate(row):
#             if element == '0':
#                 trailheads.append([i, j])
#     return trailheads

def find_trailheads(map):
    trailheads = {}
    for i, row in enumerate(map):
        for j, element in enumerate(row):
            if element == '0':
                trailheads[(i,j)] = []
    return trailheads

def get_next_steps(pos, map):
    i = pos[0]
    j = pos[1]
    steps = []
    next_step_value = str(int(map[i][j]) + 1)
    # up
    if is_valid_pos(i - 1, j, map):
        if map[i - 1][j] == next_step_value:
            steps.append([i - 1, j])
    # down
    if is_valid_pos(i + 1, j, map):
        if map[i + 1][j] == next_step_value:
            steps.append([i + 1, j])
    # left
    if is_valid_pos(i, j - 1, map):
        if map[i][j - 1] == next_step_value:
            steps.append([i, j - 1])
    # right
    if is_valid_pos(i, j + 1, map):
        if map[i][j + 1] == next_step_value:
            steps.append([i, j + 1])
    return steps

def is_valid_pos(i, j, map):
    n = len(map) #rows
    m = len(map[0]) #cols
    if 0 <= i < n and 0 <= j < m:
        return 1

def traverse(trailhead, map, trailheads_dict, orig_trailhead):
    current = trailhead
    next_steps = get_next_steps(current, map)
    for step in next_steps:
        value = map[step[0]][step[1]]
        if value == '9':
            #if step not in trailheads_dict[orig_trailhead]:
            trailheads_dict[orig_trailhead].append(step)
        # recursive call for the next step
        traverse(step, map, trailheads_dict, orig_trailhead)


map = read_data_into_grid('day10.txt')
n = len(map)
m = len(map[0])
trailheads_dict = find_trailheads(map)

for trailhead in trailheads_dict:
    traverse(trailhead, map, trailheads_dict, trailhead)

trailheads_score = []
for trailhead in trailheads_dict:
    trailheads_score.append(len(trailheads_dict[trailhead]))



print(sum(trailheads_score))












