document = open('0212_input_1.txt', 'r')
lines = document.readlines() 

count = 0

for line in lines:
	red = []
	green = []
	blue = []

	gameId = line.split()[1]
	gameId = int(gameId.rstrip(gameId[-1]))
	
	trimmed = line.split()[2:]
	for i in range(len(trimmed)-1):
		if 'red' in trimmed[i+1]:
			red.append(int(trimmed[i]))
		elif 'green' in trimmed[i+1]:
			green.append(int(trimmed[i]))
		elif 'blue' in trimmed[i+1]:
			blue.append(int(trimmed[i]))

	if max(red) <= 12 and max(green) <= 13 and max(blue) <= 14:
		count += gameId


	print(gameId, count)