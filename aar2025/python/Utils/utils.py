def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid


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


def is_valid_pos(i, j, m, n):
    if 0 <= i < m and 0 <= j < n:
        return 1
