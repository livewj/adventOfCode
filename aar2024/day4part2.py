import re

data = open('day4.txt', 'r')
lines = data.readlines()

occurences = 0

def read_data_into_grid(filename):
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file]
    return grid

def is_valid_pos(i, j, n, m):
    if i > 0 and i < (n - 1) and j > 0 and j < (m - 1):
        return 1
    return 0

grid = read_data_into_grid("day4.txt")
n = len(grid) #row
m = len(grid[0]) #col

for i in range(n): #row
    for j in range(m): #col
        pos5 = grid[i][j]
        if pos5 == 'A':
            if is_valid_pos(i, j, n, m):
                #check pos 1, 3, 7, 9
                pos1 = grid[i-1][j-1]
                pos3 = grid[i-1][j+1]
                pos7 = grid[i+1][j-1]
                pos9 = grid[i+1][j+1]
                #MAS\
                if (pos1 == 'M' and pos9 == 'S'):
                    #MAS/
                    if (pos7 == 'M' and pos3 == 'S'):
                        occurences += 1
                    #SAM/
                    elif (pos7 == 'S' and pos3 == 'M'):
                        occurences += 1
                #SAM\
                elif (pos1 == 'S' and pos9 == 'M'):
                    #MAS/
                    if (pos7 == 'M' and pos3 == 'S'):
                        occurences += 1
                    #SAM/
                    elif (pos7 == 'S' and pos3 == 'M'):
                        occurences += 1

print(occurences)