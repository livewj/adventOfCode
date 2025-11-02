import re

data = open('day4.txt', 'r')
lines = data.readlines()

occurences = 0

def search(lines):
    occurences = 0
    for line in lines:
        xmas = re.findall(r'XMAS', line)
        samx = re.findall(r'SAMX', line)
        occurences += len(xmas) + len(samx)
    return occurences

#horizontal search
occurences += search(lines)

#vertical search
def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

grid = read_data_into_grid("day4.txt")
grid_transposed = [list(row) for row in zip(*grid)]
grid_transposed_string = ["".join(row) for row in grid_transposed]

occurences += search(grid_transposed_string)

#diagonal search
def extract_diagonals(grid):
    rows = len(grid)
    cols = len(grid[0])
    diagonals = []
    anti_diagonals = []

    # Extract diagonals (/ direction)
    for d in range(rows + cols - 1):
        diagonal = []
        for row in range(rows):
            col = d - row
            if 0 <= col < cols:
                diagonal.append(grid[row][col])
        if diagonal:
            diagonals.append("".join(diagonal))

    # Extract anti-diagonals (\ direction)
    for d in range(rows + cols - 1):
        anti_diagonal = []
        for row in range(rows):
            col = d - (rows - 1 - row)
            if 0 <= col < cols:
                anti_diagonal.append(grid[row][col])
        if anti_diagonal:
            anti_diagonals.append("".join(anti_diagonal))

    return diagonals, anti_diagonals

diagonals, anti_diagonals = extract_diagonals(grid)
occurences += search(diagonals)
occurences += search(anti_diagonals)

print(occurences)