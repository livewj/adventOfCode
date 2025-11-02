import re

document = open('03_input_1.txt', 'r')
lines = document.readlines() 

pattern = r'[*]'

count = 0

n = len(lines) #140
m = len(lines[0]) #141

def isValidPos(i,j,n,m):
	if (i < 0 or j < 0 or i > n-1 or j > m-1):
		return 0
	return 1

def getAdjacent(i,j):
	v = [];

	if (isValidPos(i-1, j-1, n, m)): # legg ved indeks
		v.append((lines[i-1][j-1], (i-1, j-1)))
	if (isValidPos(i-1, j, n, m)):
		v.append((lines[i-1][j], (i-1, j)))
	if (isValidPos(i-1, j+1, n, m)):
		v.append((lines[i-1][j+1], (i-1, j+1)))
	if (isValidPos(i, j-1, n, m)):
		v.append((lines[i][j-1], (i, j-1)))
	if (isValidPos(i, j+1, n, m)):
		v.append((lines[i][j+1], (i, j+1)))
	if (isValidPos(i+1, j-1, n, m)):
		v.append((lines[i+1][j-1], (i+1, j-1)))
	if (isValidPos(i+1, j, n, m)):
		v.append((lines[i+1][j], (i+1, j)))
	if (isValidPos(i+1, j+1, n, m)):
		v.append((lines[i+1][j+1], (i+1, j+1)))

	return v

numberAsteriskIndex = []

for i in range(n):
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', lines[i])] #siste index er den etter tallet

	for number in numbers:
		adjacent = []
		adjacent.append(getAdjacent(i, number[0])) #første siffer
		adjacent.append(getAdjacent(i, number[1]-1)) #siste siffer

		flat_adjacent = []
		for element in adjacent:
			flat_adjacent.extend(element)
		
		#fjern elementer med samme indeks
		flat_adjacent = list(set(flat_adjacent))

		cleanAdjacent = []

		#fjern tall
		for element in flat_adjacent:
			if not element[0].isdigit():
				cleanAdjacent.append(element)
		print(cleanAdjacent)

		#finn indeks til *
		for element in cleanAdjacent:
			if element[0] == '*':
				firstNum = lines[i][number[0]:number[1]]
				numberAsteriskIndex.append([int(firstNum), element])

print(numberAsteriskIndex)

for i in range(len(numberAsteriskIndex)):
	for j in range(i+1, len(numberAsteriskIndex)):
		if i != j:
			if numberAsteriskIndex[i][1][1] == numberAsteriskIndex[j][1][1]:
				firstNum = numberAsteriskIndex[i][0]
				secondNum = numberAsteriskIndex[j][0]
				gearRatio = firstNum*secondNum
				count += gearRatio
				print(gearRatio, count)
				break

# 78272573 fasit