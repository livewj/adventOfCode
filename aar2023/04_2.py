document = open('04_input.txt', 'r')
lines = document.readlines() 

#kortnummer, antall
cardNumber_antall = []
for i in range(len(lines)):
	cardNumber_antall.append([i + 1, 1])


for line in lines:
	cardNumber = line.split()[1]
	cardNumber = int(cardNumber.rstrip(cardNumber[-1]))

	winningNumbers_yourNumbers = line.split('|')
	winningNumbers = winningNumbers_yourNumbers[0].split()[2:]
	yourNumbers = winningNumbers_yourNumbers[1].split()

	print(winningNumbers, yourNumbers)

	correct = []
	for number in winningNumbers:
		if number in yourNumbers:
			correct.append(int(number))
	print('correct: ', correct)


	numberOfWinningNumbers = len(correct)	
	copies = []

	for antall in range(cardNumber_antall[cardNumber - 1][1]): #se på hvert enkelt kort du har med dette kortnummeret
		print('kortnummer:', cardNumber, 'antall:', cardNumber_antall[cardNumber - 1][1])
		for i in range(numberOfWinningNumbers):
			if cardNumber + i + 1 <= len(lines) + 1:
				copies.append(cardNumber + i + 1)
				#øk antallet med 1
				cardNumber_antall[cardNumber + i][1] = cardNumber_antall[cardNumber + i][1] + 1

	print('copies: ', copies)
	print(cardNumber_antall)


totaltAntallKort = 0
for i in range(len(cardNumber_antall)):
	totaltAntallKort += cardNumber_antall[i][1]

print(totaltAntallKort)