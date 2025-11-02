
def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

def find_start_pos(map):
    for i in range(len(map)):
        if '^' in map[i]:
            return [i, map[i].index('^')] # i, j (starter på 0)

def is_valid_pos(i, j, n, m):
    if i >= 0 and i < n and j >= 0 and j < m:
        return 1
    return 0

def is_obstacle(i, j, map):
    return map[i][j] == '#' or map[i][j] == 'O'

def find_new_pos(i, j, dir):
    if dir == 'up':
        next_pos = [i - 1, j]
    if dir == 'down':
        next_pos = [i + 1, j]
    if dir == 'left':
        next_pos = [i, j - 1]
    if dir== 'right':
        next_pos = [i, j + 1]
    return next_pos

def new_dir(dir):
    if dir == 'up':
        return 'right'
    if dir == 'right':
        return 'down'
    if dir == 'down':
        return 'left'
    if dir == 'left':
        return 'up'

# part 1: Get list of posistions
map = read_data_into_grid('day6.txt')
n = len(map) #rows
m = len(map[0]) #cols
steps = 0
start_pos = find_start_pos(map)
dir = 'up'
inside_map = True
list_of_positions = []
i, j = start_pos

while inside_map:
    new_pos = find_new_pos(i, j, dir)
    if not is_valid_pos(new_pos[0], new_pos[1], n, m):
        inside_map = False
        break

    # check for obstacles and change dir
    if map[new_pos[0]][new_pos[1]] == '#':
        dir = new_dir(dir)
        new_pos = find_new_pos(i, j, dir)
        if not is_valid_pos(new_pos[0], new_pos[1], n, m):
            inside_map = False
            break

    # exit while-loop
    if not inside_map:
        break

    if new_pos not in list_of_positions:
        list_of_positions.append(new_pos)
        steps += 1
    i, j = new_pos

print(steps)
#4758
#-----------------------

# part 2
map = read_data_into_grid('day6.txt')
n = len(map) #rows
m = len(map[0]) #cols
start_pos = find_start_pos(map)
number_of_positions_for_obstacle = 0

# trenger kun sette obstacle der hvor den har gått...
for i in range(len(list_of_positions)):
    print(i)
    k, l = list_of_positions[i] # obstacle postition
    map = read_data_into_grid('day6.txt')
    i, j = start_pos
    dir = 'up'
    prev_positions = {'up': [], 'down': [], 'left': [], 'right': []}
    prev_positions['up'].append(start_pos)
    inside_map = True
    obstacle = False
    loop = False
    if map[k][l] == '.': #DEBUG TIL 6, 3
        map[k][l] = 'O'
        #walk the route until finished or stuck in loop
        while inside_map:
            new_pos = find_new_pos(i, j, dir)
            if not is_valid_pos(new_pos[0], new_pos[1], n, m):
                inside_map = False
                break #exit while loop, go to next k, l values

            if is_obstacle(new_pos[0], new_pos[1], map):
                obstacle = True
                while obstacle:
                    dir = new_dir(dir)
                    new_pos = find_new_pos(i, j, dir)
                    obstacle = is_obstacle(new_pos[0], new_pos[1], map)
                if not is_valid_pos(new_pos[0], new_pos[1], n, m):
                    inside_map = False
                    break #exit while loop, go to next k, l values

            # exit while-loop
            if not inside_map:
                break

            # add position to dict
            positions_current_dir = prev_positions[dir]
            # if position and dir already has been walked -> loop
            if new_pos in positions_current_dir:
                print('loop found')
                number_of_positions_for_obstacle += 1
                loop = True
                #exit while-loop
                break

            #exit while-loop
            if loop:
                break
            if not loop:
                prev_positions[dir].append(new_pos)

            i, j = new_pos


print(number_of_positions_for_obstacle)
#1670