import re

document = open('03_input_1.txt', 'r')
lines = document.readlines() 

pattern = r'[^a-zA-Z0-9. ]'

count = 0

n = len(lines) #140
m = len(lines[0]) #141

def isValidPos(i,j,n,m):
	if (i < 0 or j < 0 or i > n-1 or j > m-1):
		return 0
	return 1

def getAdjacent(i,j):
	v = [];

	if (isValidPos(i-1, j-1, n, m)):
		v.append(lines[i-1][j-1])
	if (isValidPos(i-1, j, n, m)):
		v.append(lines[i-1][j])
	if (isValidPos(i-1, j+1, n, m)):
		v.append(lines[i-1][j+1])
	if (isValidPos(i, j-1, n, m)):
		v.append(lines[i][j-1])
	if (isValidPos(i, j+1, n, m)):
		v.append(lines[i][j+1])
	if (isValidPos(i+1, j-1, n, m)):
		v.append(lines[i+1][j-1])
	if (isValidPos(i+1, j, n, m)):
		v.append(lines[i+1][j])
	if (isValidPos(i+1, j+1, n, m)):
		v.append(lines[i+1][j+1])

	return v



for i in range(n):
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', lines[i])] #siste index er den etter tallet

	for number in numbers:
		adjacent = []
		adjacent.append(getAdjacent(i, number[0])) #første siffer
		adjacent.append(getAdjacent(i, number[1]-1)) #siste siffer

		flat_adjacent = []
		for element in adjacent:
			flat_adjacent.extend(element)
		
		string = ''.join(flat_adjacent)
		symbols = [m.start(0) for m in re.finditer(pattern, string)] #index of symbol

		if len(symbols) > 0:
			count += int(lines[i][number[0]:number[1]])
			print(lines[i][number[0]:number[1]], count)


# 536202 fasit