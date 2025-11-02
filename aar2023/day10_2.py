document = open('day10.txt', 'r')
lines = document.readlines()

n = len(lines) #5
m = len(lines[0]) #6

def isValidPos(i,j,n,m):
	if (i < 0 or j < 0 or i > n-1 or j > m-1):
		return 0
	return 1


def getAdjacent(i,j):
	v = [];

	#north
	if (isValidPos(i-1, j, n, m)):
		v.append((lines[i-1][j], (i-1, j)))
	#south
	if (isValidPos(i+1, j, n, m)):
		v.append((lines[i+1][j], (i+1, j)))
	#east
	if (isValidPos(i, j+1, n, m)):
		v.append((lines[i][j+1], (i, j+1)))
	#west
	if (isValidPos(i, j-1, n, m)):
		v.append((lines[i][j-1], (i, j-1)))
	return v


loop = []

#find S
for i, line in enumerate(lines):
	tiles = list(line)
	if "S" in tiles:
		S = (i, line.index("S"))
		loop.append(("S", S))
		break

#find adjacent pipes
firstPipes = getAdjacent(S[0], S[1])
#N S E W

#find first connecting pipe
def findFirstConnectingPipe(adjacent):
	#N
	if adjacent[0][0] in "| F 7":
		return adjacent[0]
	#S
	if adjacent[1][0] in "| L J":
		return adjacent[1]
	#E
	if adjacent[2][0] in "- 7 J":
		return adjacent[2]
	#W
	if adjacent[3][0] in "- F":
		return adjacent[3]
		
firstPipe = findFirstConnectingPipe(firstPipes)
loop.append(firstPipe)


def findNextPipe(current, prev):
	i = current[1][0]
	j = current[1][1]
#	north = (lines[i-1][j], (i-1, j))
#	south = (lines[i+1][j], (i+1, j))
#	east = (lines[i][j+1], (i, j+1))
#	west = (lines[i][j-1], (i, j-1))

	if current[0] == '|':
		if prev[1][0] < current[1][0]: #prev is above
			return (lines[i+1][j], (i+1, j))
		else:
			return (lines[i-1][j], (i-1, j))
	if current[0] == '-':
		if prev[1][1] < current[1][1]: #prev is west
			return (lines[i][j+1], (i, j+1))
		else:
			return (lines[i][j-1], (i, j-1))
	if current[0] == 'L':
		if prev[1][0] < current[1][0]: #prev is above
			return (lines[i][j+1], (i, j+1))
		else:
			return (lines[i-1][j], (i-1, j))
	if current[0] == 'J':
		if prev[1][0] < current[1][0]:
			return (lines[i][j-1], (i, j-1))
		else:
			return (lines[i-1][j], (i-1, j))
	if current[0] == '7':
		if prev[1][0] > current[1][0]:
			return (lines[i][j-1], (i, j-1))
		else:
			return (lines[i+1][j], (i+1, j))
	if current[0] == 'F':
		if prev[1][0] > current[1][0]:
			return (lines[i][j+1], (i, j+1))
		else:
			return (lines[i+1][j], (i+1, j))


#finn nextpipe
currentPipe = loop[1]
prevPipe = loop[0]
while True:
	nextPipe = findNextPipe(currentPipe, prevPipe)

	if nextPipe[0] == 'S':
		break

	loop.append(nextPipe)

	prevPipe = currentPipe
	currentPipe = nextPipe


print(loop)

#for each row:
	#find min(pipe) and max(pipe) on that row
	#subtract whatever is outside this boundary
	#tiles inside boundary = max - min
	#