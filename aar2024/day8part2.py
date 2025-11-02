def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

def find_positions(freq, map):
    positions = []
    for i, row in enumerate(map):
        for j, element in enumerate(row):
            if element == freq:
                positions.append([i, j])
    return positions

def create_pairs(positions):
    pairs = []
    for i in range(len(positions)):
        for j in range(i+1, len(positions)):
            pair = [positions[i], positions[j]]
            pairs.append(pair)
    return pairs

def find_antinode_positions_line(start_pos, delta_x, delta_y, map):
    x1, y1 = start_pos
    inside_map = True
    antinodes = []
    while inside_map:
        antinode_pos = [x1 + delta_x, y1 + delta_y]
        if is_valid_pos(antinode_pos, map):
            if map[antinode_pos[0]][antinode_pos[1]] == '.':
                map[antinode_pos[0]][antinode_pos[1]] = '#'
            if antinode_pos not in antinodes:
                antinodes.append(antinode_pos)
            # update current pos
            x1, y1 = antinode_pos
        else:
            inside_map = False
            break
    return antinodes

def find_antinode_positions(pair, map):
    x1, y1 = pair[0]
    x2, y2 = pair[1]
    delta_x = x1 - x2
    delta_y = y1 - y2
    antinodes_upward = find_antinode_positions_line(pair[0], delta_x, delta_y, map)
    antinodes_downward = find_antinode_positions_line(pair[1], -delta_x, -delta_y, map)
    return antinodes_upward + antinodes_downward

def is_valid_pos(pos, map):
    n = len(map) #rows
    m = len(map[0]) #cols
    i, j = pos
    if i >= 0 and i < n and j >= 0 and j < m:
        return 1

map = read_data_into_grid('day8.txt')
all_antinode_locations = []
frequencies = []

for row in map:
    for element in row:
        if element != '.' and element not in frequencies:
            frequencies.append(element)

for freq in frequencies:
    positions = find_positions(freq, map)
    pairs = create_pairs(positions)
    for pair in pairs:
        antinode_positions = find_antinode_positions(pair, map)
        # add antenna positions
        antinode_positions = antinode_positions + pair
        for pos in antinode_positions:
            if pos not in all_antinode_locations:
                all_antinode_locations.append(pos)


print(map)
print(len(all_antinode_locations))