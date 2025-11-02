import re
import numpy as np

document = open('day11.txt', 'r')
lines = document.readlines()

numExpanstions = 1000000

#find location of each galaxy
galaxies = []
for i, line in enumerate(lines):
	galaxies.append([(i, v.start()) for v in re.finditer(r'#', line)])
galaxies = list(filter(None, galaxies))
galaxies = sum(galaxies, [])
print(galaxies)

#find i index (row number) of empty rows
emptyRows = []
for i in range(len(lines)):
	if lines[i].find('#') == -1:
		emptyRows.append((i))

#find number of empty rows between each star
#and calculate the number of steps in i direction
iSteps = 0
x = 0
for i in range(len(galaxies)):
	galaxy1 = galaxies[i]
	for j in range(i+1, len(galaxies)):
		galaxy2 = galaxies[j]
		for emptyRow in emptyRows:
			if emptyRow > galaxy1[0] and emptyRow < galaxy2[0]:
				x += 1
		#calculate steps in i direction
		steps = (abs(galaxy1[0] - galaxy2[0]) + x*(numExpanstions-1))
		iSteps += steps
		x = 0

#find empty columns by transposing input
linesTemp = [list(line) for line in lines]
#remove \n
linesTemp2 = [[char for char in sublist if char != '\n'] for sublist in linesTemp]
#transpose
lines_T = np.array(linesTemp2).T.tolist()
#make one string
for i in range(len(lines_T)):
	lines_T[i] = ''.join(lines_T[i])

#finding the i index (row number) of empty rows
emptyRows = []
for i in range(len(lines_T)):
	if lines_T[i].find('#') == -1:
		emptyRows.append((i))

#find location of each galaxy
galaxies = []
for i, line in enumerate(lines_T):
	galaxies.append([(i, v.start()) for v in re.finditer(r'#', line)])
galaxies = list(filter(None, galaxies))
galaxies = sum(galaxies, [])

#find number of empty rows between each star
#and calculate the number of steps in j direction
jSteps = 0
x = 0
for i in range(len(galaxies)):
	galaxy1 = galaxies[i]
	for j in range(i+1, len(galaxies)):
		galaxy2 = galaxies[j]
		for emptyRow in emptyRows:
			if emptyRow > galaxy1[0] and emptyRow < galaxy2[0]:
				x += 1
		#calculate steps in i direction
		steps = (abs(galaxy1[0] - galaxy2[0]) + x*(numExpanstions-1))
		jSteps += steps
		x = 0
		#print(i,j,steps)

#total steps
print(iSteps + jSteps)

#678626199476