from Utils.utils import is_valid_pos, find_adjacent, read_data_into_grid

grid = read_data_into_grid('day4.txt')
m = len(grid)
n = len(grid[0])

result = 0

for i in range(m):  # row
    for j in range(n):  # column
        if grid[i][j] == '@':
            rolls = 0
            adjacent_positions = find_adjacent(i, j)
            for pos in adjacent_positions:
                if is_valid_pos(pos[0], pos[1], m, n) and grid[pos[0]][pos[1]] == '@':
                    rolls += 1
            if rolls < 4:
                result += 1

print(result)
