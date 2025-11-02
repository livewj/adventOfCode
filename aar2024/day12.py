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
            region_dict[flower_type][1] += 1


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
            area_dict[flower_type].append([len(area), region_dict[flower_type][1]])
            #wipe dict
            region_dict[flower_type][0] = []
            region_dict[flower_type][1] = 0

price = 0
for k, v in area_dict.items():
    for region in v:
        area = region[0]
        perimeter = region[1]
        price += area*perimeter

print(area_dict)
print(price)
