import re

document = open('03_input_1.txt', 'r')
lines = document.readlines() 

pattern = r'[^a-zA-Z0-9. ]'

count = 0

#tegn på samme rad
for line in lines:
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', line)] #siste index er den etter tallet
	symbols = [m.start(0) for m in re.finditer(pattern, line)]
	#print(numbers, symbols)

	for number in numbers:
		for symbol in symbols:
			#symbol før/etter tallet på samme rad
			if number[0] == symbol+1 or number[1] == symbol:
				count += int(line[number[0]:number[1]])
				#print(int(line[number[0]:number[1]]), count)


#tegn på linja under
for i in range(len(lines)-1):
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', lines[i])]
	symbols = [m.start(0) for m in re.finditer(pattern, lines[i+1])]
	#print(numbers, symbols)

	for number in numbers:
		for symbol in symbols:
			#print(number, symbol)
			if number[0] == symbol-1 or number[0] == symbol or number[0] == symbol+1 or number[1]-1 == symbol-1 or number[1]-1 == symbol or number[1]-1 == symbol+1:
				count += int(lines[i][number[0]:number[1]])
				#print(lines[i][number[0]:number[1]], count)


#tegn på linja over
for i in range(1,len(lines)):
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', lines[i])]
	symbols = [m.start(0) for m in re.finditer(pattern, lines[i-1])]
	print(numbers, symbols)

	for number in numbers:
			for symbol in symbols:
				#print(number, symbol)
				if number[0] == symbol-1 or number[0] == symbol or number[0] == symbol+1 or number[1]-1 == symbol-1 or number[1]-1 == symbol or number[1]-1 == symbol+1:
					count += int(lines[i][number[0]:number[1]])
					print(lines[i][number[0]:number[1]], count)

#ikke bruk