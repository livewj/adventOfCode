import re

document = open('03_input_1.txt', 'r')
lines = document.readlines() 

pattern = r'[^a-zA-Z0-9. ]'

count = 0

#tegn på samme rad
for i in range(len(lines)):
	numbers = [(m.start(0), m.end(0)) for m in re.finditer(r'\d+', lines[i])] #siste index er den etter tallet
	
	symbols_same = [m.start(0) for m in re.finditer(pattern, lines[i])]

	for number in numbers:
		print(number[1])
		if number[1] != len(lines[i]):
			for symbol in symbols_same:
				if number[0] == symbol+1 or number[1] == symbol:
					count += int(lines[i][number[0]:number[1]])
					print('symbol same row', lines[i][number[0]:number[1]], count)
					break
			if i != len(lines)-1:
				symbols_under = [m.start(0) for m in re.finditer(pattern, lines[i+1])]
				for symbol in symbols_under:
					if number[0] == symbol-1 or number[0] == symbol or number[0] == symbol+1 or number[1]-1 == symbol-1 or number[1]-1 == symbol or number[1]-1 == symbol+1:
						count += int(lines[i][number[0]:number[1]])
						print('symbol under', lines[i][number[0]:number[1]], count)
						break
			if i != 0:
				symbols_over = [m.start(0) for m in re.finditer(pattern, lines[i-1])]
				for symbol in symbols_over:
					if number[0] == symbol-1 or number[0] == symbol or number[0] == symbol+1 or number[1]-1 == symbol-1 or number[1]-1 == symbol or number[1]-1 == symbol+1:
						count += int(lines[i][number[0]:number[1]])
						print('symbol over', lines[i][number[0]:number[1]], count)
						break

print(count)
#ikke bruk