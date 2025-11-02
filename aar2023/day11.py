import re
import numpy as np

document = open('day11.txt', 'r')
lines = document.readlines()

emptySpace = '.'*(len(lines[0])-1)
universeExpanded = []
numExpanstions = 2

#expand universe rows
for i in range(len(lines)):
	universeExpanded.append(lines[i])
	if lines[i].find('#') == -1:
		for j in range(numExpanstions - 1):
			universeExpanded.append(emptySpace)

#expand universe columns
#transpose matrix, search row-wise, insert row, transpose back
matrix = []
for line in universeExpanded:
	data = list(line)
	matrix.append(data)

#remove \n
matrix = [[char for char in sublist if char != '\n'] for sublist in matrix]

matrix_t = np.array(matrix).T.tolist()

emptySpace = '.'*(len(matrix_t[0]))
universeExpanded2 = []

for i in range(len(matrix_t)):
	matrix_t[i] = ''.join(matrix_t[i])

for i in range(len(matrix_t)):
	universeExpanded2.append(matrix_t[i])
	if matrix_t[i].find('#') == -1:
		for j in range(numExpanstions - 1):
			universeExpanded2.append(emptySpace)

#print(universeExpanded2)


final_universe = np.array(universeExpanded2).T.tolist()
#print(final_universe)

#find location of each galaxy
galaxies = []
for i, line in enumerate(final_universe):
	galaxies.append([(i, v.start()) for v in re.finditer(r'#', line)])



galaxies = list(filter(None, galaxies))
galaxies = sum(galaxies, [])
print(galaxies)

#calculate shortest path between every pair of galaxies
steps = 0
for i in range(len(galaxies)):
	galaxy1 = galaxies[i]
	for j in range(i+1, len(galaxies)):
		galaxy2 = galaxies[j]
		#calculate distance
		steps += abs(galaxy1[0] - galaxy2[0]) + abs(galaxy1[1] - galaxy2[1])

print(steps)
