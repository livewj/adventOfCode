from Utils.utils import read_data_into_grid, find_adjacent, is_valid_pos

grid = read_data_into_grid('day4.txt')
m, n = len(grid), len(grid[0])

result_all_iterations = []
result = 1

while result > 0:
    result = 0
    reachable = []
    for i in range(m):  # row
        for j in range(n):  # column
            if grid[i][j] == '@':
                rolls = 0
                for pos in find_adjacent(i, j):
                    if is_valid_pos(pos[0], pos[1], m, n) and grid[pos[0]][pos[1]] == '@':
                        rolls += 1
                if rolls < 4:
                    result += 1
                    reachable.append([i, j])
    result_all_iterations.append(result)
    # update grid
    for x, y in reachable:
        grid[x][y] = 'x'

# print(result_all_iterations, sum(result_all_iterations))
