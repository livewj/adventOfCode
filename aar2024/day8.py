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

def find_antinode_positions(pair):
    x1, y1 = pair[0]
    x2, y2 = pair[1]
    antinode_1_pos = [x1 + (x1 - x2), y1 + (y1 - y2)]
    antinode_2_pos = [x2 + (x2 - x1), y2 + (y2 - y1)]
    return [antinode_1_pos, antinode_2_pos]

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
        antinode_positions = find_antinode_positions(pair)
        for pos in antinode_positions:
            if is_valid_pos(pos, map):
                if pos not in all_antinode_locations:
                    all_antinode_locations.append(pos)

print(len(all_antinode_locations))