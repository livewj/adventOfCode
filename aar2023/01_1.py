import re

document = open('0112_input_1.txt', 'r')
lines = document.readlines()

count = 0

for line in lines:
	numbers = re.findall(r'\d', line)
	first = numbers[0]
	last = numbers[-1]
	result = "{}{}".format(first, last)
	count += int(result)
	print(count)