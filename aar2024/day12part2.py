def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

def is_valid_pos(i, j, n, m):
    if 0 <= i < n and 0 <= j < m:
        return 1

def create_regions_dict(map):
    regions = {}
    area = {}
    for i, row in enumerate(map):
        for j, element in enumerate(row):
            if element not in regions:
                regions[element] = [[], 0]
            if element not in area:
                area[element] = []
    return regions, area

def find_sides(i, j, map, flower_type, area):
    up = [i - 1, j]
    down = [i + 1, j]
    left = [i, j - 1]
    right = [i, j + 1]
    sides = [up, down, left, right]
    for side in sides:
        k, l = side
        if is_valid_pos(k, l, n, m) and map[k][l] == flower_type:
            if side not in total_area_covered:
                region_dict[flower_type][0].append(side)
                total_area_covered.append(side)
                area.append([k, l])
                find_sides(k, l, map, flower_type, area)
        else:
            region_dict[flower_type][1] += 1 # perimeter

def find_adjacent(i, j):
    up_left = [i - 1, j - 1]
    up = [i - 1, j]
    up_right = [i - 1, j + 1]
    left = [i, j - 1]
    right = [i, j + 1]
    down_left = [i + 1, j - 1]
    down = [i + 1, j]
    down_right = [i + 1, j + 1]
    return up_left, up, up_right, left, right, down_left, down, down_right

def finn_utover_kant(pos1, pos2, flower_type):
    # begge valid
    if is_valid_pos(pos1[0], pos1[1], n, m) and map[pos1[0]][pos1[1]] != flower_type and is_valid_pos(pos2[0], pos2[1], n, m) and map[pos2[0]][pos2[1]] != flower_type:
        return 1
    # pos1 invalid
    if not is_valid_pos(pos1[0], pos1[1], n, m) and is_valid_pos(pos2[0], pos2[1], n, m) and map[pos2[0]][pos2[1]] != flower_type:
        return 1
    # pos2 invalid
    if is_valid_pos(pos1[0], pos1[1], n, m) and map[pos1[0]][pos1[1]] != flower_type and not is_valid_pos(pos2[0], pos2[1], n, m):
        return 1
    # begge invalid
    if not is_valid_pos(pos1[0], pos1[1], n, m) and not is_valid_pos(pos2[0], pos2[1], n, m):
        return 1
    return 0

def finn_innover_kant(pos1, pos2, diag, flower_type):
    # pos1 + pos2 valid, diag != flower_type
    if is_valid_pos(pos1[0], pos1[1], n, m) and map[pos1[0]][pos1[1]] == flower_type and is_valid_pos(pos2[0], pos2[1], n, m) and map[pos2[0]][pos2[1]] == flower_type and map[diag[0]][diag[1]] != flower_type:
        return 1
    return 0

def find_edges(region_positions, map, flower_type):
    edges = 0
    for pos in region_positions: # check each tile
        i, j = pos
        # finn omkringliggende
        up_left, up, up_right, left, right, down_left, down, down_right = find_adjacent(i, j)
        # utover-kant 1: up + left
        edges += finn_utover_kant(up, left, flower_type)
        # utover kant 2: up + right
        edges += finn_utover_kant(up, right, flower_type)
        # utover kant 3: left + down
        edges += finn_utover_kant(left, down, flower_type)
        # utover kant 4: right + down
        edges += finn_utover_kant(right, down, flower_type)

        # innover kant 1: up + left + up_left
        edges += finn_innover_kant(up, left, up_left, flower_type)
        # innover kant 2: up + right + up_right
        edges += finn_innover_kant(up, right, up_right, flower_type)
        # innover kant 3: left + down + down_left
        edges += finn_innover_kant(left, down, down_left, flower_type)
        # innover kant 4: right + down + down_right
        edges += finn_innover_kant(right, down, down_right, flower_type)
    return edges


map = read_data_into_grid('day12.txt')
n = len(map)
m = len(map[0])
region_dict, area_dict = create_regions_dict(map)
total_area_covered = []
area = []

for i in range(n):
    for j in range(m):
        area = []
        flower_type = map[i][j]
        if [i, j] not in total_area_covered:
            region_dict[flower_type][0].append([i,j])
            total_area_covered.append([i,j])
            area.append([i,j])
            find_sides(i, j, map, flower_type, area)
            # finn antall kanter
            number_of_edges = find_edges(area, map, flower_type)
            # area_dict = {'A': [area, perimeter, number_of_edges]
            area_dict[flower_type].append([len(area), region_dict[flower_type][1], number_of_edges])

            #wipe dict
            region_dict[flower_type][0] = [] # positions
            region_dict[flower_type][1] = 0 # perimeters

price = 0
for k, v in area_dict.items():
    for region in v:
        area = region[0]
        perimeter = region[1]
        edges = region[2]
        price += area*edges

print(area_dict)
print(price)
