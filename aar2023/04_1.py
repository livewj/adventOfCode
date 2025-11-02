document = open('04_input.txt', 'r')
lines = document.readlines() 

points = 0

for line in lines:
	removeCardNumber = line.split()[2:]

	winningNumbers_yourNumbers = line.split('|')

	winning = winningNumbers_yourNumbers[0].split()[2:]
	yourNumbers = winningNumbers_yourNumbers[1].split()

	print(winning, yourNumbers)

	correct = []

	for number in winning:
		if number in yourNumbers:
			correct.append(int(number))

	if len(correct) > 0:
		points += 2**(len(correct)-1)

	print(points)
